from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
fact = pd.read_csv(ROOT / "data" / "clean" / "fact_prices.csv")
fact["date"] = pd.to_datetime(fact["date"])
if "year" not in fact.columns:
    fact["year"] = fact["date"].dt.year

kg = "price_kes_per_kg"
SKIP = {
    ("Kathonzweni (Makueni)", "Beans (rosecoco)"),
    ("Kibuye (Kisumu)", "Cabbage"),
}
MIN_N = 8
MIN_MONTHS_IN_YEAR = 8

rows = []
for (mkt, prod), g in fact.groupby(["market", "product"]):
    if (mkt, prod) in SKIP or len(g) < MIN_N:
        continue
    med = g[kg].median()
    glut = (g[kg] < 0.8 * med).mean()
    amps = []
    for _, yg in g.groupby("year"):
        if len(yg) < MIN_MONTHS_IN_YEAR:
            continue
        amps.append(yg[kg].max() - yg[kg].min())
    amp = pd.Series(amps).median() if amps else None
    rows.append({
        "market": mkt,
        "product": prod,
        "n": len(g),
        "median_kes_per_kg": round(float(med), 2),
        "median_seasonal_amplitude": None if amp is None or pd.isna(amp) else round(float(amp), 2),
        "glut_share": round(float(glut), 4),
        "years_used_for_amplitude": len(amps),
    })

out = pd.DataFrame(rows).sort_values(["product", "market"])
out_path = ROOT / "data" / "clean" / "kpi_extra.csv"
out.to_csv(out_path, index=False)
print(out.to_string(index=False))
print("WROTE", out_path)
