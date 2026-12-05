# Kenya farmer price exposure (2021–2026)

Wholesale market prices for seven crops in four Kenyan markets, cleaned and checked to address one question:

**Where are farmers most exposed to price instability and loss, and what would a distributor have to deliver for a farm-gate bid to still make sense?**

In this repo, *exposure* means wholesale price instability and glut frequency, used as a proxy. It does not measure farmer income, farm-gate prices, or post-harvest loss.

This README documents the data, method, and findings. Spreads are **gross** KES per kg (Kangemi minus a comparison market, same month), not profit. Haulage, loading, levies, shrinkage, and early payment are not quantified. Scenario results are built on assumed loss rates from published studies, not on measured outcomes.

## Finding

**Decision.** Where should a distributor look first for farmers exposed to price instability and loss, and what would it have to deliver for a farm-gate bid to make sense?

**Short answer.** In this panel, tomatoes and potatoes carry the most price instability, and Kibuye (Kisumu) shows the widest seasonal swings. A distributor paying the market price would need to cut farm-level loss by about 7–8 percentage points to raise farmer income per harvested tonne by 10%, or about 11–12 points if it pays 5% below market. The loss figures are scenario assumptions from published studies, not measured outcomes.

### 1. Where price instability is highest (January 2021 – September 2026)

| Measure | Staples | Perishables |
|---|---|---|
| Volatility (std. dev. of monthly % change) | Maize 10–16%; beans 5–17% | Tomatoes 18–30%; potatoes 21–26%; onions 19–26% (excluding one flagged row) |
| Seasonal amplitude (KES/kg) | Maize 12–20 | Tomatoes 13–85; potatoes 24–44 |

- The widest seasonal swings are Kibuye tomatoes (85 KES/kg against a median of 107) and Kibuye potatoes (44).
- Kathonzweni tomatoes show a low amplitude (13), but many of its prices repeat the same value, so this may reflect reporting practice.
- Kale and cabbage are left out of the headline because kale looks unstable and cabbage's unit is unverified.
- Glut share did not separate staples from perishables in the Kangemi series checked (maize about 20% and 10%, tomatoes about 12.5% and 7.5%, using full-series and same-year medians), so this finding rests on volatility and amplitude.

### 2. The Nairobi price premium is small or absent

Kangemi (Nairobi) was cheaper than most comparison markets. Nairobi was higher in most months only for:

| Route | Median gross spread | Nairobi higher | n |
|---|---|---|---|
| Kathonzweni tomatoes | +12.1 KES/kg | 88% | 25 |
| Eldoret potatoes | +2.2 KES/kg | 64% | 36 |
| Eldoret onions | +4.9 KES/kg | 57% | 30 |

Kathonzweni onions are a tie (+0.3 KES/kg, 52% of 23 months). Kibuye was above Kangemi for every crop (median ratio 1.13 for maize to 1.62 for tomatoes). These are gross spreads before haulage, handling, levies, shrinkage, and early payment, so none of these routes is shown to be profitable, and the data do not support a general "buy upcountry, sell in Nairobi" approach.

### 3. What a distributor would have to deliver (scenario)

Loss rate needed for a 10% gain in farmer income per harvested tonne:

| Crop | Starting loss | Needed at market price | Needed if paying 5% below market |
|---|---|---|---|
| Tomatoes | 28% | 20.8% | 16.6% |
| Onions (dry) | 30% | 23.0% | 18.9% |
| Potatoes (Irish, white) | 23% | 15.3% | 10.8% |
| Maize (white, dry) | 25% | 17.5% | 13.2% |
| Kale (proxy) | 30% | 23.0% | 18.9% |
| Beans (rosecoco) | 7.7% | not achievable | not achievable |

If a distributor reached its own stated 5% loss rate (a company claim, not verified), farmer income per harvested tonne would rise about 32% at the market price and about 19% even at 10% below market (tomatoes, central baseline).

### Call

Test tomatoes and potatoes first, with Kibuye as the market showing the widest seasonal swings. A distributor's bid is only interesting if it can show a loss reduction of roughly 7–8 points at market price (11–12 if it pays 5% less) and still cover its own handling costs, which this analysis does not quantify. Maize and beans show the least price instability in this panel.

