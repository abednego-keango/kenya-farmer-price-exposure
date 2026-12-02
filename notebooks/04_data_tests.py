from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
fact = pd.read_csv(ROOT / "data" / "clean" / "fact_prices.csv")
fact["date"] = pd.to_datetime(fact["date"])

MARKETS = {
    "Eldoret town (Uasin Gishu)",
    "Kangemi (Nairobi)",
    "Kathonzweni (Makueni)",
    "Kibuye (Kisumu)",
}
PRODUCTS = {
    "Tomatoes", "Kale", "Onions (dry)", "Potatoes (Irish, white)",
    "Cabbage", "Maize (white, dry)", "Beans (rosecoco)",
}

dupes = fact.duplicated(["date", "market", "product"], keep=False)
neg = fact["price_kes_per_kg"] <= 0
missing = fact[["date", "market", "product", "price_kes_per_kg"]].isna().any(axis=1)
bad_mkt = ~fact["market"].isin(MARKETS)
bad_prd = ~fact["product"].isin(PRODUCTS)
bad_kg = fact["kg_in_unit"] <= 0
window = (fact["date"] < "2021-01-01") | (fact["date"] > "2026-09-30")

rows = [
    ("unique_date_market_product", int(dupes.sum())),
    ("price_per_kg_positive", int(neg.sum())),
    ("no_missing_keys", int(missing.sum())),
    ("known_markets", int(bad_mkt.sum())),
    ("known_products", int(bad_prd.sum())),
    ("kg_in_unit_positive", int(bad_kg.sum())),
    ("inside_2021_2026_window", int(window.sum())),
]
out = pd.DataFrame(rows, columns=["test", "fail_count"])
out["status"] = out["fail_count"].map(lambda n: "PASS" if n == 0 else "FAIL")
print(out.to_string(index=False))
print("\nFACT ROWS", len(fact))
if dupes.any():
    print("\nDUPLICATES")
    print(fact.loc[dupes, ["date", "market", "product", "price_kes_per_kg"]])
