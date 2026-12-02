from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = ROOT / "data" / "raw" / "wfp_food_prices_ken.csv"
out = ROOT / "data" / "clean" / "cabbage_units.csv"

df = pd.read_csv(raw)
df["date"] = pd.to_datetime(df["date"])
markets = [
    "Eldoret town (Uasin Gishu)",
    "Kangemi (Nairobi)",
    "Kathonzweni (Makueni)",
    "Kibuye (Kisumu)",
]
cab = df[
    df["commodity"].str.contains("Cabbage", case=False, na=False)
    & (df["pricetype"] == "Wholesale")
    & df["market"].isin(markets)
    & (df["date"] >= "2021-01-01")
    & (df["date"] <= "2026-09-30")
].copy()

print("ROWS", len(cab))
print("\nUNITS")
print(cab.groupby(["market", "commodity", "unit"]).size().reset_index(name="n"))
print("\nPRICE SAMPLE (min / median / max by unit)")
print(cab.groupby("unit")["price"].agg(["count", "min", "median", "max"]))
cab.to_csv(out, index=False)
print("\nWrote", out)

