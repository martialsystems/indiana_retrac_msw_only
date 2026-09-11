# Methodology: MSW-only last year vs mileage-plus-population

Question: Do last year’s municipal solid waste county-to-facility shipments beat a mileage-plus-population assignment on held-out quarters?

This file is the contract. If a later run disagrees with it, the run is wrong.

## Label

Rows: Indiana origin county × receiving facility × calendar quarter.

Lead tons: the Municipal Solid Waste column only. Coal ash, flue-gas desulfurization waste, construction/demolition, foundry, other non-municipal, and alternate daily cover / reuse are out of the cell tons and out of facility set J. Restricted Waste Site Type I is out of the lead because those tons are not MSW. A Type I site that received MSW keeps those MSW tons. A Type I site with zero MSW vanishes.

Zero-MSW cells are omitted, not stored as zeros.

Out-of-state origin is dropped from the lead and counted in the footnote. Unmatched county names fail closed.

Parent `5800fc3` stays pooled. This tree does not restamp it.

## Stream

Public IDEM quarterly waste-received XLSX, 2021 through 2025, SHA-256 `e4a8ece1b09c478498b9d55454b1700fbc2856ae2c30280d2e532777a94f2023`. The science lock is that file, not a live Re-TRAC Connect login.

Facility coordinates: IndianaMap authorized operating solid waste facilities, name-matched. If the GIS name is missing, the host-county centroid from the facility ID prefix `XX-YY`.

Origin population: 2020 Census `ESTIMATESBASE2020`, frozen. Not holdout-year ACS.

## Contestant

Last year, same quarter: `last_ijq = MSW tons_{i,j,q-4}`. Same origin, same facility, four quarters earlier. Not a calendar-year total.

A holdout cell is scored against last year only when last year is also present.

## Bar

For each origin-quarter with an observed MSW total `T_iq`, split tons across train-era Indiana MSW receivers J with weights

`w_ij = pop_i / (miles_ij + ε)` with `ε = 1` mile.

`miles_ij`: great-circle miles from origin county centroid to facility coordinates. Road miles is a sequel.

Assignment: `hat_ijq = T_iq * w_ij / sum_{k in J} w_ik`.

Facility set J: Indiana facilities that received Indiana-origin MSW in train (2021 Q1 through 2023 Q4). Holdout and confirmation do not add a destination to the bar. A new 2024 facility gets bar mass 0.

Origin population is in the numerator of every destination for a fixed origin, so it cancels inside a single county’s shares. For one origin this bar is inverse-miles. The name stays mileage-plus-population as locked; the miles term is the assignment.

The bar is scaled to the observed MSW origin-quarter total, so origin-total bar RMSE is 0 by construction.

## Split

| Block | Quarters | Role |
|-------|----------|------|
| Train | 2021 Q1 through 2023 Q4 | Facility set J from MSW rows. Not a fit. |
| Holdout | 2024 Q1 through 2024 Q4 | Product. Last year is 2023. |
| Confirmation | 2025 Q1 through 2025 Q4 | Out of train and out of J. Reopen only if 2025 reverses the holdout cell sign. |

## How to keep score

Three results. Do not average the first two. Do not bury the third.

1. Cell assignment. Holdout RMSE in tons on origin-facility-quarter cells where last year exists. MAE second. Bar RMSE on all reported holdout MSW cells is a second line.
2. Origin-quarter totals. Last year can miss this year’s MSW volume. The bar cannot.
3. What the tons are. MSW share of 2024 Indiana-origin holdout tons, plus how much of the parent’s cell win disappears.

Parent citation, frozen, not recomputed: last year 6,504.7 vs bar 16,633.0 on 4,370 intersection cells. Origin-total 23,313.3 vs 0.0. Locked `5800fc3`.

Cell-win disappearance:

- Parent assignment ratio: 16,633.0 / 6,504.7 = 2.56.
- MSW assignment ratio: bar RMSE / last-year RMSE on the MSW intersection.
- Remaining: `(R_msw - 1) / (2.56 - 1)`. If last year no longer beats the bar, remaining is 0.
- RMSE subtraction across objects is refused.

## Diagnostic table

One table, not a model. Parent’s top 12 origins, 2024 pooled tons by type and top facility (IDEM name plus GIS `facility_type`). It is why Vermillion, Sullivan, and Floyd are not the next git.

## Figures

1. Holdout scatter: last year and the bar vs observed MSW tons on the intersection, 1:1. Caption: tons of error, not a landfill siting.
2. Two-answer RMSE bars. Panel A: cell assignment. Panel B: origin-quarter totals. Caption: two answers; do not average.

Two figures max.

## Residual

Great-circle miles, not a truck path. Host-county centroids inflate bar error on those rows. Confirmation cannot reopen the holdout.

## Fixture

Synthetic counties and facilities with planted last-year persistence. Fixture skill does not rescue live.
