# Kenya farmer price exposure

Public data project on **where Kenyan farmers are most exposed to wholesale price instability and loss**, and **what a distributor would have to deliver** (lower loss, a better price, or both) to make a meaningful difference to farmer income.

This is not a farm-gate survey and not a profit model. It is a **like-for-like wholesale market panel** from WFP Kenya food prices, cleaned in Python, stored as a simple star schema, tested, and summarised with volatility and city–source spreads.

**Repo:** https://github.com/abednego-keango/kenya-farmer-price-exposure

---

## Research question

Where are farmers most exposed to price instability and loss, and what would a distributor have to deliver — lower loss, better price, or both — to make a meaningful difference to farmer income?

---

## Decision this analysis is for

A produce distributor (Twiga-style farm-to-kiosk) deciding **which markets and crops** look most exposed on **price**, so later work can test **loss and pay** with stated assumptions — not pretend those costs are already in the WFP file.

---

## Data

| Item | Detail |
|---|---|
| Source | WFP food prices, Kenya (`wfp_food_prices_ken.csv`) |
| Grain | Monthly market prices (not invoices, not farm-gate, not Twiga orders) |
| Currency / type | KES, **Wholesale** only in this panel |
| Window | January 2021 – September 2026 |
| Markets | Eldoret town (Uasin Gishu), Kangemi (Nairobi), Kibuye (Kisumu), Kathonzweni (Makueni) |
| Products | Maize (white), Beans (dry / rosecoco where present), tomatoes, kale, dry onions, Irish potatoes, cabbage |

Cabbage is converted to **KES per kg** (wholesale bags are **126 KG**). Other products stay on their native bag, then are also expressed per kg for spreads.

**Outliers are flagged, not deleted.** Example: Kibuye onions, 2021-04-15, 13 KG, 3,825 KES (~294/kg).

Missing months are **not filled**. Thin coverage is reported, not hidden (e.g. Kathonzweni beans; Kibuye cabbage).

---

## Skills this repo is meant to show

| Area | What we actually did |
|---|---|
| Python data hygiene | Filter wholesale, window, four markets, shortlist commodities; log row counts |
| Unit consistency | Cabbage only 126 KG wholesale on this panel → KES/kg |
| Star schema | `fact_prices.csv` + `dim_market.csv` + `dim_product.csv` (CSV stand-in for a warehouse) |
| Tests (dbt-like, in Python) | Uniqueness, positive prices, window, expected markets/products — **do not install dbt unless you want a real dbt project** |
| KPIs | Month-on-month volatility; same-month Kangemi minus source **gross** KES/kg |
| Excel | Optional check of tables (classic pivots have no Median) |
| Tableau | Planned after Phase 6 — not built yet |
| Scenario / margin | Phase 6 — **not run yet**; will use **stated assumptions**, not measured haulage or spoilage |

R is not required. Prefer Python.

---

## Pipeline (run from the repo root)

```text
python notebooks\01_phase1_clean.py
python notebooks\02_cabbage_units.py
python notebooks\03_star_panel.py
python notebooks\04_data_tests.py
python notebooks\05_kpis.py
```

| Phase | Script | Status | Output |
|---|---|---|---|
| 1 Clean | `01_phase1_clean.py` | Done | Shortlist wholesale panel (834 rows before cabbage); coverage; 1 flagged outlier |
| 2 Units | `02_cabbage_units.py` | Done | `data/clean/cabbage_units.csv` — 122 rows, all 126 KG |
| 3 Star | `03_star_panel.py` | Done | `fact_prices.csv` **956** rows = 834 + 122 cabbage; dims |
| 4 Tests | `04_data_tests.py` | Done | Seven tests **PASS**, fail_count 0 |
| 5 KPIs | `05_kpis.py` | Done | `kpi_volatility.csv`, `kpi_spreads.csv` |
| 6 Scenario | — | **Not started** | Demo loss / price (assumptions) |
| 7 Dashboard / README findings | — | **Not started** | Tableau-style view; written Finding only when asked |

Phase 1 row trail (logged): raw 29,297 → wholesale 9,400 → 2021–2026 4,991 → four markets 1,466 → shortlist (no cabbage) 834.

### Fact panel (Phase 3)

**956** fact rows.

Markets: Eldoret 287 · Kangemi 251 · Kibuye 230 · Kathonzweni 188.

Products: maize 180 · tomatoes 169 · onions 148 · potatoes 148 · cabbage 122 · kale 112 · beans 77.

Native units: maize/beans 90 kg · potatoes/kale 50 kg · cabbage 126 kg · tomatoes 64 kg · onions 13 kg.

---

## How to read the KPIs (Phase 5)

Spreads are **gross** Kangemi (Nairobi) minus source, **same month only**, in **KES/kg**. They are **not profit**. Haulage, loading, levies, shrinkage, and early pay are **not quantified**.

Working notes (not a Finding):

- Maize is relatively calm (~12–17% month-on-month stdev).
- Eldoret tomatoes ~189% stdev is a **warning** (unstable series), not a bid signal.
- Ignore **Kathonzweni beans n=1** and **Kibuye cabbage n=5** (too thin).
- Nairobi is often **cheaper** than source markets on this panel; Kibuye is often **higher** than Kangemi (e.g. tomatoes about −36 to −42 KES/kg, beans about −30, potatoes about −17 to −22).
- Clearer “city higher” pocket: Kathonzweni tomatoes (median about +12 KES/kg, Nairobi higher in ~88% of paired months). Weaker: Eldoret potatoes (~+2, 64%) and Eldoret onions (~+5, 57%).

Do **not** treat these as farm-gate bids.

---

## Folder layout

```text
data/raw/          wfp_food_prices_ken.csv
data/clean/        fact, dims, cabbage units, KPI tables
notebooks/         01–05 Python scripts
logs/              run logs (must be a folder, not a file)
```

GitHub ignores empty folders — keep a file inside each directory.

---

## Assumptions and limits

- WFP = monthly **market** wholesale prices.
- Compare like with like (commodity, unit, wholesale, same month).
- Gaps and spreads are **gross**, not net margin.
- Coverage is uneven; we do not impute.
- Twiga 48-hour pay is a **separate** operational claim (e.g. IFC-style), not in this CSV.
- No unused haulage or NCPB/cess figures.

---

## Related project

Staple **Nairobi vs Eldoret/Kisumu 90 KG maize and dry beans** (2006–2020) lives in a **different** public repo: [kenya-staple-price-gaps](https://github.com/abednego-keango/kenya-staple-price-gaps). Do not mix the two.

---

## Next

Phase 6: a **demo** loss-and-price scenario with **written assumptions**. Wait until that run before writing a Finding.
