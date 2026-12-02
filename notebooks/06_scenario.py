from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
clean = ROOT / "data" / "clean"
vol = pd.read_csv(clean / "kpi_volatility.csv")

# DEMO ONLY — not measured in WFP data
BASE_LOSS = 0.20          # 20% of crop assumed lost today
BETTER_LOSS = 0.10        # 10% if handling improves
PRICE_UPLIFT = 0.05       # pay 5% above local median wholesale

keep = vol[vol["n"] >= 12].copy()  # skip thin series
keep["base_net"] = keep["median_price"] * (1 - BASE_LOSS)
keep["better_loss_net"] = keep["median_price"] * (1 - BETTER_LOSS)
keep["better_price_net"] = keep["median_price"] * (1 + PRICE_UPLIFT) * (1 - BASE_LOSS)
keep["both_net"] = keep["median_price"] * (1 + PRICE_UPLIFT) * (1 - BETTER_LOSS)
keep["gain_loss_only"] = keep["better_loss_net"] - keep["base_net"]
keep["gain_price_only"] = keep["better_price_net"] - keep["base_net"]
keep["gain_both"] = keep["both_net"] - keep["base_net"]

out = keep[[
    "market", "product", "n", "median_price",
    "base_net", "gain_loss_only", "gain_price_only", "gain_both",
]]
out.to_csv(clean / "scenario_demo.csv", index=False)
print("DEMO scenario (KES per kg). Assumptions: 20%→10% loss, +5% price.")
print("Not haulage, not farm-gate, not Twiga contracts.\n")
print(out.round(2).to_string(index=False))
