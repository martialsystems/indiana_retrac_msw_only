# Copyright (c) 2026 Martial Systems LLC

import json
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def test_origin_type_table_twelve_and_footnotes() -> None:
    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    table = live["origin_type_2024"]
    assert len(table) == 12
    by = {r["origin"]: r for r in table}
    assert set(by) == {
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
    }
    gibson = by["Gibson"]
    assert gibson["top_facility_id"] == "26-06"
    assert "Restricted Waste Site Type I" in gibson["top_facility_gis_type"]
    assert gibson["msw_share"] < 0.05
    assert "Not a repo" not in gibson["next_git"]
    assert "Already locked" in gibson["next_git"]
    verm = by["Vermillion"]
    assert verm["top_facility_id"] == "83-12"
    assert "Restricted Waste Site Type I" in verm["top_facility_gis_type"]
    assert verm["msw_share"] < 0.05
    assert "ADC" in verm["next_git"] or "Cayuga" in verm["next_git"]
    assert "Not a repo" in verm["next_git"]
    sull = by["Sullivan"]
    assert sull["top_facility_id"] == "77-04"
    assert sull["ccr_share"] > 0.9
    assert "Not a repo" in sull["next_git"]
    floyd = by["Floyd"]
    assert floyd["top_facility_id"] == "22-01"
    assert "Not a repo" in floyd["next_git"]
    porter = by["Porter"]
    assert "Not a county clone" in porter["next_git"]
    marion = by["Marion"]
    assert marion["msw_share"] > 0.5
    assert "Real MSW volume" in marion["next_git"]
    disk = json.loads((REPO / "logs" / "in_live" / "origin_type_2024.json").read_text(encoding="utf-8"))
    assert [r["origin"] for r in disk] == [r["origin"] for r in table]


def test_no_vermillion_git_in_this_tree() -> None:
    root = REPO
    assert not (root / "src" / "vermillion").exists()
    text = (root / "AGENTS.md").read_text(encoding="utf-8")
    assert "indiana_retrac_vermillion" not in text.lower()
    assert "Do not start inbound-host" in text or "do not start an inbound-host" in text.lower()
