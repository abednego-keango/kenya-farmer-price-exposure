from pathlib import Path
import re
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
raw = ROOT / "data" / "raw" / "wfp_food_prices_ken.csv"
clean = ROOT / "data" / "clean"

MARKETS = [
    "Eldoret town (Uasin Gishu)",
    "Kangemi (Nairobi)",
    "Kathonzweni (Makueni)",
    "Kibuye (Kisumu)",
]
PRODUCTS = [
    "Tomatoes", "Kale", "Onions (dry)", "Potatoes (Irish, white)",
    "Cabbage", "Maize (white, dry)", "Beans (rosecoco)",
]

def kg_from_unit(u):
    u = str(u).strip().upper()
    if u == "KG":
        return 1.0
    m = re.search(r"([\d.]+)\s*KG", u)
    return float(m.group(1)) if m else None

df = pd.read_csv(raw)
df["date"] = pd.to_datetime(df["date"])
panel = df[
    df["market"].isin(MARKETS)
    & df["commodity"].isin(PRODUCTS)
    & (df["pricetype"] == "Wholesale")
    & (df["date"] >= "2021-01-01")
    & (df["date"] <= "2026-09-30")
].copy()
panel["kg_in_unit"] = panel["unit"].map(kg_from_unit)
panel = panel.dropna(subset=["kg_in_unit"])
panel["price_kes_per_kg"] = panel["price"] / panel["kg_in_unit"]
panel["year"] = panel["date"].dt.year
panel["month"] = panel["date"].dt.month

fact = panel[[
    "date", "year", "month", "market", "commodity", "unit",
    "kg_in_unit", "price", "price_kes_per_kg", "currency",
]].rename(columns={"commodity": "product", "price": "price_unit_kes"})

dim_market = (
    df[df["market"].isin(MARKETS)]
    [["market", "admin1", "admin2", "latitude", "longitude"]]
    .drop_duplicates()
)
dim_product = fact[["product", "unit", "kg_in_unit"]].drop_duplicates()

fact.to_csv(clean / "fact_prices.csv", index=False)
dim_market.to_csv(clean / "dim_market.csv", index=False)
dim_product.to_csv(clean / "dim_product.csv", index=False)

print("FACT ROWS", len(fact))
print("\nBY MARKET")
print(fact.groupby("market").size())
print("\nBY PRODUCT")
print(fact.groupby("product").size())
print("\nDIM MARKET")
print(dim_market)
print("\nDIM PRODUCT")
print(dim_product)
