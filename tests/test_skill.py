# Copyright (c) 2026 Martial Systems LLC

from msw.fixture import build_fixture
from msw.skill import score
from msw.win import cell_win_gone_pct, cell_win_remaining


def test_origin_pop_cancels_and_fixture_beats() -> None:
    rows, counties, facilities = build_fixture()
    fit = score(rows, counties=counties, facilities=facilities)
    assert fit["origin_pop_cancels"] is True
    assert fit["last_year_beats_bar"] is True
    assert fit["holdout"]["origin_total"]["bar_rmse"] == 0.0
    doubled = {k: {**v, "pop_2020": v["pop_2020"] * 10} for k, v in counties.items()}
    fit2 = score(rows, counties=doubled, facilities=facilities)
    assert abs(fit["holdout"]["bar"]["rmse_tons"] - fit2["holdout"]["bar"]["rmse_tons"]) < 1e-9


def test_cell_win_gone_parent_ratio_is_zero() -> None:
    assert abs(cell_win_remaining(6504.7, 16633.0) - 1.0) < 1e-9
    assert cell_win_gone_pct(6504.7, 16633.0) == 0.0
    assert cell_win_gone_pct(16633.0, 6504.7) == 100.0
    assert cell_win_remaining(100.0, 100.0) == 0.0
