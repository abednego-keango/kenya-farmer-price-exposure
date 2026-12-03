from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "clean" / "fact_prices.csv")
df["date"] = pd.to_datetime(df["date"])
if "year" not in df.columns:
    df["year"] = df["date"].dt.year
kg = "price_kes_per_kg"

# --- 1 Eldoret tomato suspected error ---
et = df[(df["market"].str.contains("Eldoret")) & (df["product"] == "Tomatoes")].sort_values("date").copy()
et["prev"] = et[kg].shift(1)
et["gap_days"] = (et["date"] - et["date"].shift(1)).dt.days
et["pct"] = np.where(et["gap_days"].between(20, 40), (et[kg] - et["prev"]) / et["prev"], np.nan)
bad = et[kg].round(2) == 6.67
# consecutive pairs: drop rows whose pct uses 6.67 as current OR previous
touch = bad | bad.shift(1, fill_value=False)
print("=== ELDORET TOMATOES ===")
print("n", len(et), "consecutive_pairs", et["pct"].notna().sum())
print("STDEV all pairs", et["pct"].std(ddof=1))
print("STDEV drop fall+rebound", et.loc[~touch, "pct"].std(ddof=1))
print("median abs all", et["pct"].abs().median())
print("median abs drop fall+rebound", et.loc[~touch, "pct"].abs().median())
print("label: suspected recording error until verified")

# --- 2 Kibuye / Kangemi same-month ratio ---
kibu = df[df["market"].str.contains("Kibuye")][["date", "product", kg]].rename(columns={kg: "kibu"})
kang = df[df["market"].str.contains("Kangemi")][["date", "product", kg]].rename(columns={kg: "kang"})
m = kibu.merge(kang, on=["date", "product"], how="inner")
m["ratio"] = m["kibu"] / m["kang"]
print("\n=== KIBUYE / KANGEMI SAME-MONTH RATIO ===")
r = m.groupby("product").agg(n=("ratio", "size"), median_ratio=("ratio", "median"))
print(r.to_string())

# --- 3 Kangemi cabbage glut A vs B ---
kc = df[(df["market"].str.contains("Kangemi")) & (df["product"] == "Cabbage")].copy()
med = kc[kg].median()
glut_a = (kc[kg] < 0.8 * med).mean()
kc["year_med"] = kc.groupby("year")[kg].transform("median")
glut_b = (kc[kg] < 0.8 * kc["year_med"]).mean()
print("\n=== KANGEMI CABBAGE GLUT ===")
print("n", len(kc), "series_median", med)
print("glut vs series median", round(glut_a, 4))
print("glut vs same-year median", round(glut_b, 4))

# --- 4 consecutive pairs + years for amplitude ---
rows = []
for (mkt, prod), g in df.groupby(["market", "product"]):
    g = g.sort_values("date")
    g["prev_d"] = g["date"].shift(1)
    g["ok_pair"] = (g["date"] - g["prev_d"]).dt.days.between(20, 40)
    n_pairs = int(g["ok_pair"].sum())
    years = int((g.groupby("year").size() >= 8).sum())
    rows.append({"market": mkt, "product": prod, "n": len(g), "consecutive_pairs": n_pairs, "years_ge8": years})
cov = pd.DataFrame(rows)
cov.to_csv(ROOT / "data" / "clean" / "kpi_coverage.csv", index=False)
print("\n=== COVERAGE (years_ge8 must be >= 3 to claim amplitude) ===")
print(cov.to_string(index=False))
print("WROTE data/clean/kpi_coverage.csv")
