# Copyright (c) 2026 Martial Systems LLC

import json
from pathlib import Path

from msw.claims import scan_text
from msw.config import QUESTION
from msw.readme_lock import check_readme, sentences_from_live

REPO = Path(__file__).resolve().parents[1]


def test_readme_opens_with_the_question() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    body = "\n".join(text.splitlines()[1:]).lstrip()
    assert body.startswith(QUESTION)
    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    ly = live["holdout"]["last_year"]["rmse_tons"]
    bar = live["holdout"]["bar"]["rmse_tons"]
    assert f"{ly:.1f}" in text
    assert f"{bar:.1f}" in text
    tot = live["holdout"]["origin_total"]["last_year_rmse"]
    assert f"{tot:.1f}" in text
    for sentence in sentences_from_live(live):
        assert sentence in text
    assert "Do not average" in text
    assert "5800fc3" in text
    assert "c89de5b" in text
    assert "6504.7" in text
    assert "16633.0" in text
    assert "mswforge/" in text
    assert "scatter.png" in text
    assert "rmse_bars.png" in text
    assert "Vermillion" in text
    assert "Cayuga" in text
    assert ".venv/bin/python -m pytest" in text
    assert "Open_the_research_console" not in text
    assert "labelColor" not in text
    assert "indiana_wx_pages" not in text
    assert "indiana_retrac_vermillion" not in text.lower()
    assert scan_text(text) == []
    assert "\u2014" not in text
    assert "What it is not" not in text
    assert "METHODOLOGY.md" in text
    assert check_readme(text, live, repo=REPO) == []


def test_omitting_third_sentence_fails_check() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    third = sentences_from_live(live)[2]
    cut = text.replace(third, "")
    errors = check_readme(cut, live, repo=REPO)
    assert any("missing required sentence" in e for e in errors)
