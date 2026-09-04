# Indiana MSW-only last year vs mileage-plus-population

Do last year’s municipal solid waste county-to-facility shipments beat a mileage-plus-population assignment on held-out quarters?

Two answers, plus what the tons are. Last year wins the cell-by-cell assignment. It loses the county total, because the bar is handed this year’s MSW origin-quarter total. MSW is 50.8% of 2024 Indiana-origin holdout tons, and none of the parent’s cell win is gone: last-year RMSE 3151.5 vs bar 10144.3 on 2572 cells, against 6504.7 vs 16633.0 on 4370. Do not average the first two. Do not omit the third. Locked after this commit. Parent [`indiana_retrac_last_year`](https://github.com/martialsystems/indiana_retrac_last_year) `5800fc3` stays pooled. Gibson [`indiana_retrac_gibson_origin`](https://github.com/martialsystems/indiana_retrac_gibson_origin) `c89de5b` stays pooled Gibson-origin. Fixture skill does not rescue live.

On the 2572 origin-facility-quarter cells where last year exists, last-year RMSE is 3151.5 tons against mileage-plus-population 10144.3. MAE is 853.9 against 3619.9. Cell-level is the logistics question. Origin-quarter RMSE 6769.3 against 0.0 is not a counter-finding: the bar is scaled to the observed MSW county total, so its origin error is zero by construction. Last year is a lag-4 copy of last year’s MSW total. Origin population cancels inside each county’s shares. Confirmation 2025 last-year RMSE 2145.4 against 9959.8 does not reopen the page.

Science lock: public IDEM waste-received XLSX 2021 through 2025 (`e4a8ece1b09c…`), Municipal Solid Waste column only. Not a live Re-TRAC login. Facility set J is 108 train-era MSW receivers (parent J was 152 pooled). 79 facilities sit on IndianaMap coordinates; 37 use the host-county centroid.

Holdout n=3318 origin-facility-quarter MSW cells (2024 Q1 through Q4). Train: 2021 Q1 through 2023 Q4. Confirmation 2025 is out of train and out of J. 92 Indiana origin counties. 31965 out-of-state source rows dropped from the lead. 12064 Indiana-origin source rows had zero MSW and are out of the cells.

![Figure 1. Holdout scatter](logs/in_live/scatter.png)

Figure 1. Holdout MSW tons. Last year RMSE 3151.5 vs mileage-plus-population 10144.3. Tons of error, not a landfill siting.

![Figure 2. Largest-origin RMSE](logs/in_live/rmse_bars.png)

Figure 2. Holdout RMSE in tons. Largest origin counties on the MSW object. County error, not a truck path.

## Live skill (held-out quarters)

Locked from `logs/in_live/stage_c_report.json`. RMSE in tons. 7/N counts are not the method.

| Universe | Last year RMSE | Bar RMSE | n |
|----------|---------------:|---------:|--:|
| Intersection cells (last year present) | 3151.5 | 10144.3 | 2572 |
| All reported holdout MSW cells | | 9069.1 | 3318 |
| Origin-quarter totals | 6769.3 | 0.0 | 368 |

Parent citation `5800fc3`, not recomputed: 6504.7 vs 16633.0 on 4370; origin-total 23313.3 vs 0.0. MSW assignment ratio 3.22 against parent 2.56.

### Largest MSW origins (holdout RMSE, tons)

| Origin | Last year | Mileage-plus-population | Holdout MSW tons | n |
|--------|----------:|------------------------:|-----------------:|--:|
| Marion | 7385 | 31888 | 2168254 | 96 |
| Lake | 3400 | 28591 | 1144845 | 54 |
| Elkhart | 13982 | 20097 | 514022 | 39 |
| Allen | 2504 | 21612 | 471970 | 48 |
| Hamilton | 8100 | 14218 | 468739 | 62 |
| Porter | 2690 | 9188 | 403097 | 62 |
| Tippecanoe | 3067 | 8484 | 379553 | 43 |
| Madison | 804 | 12162 | 309327 | 58 |
| St. Joseph | 2404 | 12726 | 306133 | 31 |
| Monroe | 3895 | 9664 | 289695 | 43 |
| Clark | 4145 | 13875 | 257466 | 25 |
| Delaware | 1168 | 12020 | 248425 | 38 |

### 2024 tons by type, parent top 12 origins

One table, not a model. Pooled 2024 tons, then the MSW share, top type, top facility, GIS type. Why the next git is not a county clone.

| Origin | 2024 pooled tons | MSW share | Top type | Top facility | Next git |
|--------|-----------------:|----------:|----------|--------------|----------|
| Marion | 3404326 | 63.7% | Municipal Solid Waste | 49-01 Southside Landfill Incorporated (Municipal Solid Waste Landfill), 29.0% | Real MSW volume. Not a county clone. |
| Lake | 2165375 | 52.9% | Municipal Solid Waste | 45-29 US Steel Gary Works Nonmunicipal SW LF (Non-Municipal Solid Waste Landfill), 33.4% | Real MSW volume. Not a county clone. |
| Porter | 1581568 | 25.5% | Other Non-Municipal | 64-10 Cleveland-Cliffs LLC (Restricted Waste Site Type I), 39.6% | Different object. Not a county clone. |
| Gibson | 1540946 | 1.2% | Flue Gas Desulfurization Waste | 26-06 Gibson Generating Station RWS I South Landfill (Restricted Waste Site Type I), 97.8% | Already locked. Footnote. |
| Vermillion | 770947 | 1.2% | Alternate Daily Cover/Reuse | 83-12 Cayuga RWS I (Restricted Waste Site Type I), 94.0% | Not a repo. Type I at Cayuga RWS I, ADC-labeled, not Gibson FGD. |
| Hamilton | 707353 | 66.3% | Municipal Solid Waste | 06-06 Boone County Resource Recovery Systems Transfer Station (Transfer Station), 29.5% | Real MSW volume. Not a county clone. |
| Elkhart | 684880 | 75.1% | Municipal Solid Waste | 20-04 Elkhart County Landfill (Municipal Solid Waste Landfill), 38.5% | Real MSW volume. Not a county clone. |
| Allen | 624664 | 75.6% | Municipal Solid Waste | 02-02 National Serv All Landfill (Municipal Solid Waste Landfill), 57.0% | Real MSW volume. Not a county clone. |
| Tippecanoe | 480836 | 78.9% | Municipal Solid Waste | 12-03 Walnut Creek Landfill (Municipal Solid Waste Landfill), 25.3% | Real MSW volume. Not a county clone. |
| Floyd | 448111 | 15.7% | Coal Ash | 22-01 Gallagher Landfill RWS I (Restricted Waste Site Type I), 80.9% | Not a repo. Footnote to Gibson: Gallagher RWS I coal ash. |
| Sullivan | 444983 | 2.7% | Flue Gas Desulfurization Waste | 77-04 Merom Generating Station RWS I (Restricted Waste Site Type I), 96.4% | Not a repo. Gibson-shaped CCR at Merom RWS I. |
| St. Joseph | 428236 | 71.5% | Municipal Solid Waste | 71-04 Green Tech Transfer & Recycling (Transfer Station), 28.5% | Real MSW volume. Not a county clone. |

Vermillion is Type I at Cayuga RWS I (ADC-labeled, 1.2% MSW). Sullivan is Merom Generating Station RWS I (CCR). Floyd is Gallagher RWS I coal ash. None of those is a repo. Porter’s pooled photo-finish was industrial mix; on MSW last year 2690 vs bar 9188.

Inbound-host is the sequel: receiving facility × origin × quarter. Do not start inbound-host here.

## Stage 0

Synthetic counties with planted last-year persistence. Fixture skill does not rescue live.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=src:. python3 scripts/run_fixture.py logs/stage0_fixture
.venv/bin/python -m pytest tests -q
PYTHONPATH=src:. python3 scripts/run_live.py logs/in_live data/raw
```

Empty IDEM XLSX, unmatched origin county, missing facility coordinates, or wrong XLSX SHA stops (`run_live.py` exit 2). Two figures max. Do not overwrite `logs/in_live`.

| File | Role |
|------|------|
| [METHODOLOGY.md](METHODOLOGY.md) | Locked contract |
| [AGENTS.md](AGENTS.md) | Agent rules |
| [CHECKLIST.md](CHECKLIST.md) | Operator list |
| `src/msw/` | MSW join, inverse-miles bar, last year, type table, figures |
| `mswforge/` | GraphForge pin |
