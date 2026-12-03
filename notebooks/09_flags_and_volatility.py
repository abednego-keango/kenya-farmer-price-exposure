import pandas as pd

f = pd.read_csv("data/clean/fact_prices.csv", parse_dates=["date"])
if "flag_outlier" in f.columns:
    f = f.drop(columns="flag_outlier")

# Flag prices more than 3x or less than 1/3 of the market-product median
med = f.groupby(["market", "product"])["price_kes_per_kg"].transform("median")
f["flag_outlier"] = (f["price_kes_per_kg"] > 3 * med) | (f["price_kes_per_kg"] < med / 3)
print("Flagged rows:", f["flag_outlier"].sum())  # expect 7

f.to_csv("data/clean/fact_prices.csv", index=False)
f[f["flag_outlier"]].to_csv("data/clean/outliers_flagged.csv", index=False)

# Volatility on consecutive calendar months only
def volatility(df):
    rows = []
    for (m, p), g in df.sort_values("date").groupby(["market", "product"]):
        g = g.assign(period=g["date"].dt.year * 12 + g["date"].dt.month)
        g["pct"] = g["price_kes_per_kg"].pct_change() * 100
        c = g[g["period"].diff() == 1]
        rows.append({"market": m, "product": p, "n": len(g), "pairs": len(c),
                     "median_abs_pct": c["pct"].abs().median(),
                     "stdev_pct": c["pct"].std() if len(c) >= 8 else None})
    return pd.DataFrame(rows).round(1)

volatility(f).to_csv("data/clean/kpi_volatility.csv", index=False)
volatility(f[~f["flag_outlier"]]).to_csv("data/clean/kpi_volatility_excl_flagged.csv", index=False)
print("Done")