### Confidence and what would change it

| Part | Confidence | Why |
|---|---|---|
| Volatility and amplitude | Medium | Four markets, at least 3 years of 8+ months per amplitude cell, one flagged-row sensitivity check |
| City vs comparison market spreads | Medium for direction and size; low for profit | Gross only |
| Scenario results | Low to medium | Loss rates come from studies of different design and scope; kale is a proxy |

This would change with farm-gate prices, volumes and rejection rates, distributor wastage data, haulage costs, a verified cabbage unit, and an explanation of Kibuye's tomato premium.

## Source

- WFP food prices for Kenya, via the Humanitarian Data Exchange: https://data.humdata.org/dataset/wfp-food-prices-for-kenya (`data/raw/wfp_food_prices_ken.csv`).
- Licence: Creative Commons Attribution for Intergovernmental Organisations (CC BY-IGO). Contains data from WFP.
- These are recorded **market** prices. They are not farm-gate trades, Twiga invoices, or a costed logistics model.

## Scope

| Item | Detail |
|---|---|
| Price type | Wholesale only |
| Window | January 2021 – September 2026 |
| Markets | Eldoret town (Uasin Gishu); Kangemi (Nairobi); Kathonzweni (Makueni); Kibuye (Kisumu) |
| Products | Beans (rosecoco); Cabbage; Kale; Maize (white, dry); Onions (dry); Potatoes (Irish, white); Tomatoes |

The raw file contains observations to 15 October 2026. The window was fixed in Phase 1 as January 2021 – September 2026, so the October 2026 observations in the raw file are not included in the panel.

