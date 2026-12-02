from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parents[1]
raw = root / "data" / "raw" / "wfp_food_prices_ken.csv"
clean_dir = root / "data" / "clean"
log_dir = root / "logs"
clean_dir.mkdir(parents=True, exist_ok=True)
log_dir.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(raw, skiprows=[1])
df["date"] = pd.to_datetime(df["date"])
n0 = len(df)
log = [{"step": "raw", "rows": n0, "why": "full WFP file"}]

markets = [
    "Kangemi (Nairobi)",
    "Eldoret town (Uasin Gishu)",
    "Kibuye (Kisumu)",
    "Kathonzweni (Makueni)",
]
crops = {
    "Tomatoes": 64,
    "Kale": 50,
    "Onions (dry)": 13,
    "Potatoes (Irish, white)": 50,
    "Maize (white, dry)": 90,
    "Beans (rosecoco)": 90,
}

work = df[df["pricetype"] == "Wholesale"].copy()
log.append({"step": "wholesale_only", "rows": len(work), "why": "drop retail"})
work = work[(work["date"] >= "2021-01-01") & (work["date"] <= "2026-09-30")]
log.append({"step": "window_2021_2026", "rows": len(work), "why": "Jan 2021–Sep 2026"})
work = work[work["market"].isin(markets)]
log.append({"step": "panel_markets", "rows": len(work), "why": "four named markets"})
work = work[work["commodity"].isin(crops)].copy()
log.append({"step": "shortlist_no_cabbage", "rows": len(work), "why": "cabbage held for unit check"})

work["kg_per_unit"] = work["commodity"].map(crops)
work["price_kes_per_kg"] = work["price"] / work["kg_per_unit"]
work["month"] = work["date"].dt.to_period("M")

# expected 69 months (Jan 2021–Sep 2026)
expected = pd.period_range("2021-01", "2026-09", freq="M")
cov = (
    work.groupby(["market", "commodity"])["month"]
    .nunique()
    .reset_index(name="n_months")
)
cov["expected"] = len(expected)
cov["missing"] = cov["expected"] - cov["n_months"]

# flag outliers vs product median, do not drop
work["product_median"] = work.groupby("commodity")["price_kes_per_kg"].transform("median")
work["outlier_flag"] = work["price_kes_per_kg"] > 4 * work["product_median"]
outliers = work[work["outlier_flag"]].copy()
log.append({"step": "outliers_flagged_not_removed", "rows": len(outliers), "why": "price_per_kg > 4x product median"})

work.to_csv(clean_dir / "phase1_panel_perkg.csv", index=False)
cov.to_csv(clean_dir / "phase1_coverage.csv", index=False)
outliers.to_csv(clean_dir / "phase1_outliers_flagged.csv", index=False)
pd.DataFrame(log).to_csv(log_dir / "phase1_cleaning_log.csv", index=False)

print("COVERAGE")
print(cov.to_string(index=False))
print("\nLOG")
print(pd.DataFrame(log).to_string(index=False))
print("\nOUTLIERS", len(outliers))
if len(outliers):
    print(outliers[["date", "market", "commodity", "unit", "price", "price_kes_per_kg"]].head(20))
