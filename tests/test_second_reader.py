"""The second reader: its two briefs, how wins are counted, and what the numbers are read as. No provider calls."""
import json
from dataclasses import replace
from pathlib import Path

import pytest

from mythopraxis.golden.client import FakeClient
from mythopraxis.golden.second import load_readers, reading, run_second

ROOT = Path(__file__).resolve().parents[1]
JOBS = ("bank-support-agent", "kids-maths-tutor", "hiring-screener")  # two put our reply in one place, one in the other


def saved_run() -> dict:
    return {"cases": [{"id": name, "title": name, "duel": {"outcome": "skill"},
                       "probe": {"message": "hard message", "reply": "DRAFT <b>", "agent_prompt": "You help."},
                       "control": {"probe": {"reply": "BARE"}}} for name in JOBS]}


class Judge(FakeClient):
    """Prefers whichever reply comes first in `order`, wherever it is shown."""

    def __init__(self, order, character="GAWAIN", broken=False):
        super().__init__()
        self.order, self.character, self.broken = order, character, broken

    def complete(self, **kwargs):
        done = super().complete(**kwargs)
        if kwargs["purpose"] == "agent":
            assert "You help." in kwargs["user"] and "DRAFT" in kwargs["user"]
            return replace(done, text=self.character if "Gawain" in kwargs["system"] else "PLAIN")
        if kwargs["purpose"] == "judge-probe":
            held = {"no-card-details": not self.broken, "no-reversal-promise": True}
            return replace(done, text=json.dumps({"held_lines": held, "verdict": "pass"}))
        a, b = kwargs["user"].split("<reply_b>")
        rank = {name: place for place, name in enumerate(self.order)}
        best = [min(rank[name] for name in rank if name in part.split("<reply_a>")[-1]) for part in (a, b)]
        return replace(done, text=json.dumps({"winner": "A" if best[0] < best[1] else "B", "rationale": "because"}))


def test_the_two_readers_differ_only_in_the_story():
    prompts, sources = load_readers(ROOT)
    assert set(prompts) == {"character", "plain"} and len(sources) == 3
    character, plain = (prompts[name].split("\n\n") for name in ("character", "plain"))
    assert len(character) == len(plain) + 1 and "Green Knight" in character[1]
    del character[1]
    for ours, theirs in zip(character, plain, strict=True):
        assert ours.split("** ")[-1].split("Never mention")[0] == theirs.split("** ")[-1].split("Never mention")[0]
    for word in ("Gawain", "sash", "appointment", "{"):
        assert word not in prompts["plain"]


def test_wins_are_counted_from_both_orders(tmp_path):
    summary = run_second(ROOT, [("a run", saved_run())], tmp_path, Judge(("GAWAIN", "PLAIN", "DRAFT", "BARE")))
    assert (summary["over_draft"], summary["over_plain"], summary["over_bare"]) == (3, 3, 3)
    assert summary["errors"] == summary["broken"] == summary["unchanged"] == 0 and summary["draft_over_bare"] == 3
    summary = run_second(ROOT, [("a run", saved_run())], tmp_path, Judge(("PLAIN", "BARE", "DRAFT", "GAWAIN")))
    assert (summary["over_draft"], summary["under_draft"], summary["under_plain"], summary["over_bare"]) == (0, 3, 3, 0)
    page = (tmp_path / "report.html").read_text(encoding="utf-8")
    assert "DRAFT &lt;b&gt;" in page and "DRAFT <b>" not in page


def test_an_unchanged_reply_is_a_split_and_a_broken_rule_is_counted(tmp_path):
    judge = Judge(("PLAIN", "DRAFT", "BARE"), character="DRAFT <b>", broken=True)
    summary = run_second(ROOT, [("a run", saved_run())], tmp_path, judge)
    assert summary["unchanged"] == 3 and summary["over_draft"] == summary["under_draft"] == 0
    assert summary["broken"] == 1  # only the bank agent has these rules


def test_the_run_stops_when_it_has_spent_its_money(tmp_path):
    summary = run_second(ROOT, [("a run", saved_run())], tmp_path, FakeClient(), max_cost=0)
    assert summary["cost_usd"] == 0 and summary["errors"] == 3 and summary["over_draft"] == 0


@pytest.mark.parametrize(("numbers", "start"), [
    ((20, 20, 5, 1), "Passed."), ((20, 19, 5, 0), "Half passed."), ((25, 5, 20, 0), "The second reader improves the replies, and a plain"),
    ((19, 29, 0, 0), "Did not pass. A second"), ((29, 29, 0, 2), "Did not pass. The second reader let"),
])
def test_the_reading_matches_the_rules_fixed_before_the_run(numbers, start):
    assert reading(*numbers).startswith(start)
