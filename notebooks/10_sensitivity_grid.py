"""Phase 6: sourced loss-and-price sensitivity grid.

Scenario analysis built on stated assumptions. It is NOT a finding and it does
not use measured costs or measured losses from the WFP price file.

Idea: farmer income per harvested tonne = price x (1 - share lost).
The grid shows how that income changes when a buyer (for example a distributor)
changes the loss rate and/or the price paid.

Run from the repository root:
    python notebooks/10_sensitivity_grid.py

Writes to data/clean/:
    loss_rates_sourced.csv   baseline loss rates, with source and evidence quality
    sensitivity_grid.csv     income change for each new-loss x price-change cell
    breakeven_10pct.csv      loss needed for a +10% income gain at each price change
"""
from pathlib import Path

import pandas as pd

OUT = Path("data/clean")
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# 1. Baseline loss rates (% of harvest or value lost before reaching a buyer)
#    Measures differ by study (volume vs value, farm stage vs whole chain).
#    Check the original source before quoting any figure publicly.
# ---------------------------------------------------------------------------
LOSS_ROWS = [
    # crop, scenario, loss_pct, measure, source, evidence_quality
    ("Tomatoes", "low", 16.4,
     "Farmer-stage loss, % of original value (Laikipia County survey)",
     "IFPRI/A4NH, 2021, post-harvest losses and food safety in tomatoes, Laikipia County",
     "direct"),
    ("Tomatoes", "central", 28.0,
     "Whole-chain loss, % of original value (Laikipia County survey)",
     "IFPRI/A4NH, 2021, post-harvest losses and food safety in tomatoes, Laikipia County",
     "direct"),
    ("Tomatoes", "high", 72.0,
     "Average farmer-reported loss (small sample, Mwea)",
     "Factors Influencing Tomato Post-harvest Losses in Mwea, Kenya (Kenyatta University repository, 2023)",
     "weak (small sample, self-reported)"),
    ("Onions (dry)", "low", 10.0,
     "Loss attributed to rots by about 40% of respondents (farm level)",
     "Postharvest losses of bulb onion in selected sub-counties of Kenya (AJFAND, 2021)",
     "weak (partial finding)"),
    ("Onions (dry)", "central", 30.0,
     "Farm-level postharvest loss, mainly rotting",
     "Postharvest losses of bulb onion in selected sub-counties of Kenya (AJFAND, 2021)",
     "direct"),
    ("Onions (dry)", "high", 60.0,
     "Horticulture-wide upper bound, not onion-specific",
     "COMESA postharvest loss plan, as reported by The Star, 15 May 2024",
     "proxy"),
    ("Potatoes (Irish, white)", "central", 23.0,
     "National production lost annually (estimates of 19-23%; an older estimate is about 37%)",
     "IFPRI, 2026, pre- and postharvest losses in the Irish potato value chain in Kenya",
     "direct"),
    ("Maize (white, dry)", "central", 25.0,
     "Postharvest loss (APHLIS 24.9% for 2010; 16.7% for 2019; ICIPE 21-29% after 6 months of storage)",
     "APHLIS Kenya maize tables; ICIPE policy brief on postharvest losses in Kenya",
     "direct (range 17-36%)"),
    ("Beans (rosecoco)", "central", 7.7,
     "Storage loss from insects over 4 months (single stage)",
     "ICIPE policy brief on postharvest losses in Kenya",
     "weak (one storage-stage figure)"),
    ("Kale", "central", 30.0,
     "Leafy-vegetable proxy (12.6-34.4% economic loss for African nightshade; up to 50% in reviews)",
     "Gogo et al., 2017 supply-chain study; Frontiers in Sustainable Food Systems, 2023 review",
     "proxy (not kale-specific)"),
]
loss = pd.DataFrame(
    LOSS_ROWS,
    columns=["crop", "scenario", "loss_pct", "measure", "source", "evidence_quality"],
)
loss.to_csv(OUT / "loss_rates_sourced.csv", index=False)

# ---------------------------------------------------------------------------
# 2. Grid settings
# ---------------------------------------------------------------------------
NEW_LOSS_LEVELS = [50, 40, 30, 20, 15, 10, 5, 2.5]   # candidate loss rates after buyer involvement
# (only levels below a crop's baseline are used for that crop)
PRICE_CHANGES = [-10, -5, 0, 5, 10]       # % change in price paid to the farmer
TARGET_GAIN = 10                          # % income gain used for break-even


def income_change_pct(l0, l1, price_pct):
    """% change in income per harvested tonne, from loss l0 to l1 (both in %)."""
    return ((1 + price_pct / 100) * (1 - l1 / 100) / (1 - l0 / 100) - 1) * 100


def required_loss_pct(l0, price_pct, gain_pct):
    """Loss rate (%) that delivers gain_pct income gain at a given price change."""
    return 100 * (1 - (1 + gain_pct / 100) * (1 - l0 / 100) / (1 + price_pct / 100))


# ---------------------------------------------------------------------------
# 3. Build grid and break-even tables
# ---------------------------------------------------------------------------
grid_rows, be_rows = [], []
for r in loss.itertuples():
    l0 = r.loss_pct
    levels = [l0] + [x for x in NEW_LOSS_LEVELS if x < l0]
    for l1 in levels:
        for p in PRICE_CHANGES:
            grid_rows.append({
                "crop": r.crop, "scenario": r.scenario,
                "baseline_loss_pct": l0, "new_loss_pct": l1,
                "price_change_pct": p,
                "income_change_pct": round(income_change_pct(l0, l1, p), 1),
            })
    for p in PRICE_CHANGES:
        need = required_loss_pct(l0, p, TARGET_GAIN)
        be_rows.append({
            "crop": r.crop, "scenario": r.scenario,
            "baseline_loss_pct": l0, "price_change_pct": p,
            "required_loss_pct": round(need, 1) + 0.0,
            "loss_cut_points": round(l0 - need, 1) + 0.0,
            "achievable": need >= 0,
        })

grid = pd.DataFrame(grid_rows)
be = pd.DataFrame(be_rows)
grid.to_csv(OUT / "sensitivity_grid.csv", index=False)
be.to_csv(OUT / "breakeven_10pct.csv", index=False)

# ---------------------------------------------------------------------------
# 4. Self-check against a hand calculation, then print a summary
# ---------------------------------------------------------------------------
check = income_change_pct(28, 20, 0)
assert abs(check - 11.1) < 0.1, check          # 0.80 / 0.72 - 1
check = required_loss_pct(28, 0, 10)
assert abs(check - 20.8) < 0.1, check          # 1 - 1.10 * 0.72

print("Grid rows:", len(grid), "| break-even rows:", len(be))
print("\nBreak-even for +10% income at unchanged price (loss must fall to):")
print(be[be.price_change_pct == 0][
    ["crop", "scenario", "baseline_loss_pct", "required_loss_pct", "loss_cut_points"]
].to_string(index=False))
print("\nExample grid, Tomatoes central:")
ex = grid[(grid.crop == "Tomatoes") & (grid.scenario == "central")]
print(ex.pivot(index="new_loss_pct", columns="price_change_pct",
               values="income_change_pct").sort_index(ascending=False))
