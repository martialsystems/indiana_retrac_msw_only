# Copyright (c) 2026 Martial Systems LLC
"""One table, not a model: parent top-12 origins, 2024 type mix, top facility."""

from __future__ import annotations

from typing import Any

from msw.config import ALL_TON_COLS, LEAD_TON_COL, PARENT_TOP12
from msw.counties import key_name


def _top_type(types: dict[str, float]) -> str:
    return max(ALL_TON_COLS, key=lambda c: float(types.get(c) or 0.0))


def next_git_note(
    *,
    origin: str,
    msw_share: float,
    gis_type: str,
    top_type: str,
    top_id: str,
) -> str:
    rws = "Restricted Waste Site Type I" in (gis_type or "")
    if origin == "Gibson":
        return "Already locked. Footnote."
    if origin == "Vermillion":
        return "Not a repo. Type I at Cayuga RWS I, ADC-labeled, not Gibson FGD."
    if origin == "Sullivan":
        return "Not a repo. Gibson-shaped CCR at Merom RWS I."
    if origin == "Floyd":
        return "Not a repo. Footnote to Gibson: Gallagher RWS I coal ash."
    if origin == "Porter":
        return "Different object. Not a county clone."
    if msw_share < 0.10 and rws:
        return f"Not a repo. Type I / low MSW at {top_id}. Footnote to Gibson."
    if msw_share >= 0.50:
        return "Real MSW volume. Not a county clone."
    return f"Mixed ({top_type}). Not a county clone."


def build_origin_type_table(
    stats: dict[str, Any],
    *,
    counties: dict[str, dict[str, Any]],
    gis_catalog: dict[str, dict[str, str]],
) -> list[dict[str, Any]]:
    by_name = {rec["name"]: rec["key"] for rec in counties.values()}
    type_by_origin = stats.get("origin_2024_type_tons") or {}
    fac_by_origin = stats.get("origin_2024_facilities") or {}
    rows: list[dict[str, Any]] = []
    for name in PARENT_TOP12:
        ok = by_name.get(name) or key_name(name)
        types = type_by_origin.get(ok) or {c: 0.0 for c in ALL_TON_COLS}
        pooled = float(sum(float(types.get(c) or 0.0) for c in ALL_TON_COLS))
        msw = float(types.get(LEAD_TON_COL) or 0.0)
        ccr = float(types.get("Coal Ash") or 0.0) + float(
            types.get("Flue Gas Desulfurization Waste") or 0.0
        )
        top_type = _top_type(types) if pooled else ""
        facs = fac_by_origin.get(ok) or {}
        top_id = ""
        top_xlsx = ""
        top_tons = 0.0
        if facs:
            top_id, rec = max(facs.items(), key=lambda kv: float(kv[1].get("pooled_tons") or 0.0))
            top_xlsx = str(rec.get("facility_name") or "")
            top_tons = float(rec.get("pooled_tons") or 0.0)
        gis = gis_catalog.get(top_id) or {}
        gis_type = str(gis.get("facility_type") or "")
        gis_name = str(gis.get("name") or "")
        msw_share = (msw / pooled) if pooled else 0.0
        rows.append(
            {
                "origin": name,
                "origin_key": ok,
                "pooled_tons": pooled,
                "msw_tons": msw,
                "msw_share": msw_share,
                "ccr_share": (ccr / pooled) if pooled else 0.0,
                "top_type": top_type,
                "top_type_share": (float(types.get(top_type) or 0.0) / pooled) if pooled and top_type else 0.0,
                "top_facility_id": top_id,
                "top_facility_xlsx_name": top_xlsx,
                "top_facility_gis_name": gis_name,
                "top_facility_gis_type": gis_type,
                "top_facility_share": (top_tons / pooled) if pooled else 0.0,
                "types": {c: float(types.get(c) or 0.0) for c in ALL_TON_COLS},
                "next_git": next_git_note(
                    origin=name,
                    msw_share=msw_share,
                    gis_type=gis_type,
                    top_type=top_type,
                    top_id=top_id,
                ),
            }
        )
    return rows
