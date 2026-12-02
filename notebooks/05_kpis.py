from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
clean = ROOT / "data" / "clean"
fact = pd.read_csv(clean / "fact_prices.csv", parse_dates=["date"])
fact = fact.sort_values(["market", "product", "date"])

g = fact.groupby(["market", "product"], group_keys=False)
fact["prev"] = g["price_kes_per_kg"].shift(1)
fact["mom_pct"] = (fact["price_kes_per_kg"] - fact["prev"]) / fact["prev"] * 100

vol = (
    fact.dropna(subset=["mom_pct"])
    .groupby(["market", "product"])
    .agg(
        n=("mom_pct", "size"),
        median_price=("price_kes_per_kg", "median"),
        mom_median=("mom_pct", "median"),
        mom_stdev=("mom_pct", "std"),
    )
    .reset_index()
)
vol.to_csv(clean / "kpi_volatility.csv", index=False)
print("VOLATILITY (month-to-month %)")
print(vol.round(2).to_string(index=False))

nbo = "Kangemi (Nairobi)"
sources = [
    "Eldoret town (Uasin Gishu)",
    "Kathonzweni (Makueni)",
    "Kibuye (Kisumu)",
]
city = fact[fact["market"] == nbo][["date", "product", "price_kes_per_kg"]].rename(
    columns={"price_kes_per_kg": "nairobi_kes_kg"}
)
src = fact[fact["market"].isin(sources)][
    ["date", "market", "product", "price_kes_per_kg"]
].rename(columns={"market": "source", "price_kes_per_kg": "source_kes_kg"})
gaps = city.merge(src, on=["date", "product"], how="inner")
gaps["gap_kes_kg"] = gaps["nairobi_kes_kg"] - gaps["source_kes_kg"]
gaps.to_csv(clean / "kpi_spreads.csv", index=False)

spread = (
    gaps.groupby(["source", "product"])
    .agg(
        n=("gap_kes_kg", "size"),
        mean_gap=("gap_kes_kg", "mean"),
        median_gap=("gap_kes_kg", "median"),
        share_nairobi_higher=("gap_kes_kg", lambda s: (s > 0).mean() * 100),
    )
    .reset_index()
)
print("\nSPREAD Kangemi minus source (KES/kg)")
print(spread.round(2).to_string(index=False))
