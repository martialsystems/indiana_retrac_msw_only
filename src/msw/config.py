# Copyright (c) 2026 Martial Systems LLC
"""Locked MSW-only last year vs origin-pop / miles."""

from __future__ import annotations

from pathlib import Path

from msw.qty import fmt_qty

QUESTION = (
    "Do last year’s municipal solid waste county-to-facility shipments beat a "
    "mileage-plus-population assignment on held-out quarters?"
)
USER_AGENT = "MartialSystemsResearch/indiana_retrac_msw_only"
MAX_FIGURES = 2
MILE_EPS = 1.0
EARTH_MI = 3958.7613

TRAIN_YEARS = (2021, 2022, 2023)
HOLDOUT_YEARS = (2024,)
CONFIRM_YEARS = (2025,)

LEAD_TON_COL = "Municipal Solid Waste"
ALL_TON_COLS = (
    "Municipal Solid Waste",
    "Construction/Demolition",
    "Foundry",
    "Coal Ash",
    "Flue Gas Desulfurization Waste",
    "Other Non-Municipal",
    "Alternate Daily Cover/Reuse",
)
TON_COLS = ALL_TON_COLS

IDEM_XLSX_URL = "https://www.in.gov/idem/waste/files/reporting_sw_quarterly_report_2025.xlsx"
GIS_URL = (
    "https://gisdata.in.gov/server/rest/services/Hosted/"
    "Authorized_Operating_Solid_Waste_Facilities/FeatureServer/2120/query"
    "?where=1%3D1&outFields=sw_program_id,facility_name,county,facility_type"
    "&returnGeometry=true&outSR=4326&f=geojson"
)
RETRAC_LOGIN = "https://app.re-trac.com/"
XLSX_SHA256 = "e4a8ece1b09c478498b9d55454b1700fbc2856ae2c30280d2e532777a94f2023"

REPO_ROOT = Path(__file__).resolve().parents[2]
INDEX_GIST = "https://gist.github.com/martialsystems/66b896b0a4a0b8cba2b478aef64312f3"
PARENT_REPO = "https://github.com/martialsystems/indiana_retrac_last_year"
PARENT_LOCK = "5800fc3"
GIBSON_REPO = "https://github.com/martialsystems/indiana_retrac_gibson_origin"
GIBSON_LOCK = "c89de5b"
SHEET_LOCK = "19ac5fa"

PARENT_CITATION = {
    "sha": PARENT_LOCK,
    "repo": PARENT_REPO,
    "intersection_last_year_rmse": 6504.7,
    "intersection_bar_rmse": 16633.0,
    "n_intersection": 4370,
    "origin_total_last_year_rmse": 23313.3,
    "origin_total_bar_rmse": 0.0,
}
PARENT_RATIO = (
    PARENT_CITATION["intersection_bar_rmse"] / PARENT_CITATION["intersection_last_year_rmse"]
)

PARENT_TOP12 = (
    "Marion",
    "Lake",
    "Porter",
    "Gibson",
    "Vermillion",
    "Hamilton",
    "Elkhart",
    "Allen",
    "Tippecanoe",
    "Floyd",
    "Sullivan",
    "St. Joseph",
)

LIVE_SCATTER_SUBTITLE = (
    "Holdout MSW tons. Last year vs mileage-plus-population. Tons of error, not a landfill siting."
)
LIVE_BARS_SUBTITLE = (
    "Two answers. Do not average. Cell assignment RMSE is last year vs mileage-plus-population. "
    "Origin-quarter total RMSE is last year vs the bar, which is 0 by construction."
)
FIXTURE_SCATTER_SUBTITLE = "Fixture planted last-year persistence. Does not rescue live."
FIXTURE_BARS_SUBTITLE = "Fixture RMSE. Does not rescue live."


def three_sentences(
    *,
    beats: bool,
    share_pct: float,
    gone_pct: float,
    ly: float,
    bar: float,
    n: int,
) -> tuple[str, str, str]:
    s1 = (
        "Last year wins the cell-by-cell assignment."
        if beats
        else "Last year loses the cell-by-cell assignment."
    )
    s2 = (
        "It loses the county total, because the bar is handed this year’s MSW "
        "origin-quarter total."
    )
    if gone_pct < 0.5:
        gone_bit = "none of the parent’s cell win is gone"
    else:
        gone_bit = f"{gone_pct:.0f}% of the parent’s cell win is gone"
    s3 = (
        f"MSW is {share_pct:.1f}% of 2024 Indiana-origin holdout tons, and "
        f"{gone_bit}: last-year RMSE {fmt_qty(ly, ndigits=1)} vs bar "
        f"{fmt_qty(bar, ndigits=1)} on {fmt_qty(n)} cells, against "
        f"{fmt_qty(PARENT_CITATION['intersection_last_year_rmse'], ndigits=1)} vs "
        f"{fmt_qty(PARENT_CITATION['intersection_bar_rmse'], ndigits=1)} on "
        f"{fmt_qty(PARENT_CITATION['n_intersection'])}."
    )
    return (s1, s2, s3)
