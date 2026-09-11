# Indiana MSW-only last year vs mileage-plus-population

Do last year’s municipal solid waste county-to-facility shipments beat a mileage-plus-population assignment on held-out quarters?

Two answers, plus what the tons are. Last year wins the cell-by-cell assignment. It loses the county total, because the bar is handed this year’s MSW origin-quarter total. MSW is 50.8% of 2024 Indiana-origin holdout tons, and none of the parent’s cell win is gone: last-year RMSE 3,151.5 vs bar 10,144.3 on 2,572 cells, against 6,504.7 vs 16,633.0 on 4,370. Do not average the first two. Do not omit the third. Locked `19ac5fa`. Parent [`indiana_retrac_last_year`](https://github.com/martialsystems/indiana_retrac_last_year) `5800fc3` stays pooled. Gibson [`indiana_retrac_gibson_origin`](https://github.com/martialsystems/indiana_retrac_gibson_origin) `c89de5b` stays pooled Gibson-origin. Fixture skill does not rescue live.

On the 2,572 origin-facility-quarter cells where last year exists, last-year RMSE is 3,151.5 tons against mileage-plus-population 10,144.3. MAE is 853.9 against 3,619.9. Cell-level is the logistics question. Origin-quarter RMSE 6,769.3 against 0.0 is not a counter-finding: the bar is scaled to the observed MSW county total, so its origin error is zero by construction. Last year is a lag-4 copy of last year’s MSW total. Origin population cancels inside each county’s shares. Confirmation 2025 last-year RMSE 2,145.4 against 9,959.8 does not reopen the page.

Science lock: public IDEM waste-received XLSX 2021 through 2025 (`e4a8ece1b09c…`), Municipal Solid Waste column only. Not a live Re-TRAC login. Facility set J is 108 train-era MSW receivers (parent J was 152 pooled). 79 facilities sit on IndianaMap coordinates; 37 use the host-county centroid.

Holdout n=3,318 origin-facility-quarter MSW cells (2024 Q1 through Q4). Train: 2021 Q1 through 2023 Q4. Confirmation 2025 is out of train and out of J. 92 Indiana origin counties. 31,965 out-of-state source rows dropped from the lead. 12,064 Indiana-origin source rows had zero MSW and are out of the cells.

![Figure 1. Holdout scatter](logs/in_live/scatter.png)

Figure 1. Holdout MSW tons. Last year RMSE 3,151.5 vs mileage-plus-population 10,144.3. Tons of error, not a landfill siting.

![Figure 2. Two-answer RMSE](logs/in_live/rmse_bars.png)

Figure 2. Two answers. Do not average. Panel A: cell assignment RMSE, last year 3,151.5 vs mileage-plus-population 10,144.3. Panel B: origin-quarter total RMSE, last year 6,769.3 vs bar 0.0.

## Live skill (held-out quarters)

Locked from `logs/in_live/stage_c_report.json`. RMSE in tons. 7/N counts are not the method.

| Universe | Last year RMSE | Bar RMSE | n |
|----------|---------------:|---------:|--:|
| Intersection cells (last year present) | 3,151.5 | 10,144.3 | 2,572 |
| All reported holdout MSW cells | | 9,069.1 | 3,318 |
| Origin-quarter totals | 6,769.3 | 0.0 | 368 |

Parent citation `5800fc3`, not recomputed: 6,504.7 vs 16,633.0 on 4,370; origin-total 23,313.3 vs 0.0. MSW assignment ratio 3.22 against parent 2.56.

### Largest MSW origins (holdout RMSE, tons)

| Origin | Last year | Mileage-plus-population | Holdout MSW tons | n |
|--------|----------:|------------------------:|-----------------:|--:|
| Marion | 7,385 | 31,888 | 2,168,254 | 96 |
| Lake | 3,400 | 28,591 | 1,144,845 | 54 |
| Elkhart | 13,982 | 20,097 | 514,022 | 39 |
| Allen | 2,504 | 21,612 | 471,970 | 48 |
| Hamilton | 8,100 | 14,218 | 468,739 | 62 |
| Porter | 2,690 | 9,188 | 403,097 | 62 |
| Tippecanoe | 3,067 | 8,484 | 379,553 | 43 |
| Madison | 804 | 12,162 | 309,327 | 58 |
| St. Joseph | 2,404 | 12,726 | 306,133 | 31 |
| Monroe | 3,895 | 9,664 | 289,695 | 43 |
| Clark | 4,145 | 13,875 | 257,466 | 25 |
| Delaware | 1,168 | 12,020 | 248,425 | 38 |

### 2024 tons by type, parent top 12 origins

One table, not a model. Pooled 2024 tons, then the MSW share, top type, top facility, GIS type. Why the next git is not a county clone.

| Origin | 2024 pooled tons | MSW share | Top type | Top facility | Next git |
|--------|-----------------:|----------:|----------|--------------|----------|
| Marion | 3,404,326 | 63.7% | Municipal Solid Waste | 49-01 Southside Landfill Incorporated (Municipal Solid Waste Landfill), 29.0% | Real MSW volume. Not a county clone. |
| Lake | 2,165,375 | 52.9% | Municipal Solid Waste | 45-29 US Steel Gary Works Nonmunicipal SW LF (Non-Municipal Solid Waste Landfill), 33.4% | Real MSW volume. Not a county clone. |
| Porter | 1,581,568 | 25.5% | Other Non-Municipal | 64-10 Cleveland-Cliffs LLC (Restricted Waste Site Type I), 39.6% | Different object. Not a county clone. |
| Gibson | 1,540,946 | 1.2% | Flue Gas Desulfurization Waste | 26-06 Gibson Generating Station RWS I South Landfill (Restricted Waste Site Type I), 97.8% | Already locked. Footnote. |
| Vermillion | 770,947 | 1.2% | Alternate Daily Cover/Reuse | 83-12 Cayuga RWS I (Restricted Waste Site Type I), 94.0% | Not a repo. Type I at Cayuga RWS I, ADC-labeled, not Gibson FGD. |
| Hamilton | 707,353 | 66.3% | Municipal Solid Waste | 06-06 Boone County Resource Recovery Systems Transfer Station (Transfer Station), 29.5% | Real MSW volume. Not a county clone. |
| Elkhart | 684,880 | 75.1% | Municipal Solid Waste | 20-04 Elkhart County Landfill (Municipal Solid Waste Landfill), 38.5% | Real MSW volume. Not a county clone. |
| Allen | 624,664 | 75.6% | Municipal Solid Waste | 02-02 National Serv All Landfill (Municipal Solid Waste Landfill), 57.0% | Real MSW volume. Not a county clone. |
| Tippecanoe | 480,836 | 78.9% | Municipal Solid Waste | 12-03 Walnut Creek Landfill (Municipal Solid Waste Landfill), 25.3% | Real MSW volume. Not a county clone. |
| Floyd | 448,111 | 15.7% | Coal Ash | 22-01 Gallagher Landfill RWS I (Restricted Waste Site Type I), 80.9% | Not a repo. Footnote to Gibson: Gallagher RWS I coal ash. |
| Sullivan | 444,983 | 2.7% | Flue Gas Desulfurization Waste | 77-04 Merom Generating Station RWS I (Restricted Waste Site Type I), 96.4% | Not a repo. Gibson-shaped CCR at Merom RWS I. |
| St. Joseph | 428,236 | 71.5% | Municipal Solid Waste | 71-04 Green Tech Transfer & Recycling (Transfer Station), 28.5% | Real MSW volume. Not a county clone. |

Vermillion is Type I at Cayuga RWS I (ADC-labeled, 1.2% MSW). Sullivan is Merom Generating Station RWS I (CCR). Floyd is Gallagher RWS I coal ash. None of those is a repo. Porter’s pooled photo-finish was industrial mix; on MSW last year 2,690 vs bar 9,188.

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