Product names follow the WFP labels for this window. The older labels "Maize (white)" and "Beans (dry)" belong to the earlier staples project, [kenya-staple-price-gaps](https://github.com/abednego-keango/kenya-staple-price-gaps), and are not used here. Potato colours and bean varieties are not mixed.

"Comparison market" is used for Eldoret, Kathonzweni, and Kibuye because WFP data do not show where produce originates.

## Units (as recorded)

| Product | Recorded unit | kg in unit |
|---|---|---|
| Maize (white, dry), Beans (rosecoco) | 90 KG | 90 |
| Potatoes (Irish, white), Kale | 50 KG | 50 |
| Tomatoes | 64 KG | 64 |
| Onions (dry) | 13 KG | 13 |
| Cabbage | 126 KG | 126 |

**Cabbage: unit as recorded, unverified.** All 122 cabbage rows are 126 KG. Kibuye cabbage has only 6 rows, too few for spread claims, so it stays in the panel but is not headlined.

Prices are stored both as `price_unit_kes` (per bag) and `price_kes_per_kg` (bag price ÷ kg in unit). All KPI work uses `price_kes_per_kg`.

## Panel

- `data/clean/fact_prices.csv`: **956** rows (834 shortlist rows + 122 cabbage rows), with no duplicate market-product-month rows.
- By market: Eldoret 287, Kangemi 251, Kibuye 230, Kathonzweni 188.
- By product: Maize (white, dry) 180; Tomatoes 169; Onions (dry) 148; Potatoes (Irish, white) 148; Cabbage 122; Kale 112; Beans (rosecoco) 77.
- Star files: `dim_market.csv`, `dim_product.csv`.
- Missing months are not filled.

### Data-quality flags (rows kept, not deleted)

Rows are flagged (`flag_outlier`) where `price_kes_per_kg` is more than 3× or less than ⅓ of that market-product's median. The rule flags **7 rows**:

| Date | Market | Product | KES/kg | Series median |
|---|---|---|---|---|
| 2021-04-15 | Kibuye (Kisumu) | Onions (dry) | 294.23 | 92.30 |
| 2021-08-15 | Kibuye (Kisumu) | Potatoes (Irish, white) | 16.00 | 80.00 |
| 2022-08-15 | Eldoret town (Uasin Gishu) | Cabbage | 10.25 | 32.50 |
| 2022-09-15 | Eldoret town (Uasin Gishu) | Kale | 10.00 | 31.60 |
| 2024-03-15 | Eldoret town (Uasin Gishu) | Tomatoes | 6.67 | 64.95 |
| 2024-04-15 | Kathonzweni (Makueni) | Onions (dry) | 215.00 | 68.35 |
| 2026-07-15 | Kibuye (Kisumu) | Kale | 95.19 | 30.82 |

Each is a suspected recording error until verified. The Eldoret tomato row (426.88 KES for a 64 KG crate) follows a February 2024 value of about 60 KES/kg. Flagged rows are excluded in the "excluding flagged rows" comparisons below, and kept elsewhere.

## Tests

Python checks in `notebooks/04_data_tests.py` (not a dbt project): uniqueness, positive prices, window, and expected markets and products. Last run: all tests passed on 956 fact rows. The outlier flag is a warning, not a test failure.

## Definitions

| KPI | Definition | Reported when |
|---|---|---|
| Spread | Kangemi price minus comparison-market price, same calendar month, KES/kg (gross) | At least 8 paired months (n shown beside every spread) |
| Volatility | Sample standard deviation of % change between **consecutive calendar months** (pairs separated by a missing month are dropped) | At least 8 consecutive pairs |
| Seasonal amplitude | Median across years of (year max − year min), KES/kg | Only years with at least 8 months, and only if at least 3 such years |
| Glut share | Share of months below 80% of a median (full-series and same-year medians both reported) | At least 8 months |
| Kibuye/Kangemi ratio | Median of Kibuye price ÷ Kangemi price, same month | At least 8 pairs |

## Observed facts (not a Finding)

### Volatility

Standard deviation of consecutive-month % change, by product, across markets with at least 8 pairs:

| Product | Range across markets |
|---|---|
| Maize (white, dry) | about 10–16% |
| Beans (rosecoco) | about 5–17% |
| Tomatoes | about 18–30% |
| Potatoes (Irish, white) | about 21–26% |
| Onions (dry) | about 19–26% (Kibuye is 72% with the flagged 2021-04 row, 19% without it) |
| Cabbage | about 20–47% (unit unverified) |
| Kale | about 20–51% (see Limits) |

Staples are calmer than the perishables on these four markets. Beans rest on few pairs (13 to 19 per qualifying market).

**Eldoret tomatoes** show how one value can distort volatility: about 30% across 36 consecutive pairs and about 26% after excluding the fall into 6.67 (35 pairs). The typical absolute monthly move is about 16%. The rebound to May 2024 spans a missing April, so the consecutive-month rule already excludes it. An earlier calculation that did not restrict to consecutive months gave about 189% and is superseded.

### Seasonal amplitude

Only cells with at least 3 years of 8+ months are reported. Excluding flagged rows changes none of them by more than 0.6 KES/kg.

| Market | Product | Amplitude (KES/kg) | n months | Years |
|---|---|---|---|---|
| Eldoret | Cabbage | 24.4 | 45 | 4 |
| Eldoret | Kale | 60.0 | 40 | 3 |
| Eldoret | Maize (white, dry) | 12.4 | 44 | 3 |
| Eldoret | Potatoes (Irish, white) | 24.1 | 44 | 3 |
| Eldoret | Tomatoes | 38.1 | 43 | 3 |
| Kangemi | Maize (white, dry) | 19.8 | 49 | 3 |
| Kangemi | Potatoes (Irish, white) | 28.8 | 43 | 3 |
| Kangemi | Tomatoes | 33.9 | 40 | 3 |
| Kathonzweni | Onions (dry) | 15.0 | 40 | 3 |
| Kathonzweni | Tomatoes | 13.1 | 39 | 3 |
| Kibuye | Kale | 14.7 | 41 | 3 |
| Kibuye | Maize (white, dry) | 15.6 | 49 | 4 |
| Kibuye | Potatoes (Irish, white) | 44.0 | 45 | 3 |
| Kibuye | Tomatoes | 85.1 | 47 | 3 |

Kibuye tomatoes show the widest range (85.1 KES/kg against a median of 107). Cells with fewer than 3 qualifying years are not headlined (Eldoret beans: 2 years; Kangemi cabbage: 2; Kathonzweni kale: 0; Kibuye beans: 1).

### Glut share

Share of months below 80% of the series median, using the full-series median and the same-year median:

| Series (Kangemi) | n | Full-series median | Same-year median |
|---|---|---|---|
| Tomatoes | 40 | about 12.5% | about 7.5% |
| Maize (white, dry) | 49 | about 20% | about 10% |
| Cabbage (unit unverified) | 32 | about 34% | about 16% |

Both medians are reported because a full-series median can be pulled by a cheap era or a trend. Cabbage is shown only to illustrate the method.

### Kibuye vs Kangemi

Kibuye's median price is above Kangemi's for every crop with enough pairs:

| Product | Median ratio | n |
|---|---|---|
| Maize (white, dry) | about 1.13 | 39 |
| Tomatoes | about 1.62 | 32 |
| Beans (rosecoco) | about 1.32 | 12 |
| Onions (dry) | about 1.42 | 18 |
| Potatoes (Irish, white) | about 1.39 | 31 |
| Kale | about 1.26 | 16 |
| Cabbage | about 3.88 | 5 (excluded) |

This points to a broad Kisumu premium or a grade mix. Tomatoes stand out at 1.62, so a tomato-specific crate or grade issue cannot be ruled out.

### City vs comparison market

Gross spreads, Kangemi minus comparison market, same month (n ≥ 8):

| Product | Comparison market | n | Median (KES/kg) | Nairobi higher |
|---|---|---|---|---|
| Beans (rosecoco) | Eldoret | 20 | −15.8 | 25% |
| Beans (rosecoco) | Kibuye | 12 | −30.0 | 0% |
| Cabbage* | Eldoret | 29 | −13.5 | 24% |
| Cabbage* | Kathonzweni | 22 | −15.1 | 9% |
| Kale | Eldoret | 16 | −11.5 | 38% |
| Kale | Kibuye | 16 | −6.2 | 12% |
| Maize (white, dry) | Eldoret | 34 | −3.7 | 35% |
| Maize (white, dry) | Kathonzweni | 26 | −1.3 | 35% |
| Maize (white, dry) | Kibuye | 39 | −6.1 | 15% |
| Onions (dry) | Eldoret | 30 | +4.9 | 57% |
| Onions (dry) | Kathonzweni | 23 | +0.3 | 52% |
| Onions (dry) | Kibuye | 18 | −23.8 | 11% |
| Potatoes (Irish, white) | Eldoret | 36 | +2.2 | 64% |
| Potatoes (Irish, white) | Kathonzweni | 16 | −4.9 | 31% |
| Potatoes (Irish, white) | Kibuye | 31 | −17.2 | 13% |
| Tomatoes | Eldoret | 31 | −4.8 | 39% |
| Tomatoes | Kathonzweni | 25 | +12.1 | 88% |
| Tomatoes | Kibuye | 32 | −35.6 | 3% |

*Cabbage unit unverified.

Kangemi is cheaper than most comparison markets, especially Kibuye. Nairobi's price is higher in most months for Kathonzweni tomatoes (about +12 KES/kg in 88% of 25 months), Eldoret potatoes (about +2, 64% of 36), Eldoret onions (about +5, 57% of 30), and, marginally, Kathonzweni onions (about +0.3, 52% of 23, essentially a tie).

**Excluded from claims** (kept in the panel): Kathonzweni Beans (rosecoco), n = 2; Kibuye Cabbage, n = 6 (5 paired months).

## Scenario analysis: loss and price sensitivity (assumptions, not findings)
 
The WFP file has no information on spoilage or farmer income, so this section does not measure either. It asks a "what would have to be true" question using loss rates taken from published studies.
 
**Logic.** Farmer income per harvested tonne = price × (1 − share lost). A buyer such as a distributor could raise that by cutting losses, by paying a better price, or both. The grid shows the change in income for each combination, relative to a stated starting loss rate. A pay-less-than-market case is included because a distributor takes a margin.
 
**What this does not show.** It does not show that any distributor reduced losses or raised farmer income. Loss rates come from different studies that measure different things (volume or value, farm stage or whole chain), mostly from single counties and often from farmer self-reports. Check the original source before quoting a figure.
 
### Baseline loss rates used
 
| Crop | Scenario | Loss | Source and measure | Evidence |
|---|---|---|---|---|
| Tomatoes | low | 16.4% | Farmer-stage loss, % of value; IFPRI/A4NH 2021, Laikipia County | direct |
| Tomatoes | central | 28% | Whole-chain loss, % of value; same Laikipia survey | direct |
| Tomatoes | high | 72% | Average farmer-reported loss, small sample in Mwea (Kenyatta University repository, 2023) | weak |
| Onions (dry) | low | 10% | Loss attributed to rots by about 40% of respondents; AJFAND 2021 | weak |
| Onions (dry) | central | 30% | Farm-level postharvest loss, mainly rotting; AJFAND 2021 | direct |
| Onions (dry) | high | 60% | Horticulture-wide upper bound, not onion-specific; COMESA, as reported by The Star, 2024 | proxy |
| Potatoes (Irish, white) | central | 23% | National production lost annually (estimates of 19–23%; an older estimate about 37%); IFPRI 2026 | direct |
| Maize (white, dry) | central | 25% | APHLIS 24.9% (2010) and 16.7% (2019); ICIPE 21–29% after 6 months of storage | direct, range 17–36% |
| Beans (rosecoco) | central | 7.7% | Storage loss from insects over 4 months, one stage only; ICIPE policy brief | weak |
| Kale | central | 30% | Leafy-vegetable proxy (12.6–34.4% economic loss for African nightshade; up to 50% in reviews) | proxy, not kale-specific |
 
Cabbage is left out: no crop-specific loss figure was found and its price unit is unverified. Tomatoes and onions get low, central, and high scenarios because their published ranges are widest. The other crops use the central value only.
 
### Example grid: tomatoes, central baseline (28% loss)
 
Change in farmer income per harvested tonne, by new loss rate (rows) and change in price paid to the farmer (columns):
 
| New loss rate | Price −10% | Price −5% | Price 0% | Price +5% | Price +10% |
|---|---|---|---|---|---|
| 28% (no change) | −10.0% | −5.0% | 0.0% | +5.0% | +10.0% |
| 20% | 0.0% | +5.6% | +11.1% | +16.7% | +22.2% |
| 15% | +6.2% | +12.2% | +18.1% | +24.0% | +29.9% |
| 10% | +12.5% | +18.8% | +25.0% | +31.3% | +37.5% |
| 5% | +18.8% | +25.3% | +31.9% | +38.5% | +45.1% |
| 2.5% | +21.9% | +28.6% | +35.4% | +42.2% | +49.0% |
 
Grids for every crop and scenario are in `data/clean/sensitivity_grid.csv`.
 
### Break-even: what loss rate gives a 10% income gain?
 
| Crop | Scenario | Starting loss | Loss needed if price is unchanged | Loss needed if buyer pays 5% below market |
|---|---|---|---|---|
| Tomatoes | low | 16.4% | 8.0% | 3.2% |
| Tomatoes | central | 28% | 20.8% | 16.6% |
| Tomatoes | high | 72% | 69.2% | 67.6% |
| Onions (dry) | low | 10% | 1.0% | not achievable |
| Onions (dry) | central | 30% | 23.0% | 18.9% |
| Onions (dry) | high | 60% | 56.0% | 53.7% |
| Potatoes (Irish, white) | central | 23% | 15.3% | 10.8% |
| Maize (white, dry) | central | 25% | 17.5% | 13.2% |
| Beans (rosecoco) | central | 7.7% | not achievable | not achievable |
| Kale | central | 30% | 23.0% | 18.9% |
 
"Not achievable" means the required loss rate would be below zero, so no loss reduction alone could deliver the gain. In the central scenarios, a distributor paying the market price would need to cut loss by roughly 7–8 percentage points for a 10% gain, and by about 11–12 points if it pays 5% less. Under the high baselines, grids show very large gains from big loss cuts because the starting loss is assumed to be so high. The break-even table is the better guide there.
 
**A claim, not evidence.** An IFC press release (2018) quoted Twiga as limiting post-harvest losses to 5%, against 30% in informal markets. That is a company statement. It is included only as a "stated best case", which is why the grid has 5% and 2.5% rows.
 
### Files
 
| File | Contents |
|---|---|
| `data/clean/loss_rates_sourced.csv` | Baseline loss rates with measure, source, and evidence quality |
| `data/clean/sensitivity_grid.csv` | Income change for every crop, scenario, new loss rate, and price change |
| `data/clean/breakeven_10pct.csv` | Loss rate needed for a 10% income gain at each price change |
| `notebooks/10_sensitivity_grid.py` | Script that produces all three files |

## Dashboards

![Price Explorer dashboard](dashboards/01_price_explorer.png)

Interactive Tableau Public workbook: [Open the Tableau dashboards](https://public.tableau.com/views/KenyaFarmerPriceExposureWhereWholesalePricesSwingandWhataDistributorWouldHavetoDeliver/PriceExplorer)

| Dashboard | What it shows |
|---|---|
| Price Explorer | Monthly wholesale price by product and market, with an option to exclude flagged rows |
| Exposure Scorecard | Volatility, seasonal amplitude, glut share, and Kangemi-minus-comparison spreads, with n shown |
| Scenario Simulator | Income-change heat map, break-even loss rates, and a what-if calculator, with the evidence quality of each baseline |

Screenshots are in `dashboards/`.

## KPI files

| File | Contents |
|---|---|
| `data/clean/kpi_volatility.csv` | Consecutive-month volatility (pairs, median absolute % change, standard deviation) |
| `data/clean/kpi_volatility_excl_flagged.csv` | Consecutive-month volatility excluding the 7 flagged rows |
| `data/clean/kpi_spreads.csv` | Gross Kangemi-minus-comparison-market spreads |
| `data/clean/kpi_extra.csv` | Seasonal amplitude and glut share (minimum n = 8) |
| `data/clean/kpi_coverage.csv` | n, consecutive pairs, years with 8+ months |
| `data/clean/outliers_flagged.csv` | The 7 flagged rows |
| `data/clean/loss_rates_sourced.csv` | Baseline loss rates from published studies, with measure, source, and evidence quality |
| `data/clean/sensitivity_grid.csv` | Change in farmer income per harvested tonne for each crop, scenario, new loss rate, and price change |
| `data/clean/breakeven_10pct.csv` | Loss rate needed for a 10% income gain at each price change |

## How to reproduce

Requires Python 3 with pandas and numpy (`requirements.txt`). From the repository root (Windows paths shown; use forward slashes on macOS or Linux):

```text
python notebooks\01_phase1_clean.py
python notebooks\02_cabbage_units.py
python notebooks\03_star_panel.py
python notebooks\04_data_tests.py
python notebooks\05_kpis.py
python notebooks\07_extra_kpis.py
python notebooks\08_robustness_checks.py
python notebooks\09_flags_and_volatility.py
python notebooks\10_sensitivity_grid.py
```

| `data/clean/scenario_demo.csv` | Superseded by the sourced grid above. Kept for reference only: 15% vs 5% loss and +0/+3 KES/kg extras are stated assumptions, not measured costs |

`06_scenario.py` regenerates the labelled demo file only and is not part of the core pipeline.

Columns in `fact_prices.csv`: `date`, `year`, `month`, `market`, `product`, `unit`, `kg_in_unit`, `price_unit_kes`, `price_kes_per_kg`, `currency`, `flag_outlier`.

## Limits

- WFP data are monthly market observations, not transactions.
- Not farm-gate prices.
- No costed haulage, early-payment, or 48-hour-pay model. Twiga-style early pay is a separate operational claim, not in this file.
- Coverage is uneven; thin cells stay in the panel and out of claims.
- Cabbage kilograms are as recorded, unverified.
- Kale prices look unstable (Eldoret amplitude of 60 KES/kg against a median of about 32; Kibuye volatility about 50%) and may mix bag or bundle sizes. Treat kale results with caution.
- Many Kathonzweni tomato prices repeat the same value (for example, KES 2,560 per crate, 40 KES/kg), so its low volatility may partly reflect reporting practice.
- Four markets cannot represent Kenya as a whole.
- Loss rates are from published studies of different design and scope, not from this dataset.

## Status

Tableau dashboards: published. Finding: written above.

**Open items:** verify the cabbage unit; check whether Kibuye's tomato premium reflects crate or grade differences; obtain farm-gate prices and real loss data. **Possible extensions:** load the star schema into DuckDB and re-express the tests in dbt.
