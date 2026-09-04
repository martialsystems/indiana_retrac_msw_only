# Copyright (c) 2026 Martial Systems LLC
"""Parent cell-win remaining. RMSE subtraction across objects is refused."""

from __future__ import annotations

from msw.config import PARENT_RATIO


def assignment_ratio(last_year_rmse: float, bar_rmse: float) -> float:
    if last_year_rmse <= 0.0:
        return float("inf")
    return float(bar_rmse) / float(last_year_rmse)


def cell_win_remaining(last_year_rmse: float, bar_rmse: float) -> float:
    if not (last_year_rmse < bar_rmse):
        return 0.0
    return (assignment_ratio(last_year_rmse, bar_rmse) - 1.0) / (PARENT_RATIO - 1.0)


def cell_win_gone_pct(last_year_rmse: float, bar_rmse: float) -> float:
    remaining = cell_win_remaining(last_year_rmse, bar_rmse)
    gone = 1.0 - remaining
    if gone < 0.0:
        return 0.0
    if gone > 1.0:
        return 100.0
    return 100.0 * gone
