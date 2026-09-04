# Copyright (c) 2026 Martial Systems LLC
"""Stage 0 fixture. Live fetch-or-stop. Two figures. MSW last year vs inverse-miles."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from msw.claims import require_clean, require_paths_clean
from msw.config import PARENT_CITATION, PARENT_LOCK, QUESTION, REPO_ROOT
from msw.errors import StageOrderError
from msw.fetch import fetch_live
from msw.figure import write_two
from msw.fixture import build_fixture
from msw.skill import score
from msw.split import assert_split
from msw.types_table import build_origin_type_table
from msw.win import assignment_ratio, cell_win_gone_pct, cell_win_remaining
from mswforge.gate import require_observed, require_two_answers
from mswforge.observe import answers_averaged, observe

_ARRAY_KEYS = ("obs_ly", "pred_ly", "obs_bar", "pred_bar")


def _public_block(block: dict[str, Any]) -> dict[str, Any]:
    return {k: v for k, v in block.items() if k not in _ARRAY_KEYS}


def _jsonable(report: dict[str, Any]) -> dict[str, Any]:
    out = dict(report)
    if isinstance(out.get("holdout"), dict):
        out["holdout"] = _public_block(out["holdout"])
    if isinstance(out.get("confirm"), dict):
        out["confirm"] = _public_block(out["confirm"])
    return out


def _run(
    log_dir: Path,
    *,
    rows: list[dict[str, Any]],
    counties: dict[str, dict[str, Any]],
    facilities: dict[str, dict[str, Any]],
    fixture: bool,
    extra: dict[str, Any] | None = None,
) -> dict[str, Any]:
    require_clean(QUESTION, source="question")
    fit = score(rows, counties=counties, facilities=facilities)
    assert_split(
        confirm_in_train=bool(fit["confirm_in_train"]),
        confirm_in_j=bool(fit["confirm_in_j"]),
        random_split=bool(fit["random_split"]),
    )
    readme_text = ""
    readme_path = REPO_ROOT / "README.md"
    if readme_path.is_file():
        readme_text = readme_path.read_text(encoding="utf-8")
    require_two_answers(
        answers_averaged=answers_averaged(
            fit["holdout"],
            bool(fit["last_year_beats_bar"]),
            str(fit["holdout"].get("cover") or "") + "\n" + readme_text,
        ),
        thread_id="two_mem",
    )
    locked_live = (REPO_ROOT / "logs" / "in_live").resolve()
    already = (locked_live / "stage_c_report.json").is_file()
    overwrite = (not fixture) and log_dir.resolve() == locked_live and already
    mem_live = {
        "holdout": fit["holdout"],
        "last_year_beats_bar": fit["last_year_beats_bar"],
        "parent_lock": PARENT_LOCK,
    }
    obs = observe(
        REPO_ROOT,
        live=mem_live,
        fixture=fixture,
        overwrite_frozen_sheet=overwrite,
    )
    if overwrite:
        raise StageOrderError("refusing to overwrite frozen logs/in_live")
    require_observed(obs, fixture=fixture, thread_id="run")
    paths = write_two(log_dir, fit=fit, live=not fixture)
    ly = float(fit["holdout"]["last_year"]["rmse_tons"])
    bar = float(fit["holdout"]["bar"]["rmse_tons"])
    log_dir.mkdir(parents=True, exist_ok=True)
    report: dict[str, Any] = {
        "stage": "0" if fixture else "C",
        "fixture": fixture,
        "question": QUESTION,
        "contestant": "last_year",
        "bar": "mileage_plus_population",
        "lead_ton_col": "Municipal Solid Waste",
        "ridge": False,
        "hgb": False,
        "sklearn_contestant": False,
        "live_retrac_login": False,
        "winter_page_hero": False,
        "xlsx_ok": True,
        "coords_ok": True,
        "units": {"skill": "rmse_tons"},
        "figures": paths,
        "parent_lock": PARENT_LOCK,
        "parent_citation": PARENT_CITATION,
        **{k: fit[k] for k in (
            "n_rows",
            "n_train",
            "n_holdout",
            "n_confirm",
            "n_facilities_j",
            "n_holdout_only_facilities",
            "n_gis",
            "n_centroid",
            "holdout",
            "confirm",
            "confirm_in_train",
            "confirm_in_j",
            "random_split",
            "train_years",
            "holdout_years",
            "confirm_years",
            "origin_pop_cancels",
            "last_year_beats_bar",
        )},
    }
    if extra:
        report.update(extra)
    if not fixture:
        report["msw_assignment_ratio"] = assignment_ratio(ly, bar)
        report["parent_assignment_ratio"] = float(PARENT_CITATION["intersection_bar_rmse"]) / float(
            PARENT_CITATION["intersection_last_year_rmse"]
        )
        report["cell_win_remaining"] = cell_win_remaining(ly, bar)
        report["cell_win_gone_pct"] = cell_win_gone_pct(ly, bar)
    payload = _jsonable(report)
    require_clean(json.dumps(payload, default=str), source="report")
    dest = log_dir / ("stage0_report.json" if fixture else "stage_c_report.json")
    dest.write_text(json.dumps(payload, indent=2, default=str) + "\n", encoding="utf-8")
    if not fixture:
        table = payload.get("origin_type_2024") or []
        (log_dir / "origin_type_2024.json").write_text(
            json.dumps(table, indent=2) + "\n", encoding="utf-8"
        )
    readme = REPO_ROOT / "README.md"
    require_paths_clean([readme, dest] if readme.is_file() else [dest])
    return report


def stage0_fixture(log_dir: Path) -> dict[str, Any]:
    rows, counties, facilities = build_fixture()
    return _run(log_dir, rows=rows, counties=counties, facilities=facilities, fixture=True)


def run_live(log_dir: Path, *, cache_dir: Path) -> dict[str, Any]:
    rows, counties, facilities, meta = fetch_live(cache_dir=cache_dir)
    catalog = meta.pop("gis_catalog", {})
    table = build_origin_type_table(meta, counties=counties, gis_catalog=catalog)
    extra = {
        "fetch_meta": {k: v for k, v in meta.items() if k not in ("origin_2024_type_tons", "origin_2024_facilities")},
        "msw_share_holdout": meta["msw_share_holdout"],
        "holdout_msw_tons": meta["holdout_msw_tons"],
        "holdout_pooled_tons": meta["holdout_pooled_tons"],
        "origin_type_2024": table,
    }
    return _run(
        log_dir,
        rows=rows,
        counties=counties,
        facilities=facilities,
        fixture=False,
        extra=extra,
    )
