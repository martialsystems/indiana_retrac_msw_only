# Copyright (c) 2026 Martial Systems LLC
"""README lock: question first, three sentences, JSON numbers, type table."""

from __future__ import annotations

from typing import Any

from msw.claims import scan_text
from msw.config import GIBSON_LOCK, PARENT_CITATION, PARENT_LOCK, QUESTION, three_sentences
from msw.qty import fmt_qty, unformatted_quantities
from msw.win import cell_win_gone_pct


def sentences_from_live(live: dict[str, Any]) -> tuple[str, str, str]:
    hold = live["holdout"]
    ly = float(hold["last_year"]["rmse_tons"])
    bar = float(hold["bar"]["rmse_tons"])
    return three_sentences(
        beats=bool(live["last_year_beats_bar"]),
        share_pct=100.0 * float(live["msw_share_holdout"]),
        gone_pct=cell_win_gone_pct(ly, bar),
        ly=ly,
        bar=bar,
        n=int(hold["n_last_year"]),
    )


def check_readme(text: str, live: dict[str, Any], *, repo) -> list[str]:
    del repo
    errors: list[str] = []
    body = "\n".join(text.splitlines()[1:]).lstrip()
    if not body.startswith(QUESTION):
        errors.append("README body does not open with QUESTION")
    for sentence in sentences_from_live(live):
        if sentence not in text:
            errors.append(f"missing required sentence: {sentence}")
    if PARENT_LOCK not in text:
        errors.append("missing parent lock SHA")
    if GIBSON_LOCK not in text:
        errors.append("missing Gibson lock SHA")
    if "Do not average" not in text:
        errors.append("missing do-not-average")
    if "scatter.png" not in text:
        errors.append("missing scatter figure")
    if "rmse_bars.png" not in text:
        errors.append("missing RMSE bars figure")
    if "origin_type_2024" not in text and "2024 tons by type" not in text:
        errors.append("missing origin type diagnostic table")
    if "Vermillion" not in text:
        errors.append("missing Vermillion diagnostic row")
    if "Cayuga" not in text:
        errors.append("missing Cayuga RWS I")
    if "Merom" not in text:
        errors.append("missing Merom RWS I")
    if "indiana_retrac_vermillion" in text.lower():
        errors.append("Vermillion clone advertised")
    if "inbound-host" in text.lower() and "do not start" not in text.lower():
        errors.append("inbound-host started on this page")
    if "Open_the_research_console" in text or "labelColor" in text:
        errors.append("console button leaked")
    if "indiana_wx_pages" in text:
        errors.append("winter pages leaked")
    if "What it is not" in text:
        errors.append("What it is not heading")
    if "\u2014" in text:
        errors.append("decorative em dash")
    if "All rights reserved" in text:
        errors.append("All rights reserved leaked")
    if scan_text(text):
        errors.append(f"banned claims {scan_text(text)}")
    hold = live["holdout"]
    ly = hold["last_year"]["rmse_tons"]
    bar = hold["bar"]["rmse_tons"]
    if fmt_qty(ly, ndigits=1) not in text or fmt_qty(bar, ndigits=1) not in text:
        errors.append("README missing JSON intersection RMSE")
    tot = hold["origin_total"]["last_year_rmse"]
    if tot is not None and fmt_qty(tot, ndigits=1) not in text:
        errors.append("README missing JSON origin-total RMSE")
    cite = PARENT_CITATION
    if fmt_qty(cite["intersection_last_year_rmse"], ndigits=1) not in text:
        errors.append("missing parent cell citation")
    if fmt_qty(cite["intersection_bar_rmse"], ndigits=1) not in text:
        errors.append("missing parent cell citation")
    if fmt_qty(cite["n_intersection"]) not in text:
        errors.append("missing parent n")
    bare = unformatted_quantities(text)
    if bare:
        errors.append(f"unformatted quantities {bare[:12]}")
    if ".venv/bin/python -m pytest" not in text:
        errors.append("missing venv pytest")
    if "mswforge/" not in text:
        errors.append("missing mswforge pin")
    if live.get("lead_ton_col") != "Municipal Solid Waste":
        errors.append("live lead is not MSW")
    table = live.get("origin_type_2024") or []
    if len(table) != 12:
        errors.append("origin type table is not 12 rows")
    return errors
