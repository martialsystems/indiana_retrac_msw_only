# Copyright (c) 2026 Martial Systems LLC
"""Live IDEM XLSX + GIS. Empty Indiana rows or unmatched origin county stops."""

from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from msw.config import REPO_ROOT, XLSX_SHA256
from msw.counties import load_counties
from msw.errors import FetchError
from msw.facilities import load_gis, load_gis_catalog, locate_all
from msw.xlsx import parse_received


def fetch_live(
    *, cache_dir: Path
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]], dict[str, dict[str, Any]], dict[str, Any]]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    xlsx = cache_dir / "reporting_sw_quarterly_report_2025.xlsx"
    gis_path = cache_dir / "facilities.geojson"
    cty_path = cache_dir / "indiana_counties.json"
    if not xlsx.is_file():
        xlsx = REPO_ROOT / "data" / "raw" / "reporting_sw_quarterly_report_2025.xlsx"
    if not gis_path.is_file():
        gis_path = REPO_ROOT / "data" / "raw" / "facilities.geojson"
    if not cty_path.is_file():
        cty_path = REPO_ROOT / "data" / "raw" / "indiana_counties.json"
    if not xlsx.is_file() or xlsx.stat().st_size == 0:
        raise FetchError("empty IDEM quarterly XLSX")
    digest = hashlib.sha256(xlsx.read_bytes()).hexdigest()
    if digest != XLSX_SHA256:
        raise FetchError(f"IDEM XLSX sha256 {digest} != locked {XLSX_SHA256}")
    counties = load_counties(cty_path)
    rows, stats = parse_received(xlsx, counties=counties)
    gis = load_gis(gis_path)
    gis_catalog = load_gis_catalog(gis_path)
    facilities = locate_all(rows, gis=gis, counties=counties)
    meta = {
        "n_rows": len(rows),
        "n_counties": len({r["origin_key"] for r in rows}),
        "n_facilities": len(facilities),
        "xlsx": str(xlsx),
        "xlsx_sha256": digest,
        "live_retrac_login": False,
        "gis_catalog": gis_catalog,
        **stats,
    }
    return rows, counties, facilities, meta
