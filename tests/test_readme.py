# Copyright (c) 2026 Martial Systems LLC

import json
from pathlib import Path

from msw.claims import scan_text
from msw.config import QUESTION
from msw.qty import fmt_qty, unformatted_quantities
from msw.readme_lock import check_readme, sentences_from_live

REPO = Path(__file__).resolve().parents[1]


def test_readme_opens_with_the_question() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    body = "\n".join(text.splitlines()[1:]).lstrip()
    assert body.startswith(QUESTION)
    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    ly = live["holdout"]["last_year"]["rmse_tons"]
    bar = live["holdout"]["bar"]["rmse_tons"]
    assert fmt_qty(ly, ndigits=1) in text
    assert fmt_qty(bar, ndigits=1) in text
    tot = live["holdout"]["origin_total"]["last_year_rmse"]
    assert fmt_qty(tot, ndigits=1) in text
    for sentence in sentences_from_live(live):
        assert sentence in text
    assert "Do not average" in text
    assert "5800fc3" in text
    assert "c89de5b" in text
    assert "6,504.7" in text
    assert "16,633.0" in text
    assert "4,370" in text
    assert "49-01" in text
    assert "19ac5fa" in text
    assert "5800fc3" in text
    assert unformatted_quantities(text) == []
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
    for name in ("METHODOLOGY.md", "AGENTS.md", "CHECKLIST.md"):
        assert unformatted_quantities((REPO / name).read_text(encoding="utf-8")) == []


def test_omitting_third_sentence_fails_check() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    third = sentences_from_live(live)[2]
    cut = text.replace(third, "")
    errors = check_readme(cut, live, repo=REPO)
    assert any("missing required sentence" in e for e in errors)


def test_bare_quantity_fails_readme_check() -> None:
    text = (REPO / "README.md").read_text(encoding="utf-8")
    live = json.loads((REPO / "logs" / "in_live" / "stage_c_report.json").read_text(encoding="utf-8"))
    dirty = text.replace("3,151.5", "3151.5", 1)
    errors = check_readme(dirty, live, repo=REPO)
    assert any("unformatted quantities" in e for e in errors)
