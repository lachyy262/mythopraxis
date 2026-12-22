"""Check that the published org-blueprint numbers match the saved pilot data."""

import json
import runpy
from pathlib import Path

PILOT = Path(__file__).resolve().parents[1] / "research/pilots/org-blueprint"


def test_company_results_match_the_saved_verdicts(capsys):
    runpy.run_path(str(PILOT / "company/tally.py"))["main"]()
    tally = capsys.readouterr().out
    report = (PILOT / "results.md").read_text(encoding="utf-8")
    assert "agreed on 539 of 540" in tally and "539 of 540" in report
    for passed in ("89/180", "176/180", "175/180"):
        assert passed in tally
        assert passed.replace("/", " of ") in report


def test_rebuild_scores_match_the_report():
    scores = json.loads((PILOT / "repo/rebuild-scores.json").read_text(encoding="utf-8"))
    report = (PILOT / "results.md").read_text(encoding="utf-8")
    for arm in ("facts", "why", "story"):
        passed = [scores["counted_tests"] - len(scores["failed"][f"{arm}-{run}"]) for run in (1, 2, 3)]
        assert ", ".join(map(str, passed)) in report
