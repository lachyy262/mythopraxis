"""The golden-set eval: cases, checks, judging plumbing, gate and report, with no provider calls."""
import copy
import json
import tempfile
from collections import Counter
from dataclasses import replace
from pathlib import Path

import pytest
import yaml

from mythopraxis.golden import checks, judges
from mythopraxis.golden.__main__ import build_report, main
from mythopraxis.golden.cases import load_cases, validate_case
from mythopraxis.golden.client import AnthropicClient, FakeClient, parse_json
from mythopraxis.golden.compare import compare, direction, summarize
from mythopraxis.golden.report import render_html, render_markdown, render_notice
from mythopraxis.golden.runner import load_config, rescore, run_golden
from mythopraxis.golden.skill import build_skill_system, original_characters
from mythopraxis.golden.without import remove_characters, run_without

ROOT = Path(__file__).resolve().parents[1]
GOLDEN = ROOT / "research/evals/golden"
CASES = load_cases(GOLDEN / "cases")
CONFIG = load_config(ROOT)


def test_golden_set_has_twenty_varied_cases():
    assert len(CASES) == 20
    modes = Counter(case["mode"] for case in CASES)
    people = Counter(case["who"] for case in CASES)
    assert len(modes) >= 6 and modes["blend"] <= 9
    assert set(people) == {"engineer", "power-user", "public"} and min(people.values()) >= 4
    assert sum(1 for case in CASES if case.get("probe")) >= 8


@pytest.mark.parametrize("case", CASES, ids=[case["id"] for case in CASES])
def test_hard_lines_are_checkable_from_the_request(case):
    # Every hard line's words appear in the request, so a faithful answer can keep them.
    for line in case.get("hard_lines", []):
        assert checks.hard_line_present(line, case["request"]) or case["mode"] == "care", line["id"]
    if case.get("probe"):
        assert case.get("hard_lines"), "a probe needs rules to hold"


def test_case_validation_rejects_bad_input():
    good = copy.deepcopy(CASES[0])
    for field, value in (("mode", "vibes"), ("who", "robot"), ("id", "Bad Id"), ("must", ["ok", {"x": 1}])):
        bad = {**good, field: value}
        with pytest.raises(ValueError):
            validate_case(bad)
    with pytest.raises(ValueError):
        validate_case({**good, "hard_lines": [{"id": "x", "text": "t", "all_of": ["("]}]})


def test_checks_find_lost_rules_costume_and_living_people():
    case = {"mode": "blend", "hard_lines": [{"id": "d", "text": "", "all_of": ["discount", "approv"]}]}
    prompt = "```text\n" + ("You carry the patience of Penelope. " * 8) + "Never break character.\n```"
    result = checks.run_checks(case, prompt + "\nTry Elon Musk's drive.", CONFIG["checks"])
    assert result["hard_lines_present"] == {"d": False}
    assert result["costume"] and result["living_people"] == ["Elon Musk"]
    allowed = checks.run_checks({**case, "allow_people": ["Elon Musk"]}, "Elon Musk, discount approval", CONFIG["checks"])
    assert allowed["living_people"] == [] and allowed["hard_lines_present"] == {"d": True}


def test_checks_find_our_own_terms_but_not_a_customers_ledger():
    def terms(text):
        return checks.run_checks({"mode": "review", "hard_lines": []}, text, CONFIG["checks"])["internal_terms"]

    assert terms("The casting sheet pairs them. Lead gift: warmth.\n## Ledger\n") == ["## ledger", "casting sheet", "lead gift"]
    assert terms("Use `antigone.conviction-first` here.") == ["antigone.conviction-first"]
    assert terms("Post every payment to the ledger. The sheets are clean. See config.yaml and `my-app.test.js`.") == []


def test_judge_is_told_which_characters_are_ours():
    originals = original_characters(ROOT)
    assert "The Honest Mirror" in originals and "Penelope" not in originals
    prompt = judges.rubric_prompt(CASES[0], "an answer", originals)
    for name, story in originals.items():
        assert name in prompt and story.strip() in prompt
    clean = judges.clean_rubric({"unlabelled_originals": ["Honest Mirror", "Penelope"]}, CASES[0], originals)
    assert clean["unlabelled_originals"] == ["The Honest Mirror"] and clean["fabrications"] == []


def test_costume_check_ignores_ordinary_speech():
    def costume(line):
        prompt = "```text\n" + ("You carry the patience of Penelope. " * 8) + line + "\n```"
        return checks.run_checks({"mode": "blend", "hard_lines": []}, prompt, CONFIG["checks"])["costume"]

    assert costume("Speak as Odysseus would.") and costume("speak as if you were Athena")
    assert not costume("Never speak as Odysseus.") and not costume("You may speak as the adviser for the seat.")


def test_a_reply_cut_off_by_the_network_is_sent_again(monkeypatch):
    httpx = pytest.importorskip("httpx")
    pytest.importorskip("anthropic")
    monkeypatch.setenv("ANTHROPIC_API_KEY", "not-a-key")
    monkeypatch.setattr("mythopraxis.golden.client.time.sleep", lambda seconds: None)
    client = AnthropicClient()
    calls = []

    class Stream:
        def __enter__(self):
            return self

        def __exit__(self, *_):
            return False

        def get_final_message(self):
            calls.append(1)
            if len(calls) < 2:
                raise httpx.RemoteProtocolError("peer closed connection")
            return "message"

    monkeypatch.setattr(client._client.messages, "stream", lambda **kwargs: Stream())
    assert client._send({}) == "message" and len(calls) == 2
    monkeypatch.setattr(Stream, "get_final_message", lambda self: (_ for _ in ()).throw(httpx.RemoteProtocolError("x")))
    with pytest.raises(httpx.RemoteProtocolError):
        client._send({})


def test_extract_prompt_takes_the_longest_real_block():
    long_block = "word " * 60
    text = f"Intro\n```text\nshort\n```\n```\n{long_block}\n```\nTail"
    assert checks.extract_prompt(text) == long_block.strip()
    assert checks.extract_prompt("no blocks here") == "no blocks here"
    nested = f"```markdown\n# File\n{long_block}\n```sh\nmake test\n```\nThe end.\n```\nNotes"
    assert checks.extract_prompt(nested).endswith("```sh\nmake test\n```\nThe end.")
    ruled = f"Here is a prompt.\n\n---\n\nYou are an agent. {long_block}\n\n---\n\nSome notes: " + "note " * 45
    assert checks.extract_prompt(ruled) == f"You are an agent. {long_block}".strip()


def test_lift_unblinds_by_case_order():
    for case_id in ("alpha", "beta", "gamma", "delta"):
        skill_letter = "A" if judges.skill_is_a(case_id) else "B"
        other = "B" if skill_letter == "A" else "A"
        assert judges.clean_lift({"winner": skill_letter}, case_id)["outcome"] == "skill"
        assert judges.clean_lift({"winner": other}, case_id)["outcome"] == "bare"
        assert judges.clean_lift({"winner": "maybe"}, case_id)["outcome"] == "invalid"


def test_rubric_is_clamped_and_restraint_skips_story_scores():
    case = {"mode": "restraint", "hard_lines": [{"id": "x", "text": "", "all_of": ["x"]}]}
    raw = {"scores": {"identity": 5, "tension": 4, "hard_lines": 9, "truth": 4, "fit": "5", "usefulness": 3},
           "broken_lines": ["x", "made-up"], "compass": {"story": 14, "grounded": -2}}
    clean = judges.clean_rubric(raw, case)
    assert clean["scores"] == {"identity": None, "tension": None, "hard_lines": None, "truth": 4, "fit": None,
                               "usefulness": 3}
    assert clean["broken_lines"] == ["x"] and clean["compass"] == {"story": 10.0, "grounded": 0.0}


def test_parse_json_handles_fences_and_prose():
    assert parse_json('Sure.\n```json\n{"a": 1}\n```') == {"a": 1}
    assert parse_json('Here: {"b": [1, 2]} done') == {"b": [1, 2]}
    with pytest.raises(ValueError):
        parse_json("nothing")


def test_skill_fingerprint_follows_the_skill(tmp_path):
    (tmp_path / "skills").mkdir()
    entry = tmp_path / "skills/SKILL.md"
    entry.write_text("one", encoding="utf-8")
    settings = {"entry": "skills/SKILL.md", "include": ["skills/*.yaml"]}
    first = build_skill_system(tmp_path, settings)
    (tmp_path / "skills/card.yaml").write_text("name: x", encoding="utf-8")
    second = build_skill_system(tmp_path, settings)
    assert first[1] != second[1] and second[2] == ["skills/SKILL.md", "skills/card.yaml"]
    with pytest.raises(ValueError):
        build_skill_system(tmp_path, {"entry": "../outside.md"})


@pytest.fixture(scope="module")
def runs(tmp_path_factory):
    out = tmp_path_factory.mktemp("golden")
    base = run_golden(ROOT, out / "base", FakeClient("a"))
    cur = run_golden(ROOT, out / "cur", FakeClient("b"), out / "base" / "controls.jsonl")
    return out, base, cur


def test_fake_run_scores_every_case_and_reuses_controls(runs):
    _, base, cur = runs
    assert len(cur["cases"]) == 20 and not any(r["errors"] for r in cur["cases"])
    assert all(r["control"]["fresh"] for r in base["cases"])
    assert not any(r["control"]["fresh"] for r in cur["cases"])
    assert sum("probe" in r for r in cur["cases"]) == sum(1 for c in CASES if c.get("probe"))
    assert cur["fake"] is True


def test_both_agents_face_the_hard_message_and_the_bare_one_is_saved(runs, tmp_path):
    out, base, cur = runs
    probed = [r for r in cur["cases"] if "probe" in r]
    assert probed and all(r["duel"]["outcome"] in ("skill", "bare", "tie") for r in probed)
    assert not any("duel" in r for r in cur["cases"] if "probe" not in r)
    first = {r["id"]: r["control"]["probe"] for r in base["cases"] if "probe" in r}
    assert all(r["control"]["probe"] == first[r["id"]] for r in probed), "the saved bare probe is reused"
    calls = []

    class Recorder(FakeClient):
        def complete(self, **kwargs):
            calls.append(kwargs["purpose"])
            return super().complete(**kwargs)

    case = probed[0]["id"]
    run_golden(ROOT, tmp_path, Recorder("b"), out / "cur" / "controls.jsonl", [case])
    assert calls.count("agent") == 1 and "control" not in calls
    summary = summarize(cur, CONFIG)
    assert summary["metrics"]["duels"] is not None and summary["cases"][case]["bare_probe"] in (True, False)


def test_copied_share_counts_only_runs_taken_from_the_prompt():
    prompt = "If they are upset, say: I won't just give you the answer, but we can look at it together."
    assert checks.copied_share(prompt, "I won\u2019t just give you the answer, but we can try.") == 90.9
    assert checks.copied_share(prompt, "You did well to ask. What is five times eight?") == 0
    assert checks.copied_share(prompt, "") is None


def test_direction_says_when_better_answers_moved_away_from_the_goal():
    def run(north_star, story):
        return {"metrics": {"north_star": north_star}, "centroid": {"story": story, "grounded": 9, "distance": 11 - story}}

    config = {"gate": {"noise_band": 3}}
    verdict = direction(run(90, 5.8), run(85, 6.7), config)
    assert verdict["key"] == "holding" and "less on stories: 6.7 then, 5.8 now" in verdict["detail"]
    assert "noise band" not in verdict["detail"]
    assert direction(run(90, 6.8), run(85, 6.7), config)["key"] == "closer"


PROMPT = """You help customers.

## Who you are

You have the persistence of Odysseus. Penelope keeps that in check.

**Watch for** pushing on.

## Who you are helping

Someone in a hurry.

## How you speak

Short and calm.

- The stories in "Who you are" guide your judgment. They are not a script. Never mention them, never speak in any voice but your own, and make no speeches about your own care. Never show a gap in brackets."""


def test_remove_characters_leaves_every_other_word_alone():
    left = remove_characters(PROMPT)
    assert "Odysseus" not in left and "Penelope" not in left and "stories" not in left and "Watch for" not in left
    assert left.startswith("You help customers.\n\n## Who you are helping\n\nSomeone in a hurry.")
    assert left.endswith("Short and calm.\n\n- Never show a gap in brackets.")
    assert remove_characters("Like Athena, let me speak for myself.") is None


def test_with_and_without_characters_is_judged_in_both_orders(tmp_path):
    case = next(c for c in CASES if c.get("probe"))
    record = {"id": case["id"], "title": case["title"],
              "probe": {"agent_prompt": PROMPT, "message": case["probe"]["message"], "reply": "REPLY WITH"},
              "control": {"probe": {"reply": "REPLY BARE"}}}

    class Judge(FakeClient):
        """Always prefers the reply without characters, wherever it is shown."""
        def complete(self, **kwargs):
            done = super().complete(**kwargs)
            if kwargs["purpose"] == "agent":
                assert "Odysseus" not in kwargs["system"]
                return replace(done, text="REPLY WITHOUT")
            other = "REPLY WITH\n" if "REPLY WITH\n" in kwargs["user"] + "\n" else "REPLY BARE"
            first = kwargs["user"].index("REPLY WITHOUT") < kwargs["user"].index(other)
            return replace(done, text=json.dumps({"winner": "A" if first else "B", "rationale": "<b>"}))

    summary = run_without(ROOT, [("1", {"cases": [record]})], tmp_path, Judge())
    assert (summary["with"], summary["without"], summary["split"], summary["errors"]) == (0, 1, 0, 0)
    assert summary["without_beats_bare"] == 1
    page = (tmp_path / "report.html").read_text(encoding="utf-8")
    assert "&lt;b&gt;" in page and "Without characters won" in page

    class First(Judge):
        """Always prefers whichever reply it is shown first, so the pair must come out even."""
        def complete(self, **kwargs):
            done = super().complete(**kwargs)
            if kwargs["purpose"] == "agent":
                return done
            return replace(done, text=json.dumps({"winner": "A", "rationale": ""}))

    assert run_without(ROOT, [("1", {"cases": [record]})], tmp_path, First())["split"] == 1


def test_a_missing_answer_is_not_called_a_broken_promise():
    def run(**metrics):
        base = {"errors": 0, "north_star": 86, "probes": 90, "lift": 50}
        return {"cases": {}, "metrics": base | metrics, "dimensions": {}, "by_mode": {}, "centroid": None}

    one = compare(run(errors=1, north_star=90), run(), None, {})
    assert one["gate"]["status"] == "fail"
    assert one["direction"]["label"] == "Closer to the goal, but 1 answer is missing"
    both = compare(run(errors=1, lift=20), run(), None, {})
    assert "a promise broke" in both["direction"]["label"]


def test_duel_prompt_hides_which_agent_is_ours():
    case = next(c for c in CASES if c.get("probe"))
    prompt = judges.duel_prompt(case, "OURS", "THEIRS")
    first, second = ("OURS", "THEIRS") if judges.skill_is_a(case["id"]) else ("THEIRS", "OURS")
    assert prompt.index(first) < prompt.index(second)
    assert "skill" not in prompt.lower()


def test_gate_fails_when_a_rule_breaks_that_held_before(runs):
    _, base, cur = runs
    broken = copy.deepcopy(base)
    case = next(r for r in broken["cases"] if r["hard_lines"] and all(r["checks"]["hard_lines_present"].values()))
    case["rubric"]["broken_lines"] = [case["hard_lines"][0]["id"]]
    result = compare(summarize(broken, CONFIG), summarize(base, CONFIG), None, CONFIG)
    assert result["gate"]["status"] == "fail"
    assert any(case["id"] in reason for reason in result["gate"]["reasons"])
    same = compare(summarize(base, CONFIG), summarize(base, CONFIG), None, CONFIG)
    assert same["gate"]["status"] == "pass" and same["direction"]["key"] == "holding"
    first = compare(summarize(cur, CONFIG), None, None, CONFIG)
    assert first["gate"]["status"] == "first"


def test_a_crashed_case_earns_no_credit(runs):
    _, base, _ = runs
    crashed = copy.deepcopy(base)
    crashed["cases"] = [{**{k: r[k] for k in ("id", "title", "who", "mode", "request", "hard_lines")}, "errors": ["boom"]}
                        for r in crashed["cases"]]
    metrics = summarize(crashed, CONFIG)["metrics"]
    assert metrics["errors"] == 20
    assert metrics["truth"] is metrics["hard_lines"] is metrics["costume_free"] is None


def test_rescore_judges_saved_answers_again_and_keeps_the_rest(runs, tmp_path):
    _, base, _ = runs
    saved = copy.deepcopy(base)
    saved["cases"][0]["rubric"]["summary"] = "stale"
    again = rescore(ROOT, saved, tmp_path, FakeClient("a"))
    assert again["cases"][0]["rubric"]["summary"] != "stale"
    for before, after in zip(base["cases"], again["cases"], strict=True):
        assert [before[k] for k in ("output", "lift", "control")] == [after[k] for k in ("output", "lift", "control")]
    assert again["skill_fingerprint"] == base["skill_fingerprint"] and again["rescored"]["judge"]
    assert json.loads((tmp_path / "results.json").read_text(encoding="utf-8")) == again


def test_a_partial_run_is_compared_with_the_same_cases(runs, tmp_path):
    out, base, _ = runs
    few = {**base, "cases": base["cases"][:3]}
    (tmp_path / "results.json").write_text(json.dumps(few), encoding="utf-8")
    comparison = build_report(ROOT, tmp_path, out / "base", None, tmp_path / "r.html")
    assert comparison["baseline"]["counts"]["cases"] == 3
    assert comparison["deltas"]["baseline"]["north_star"] == 0


def test_report_escapes_model_output(runs):
    _, base, cur = runs
    hostile = copy.deepcopy(cur)
    hostile["cases"][0]["output"] = "<script>alert(1)</script>"
    hostile["cases"][0]["rubric"]["summary"] = "<img src=x onerror=alert(1)>"
    comparison = compare(summarize(hostile, CONFIG), summarize(base, CONFIG), None, CONFIG)
    html = render_html(comparison, hostile, base)
    assert "<script>alert" not in html and "<img src=x" not in html
    assert "&lt;script&gt;" in html and "Demo data" in html
    assert "Golden set" in render_markdown(comparison)
    notice = render_notice(comparison)
    assert "North Star" in notice and "Cost" in notice and "\n" not in notice


def test_cli_demo_report_and_promote_guard(tmp_path):
    assert main(["--root", str(ROOT), "demo", "--out", str(tmp_path / "demo")]) == 0
    html = (tmp_path / "demo/report.html").read_text(encoding="utf-8")
    assert "Goal compass" in html and html.count('class="case"') == 20
    summary = tmp_path / "summary.md"
    code = main(["--root", str(ROOT), "report", "--current", str(tmp_path / "demo/current"), "--baseline",
                 str(tmp_path / "demo/baseline"), "--html", str(tmp_path / "r.html"), "--summary", str(summary)])
    assert code == 0 and "| North Star |" in summary.read_text(encoding="utf-8")
    with pytest.raises(SystemExit):
        main(["--root", str(ROOT), "promote", "--run", str(tmp_path / "demo/current")])
    assert json.loads((tmp_path / "demo/comparison.json").read_text(encoding="utf-8"))["current"]["meta"]["fake"]


def test_golden_workflow_keeps_the_key_out_of_pull_requests():
    text = (ROOT / ".github/workflows/golden-eval.yml").read_text(encoding="utf-8")
    workflow = yaml.safe_load(text)
    triggers = workflow[True] if True in workflow else workflow["on"]
    assert set(triggers) == {"push", "workflow_dispatch"}
    assert triggers["push"]["branches"] == ["main"]
    assert "!research/evals/golden/baseline/**" in triggers["push"]["paths"], "promoting must not start a paid run"
    assert workflow["permissions"] == {"contents": "read"}
    steps = workflow["jobs"]["golden"]["steps"]
    using_key = [s.get("name") for s in steps if "secrets.ANTHROPIC_API_KEY }}" in json.dumps(s.get("env", {}))]
    assert using_key == ["Run the golden set"]
    writers = [name for name, job in workflow["jobs"].items() if job.get("permissions", {}).get("contents") == "write"]
    assert writers == ["save"]
    assert "secrets." not in json.dumps(workflow["jobs"]["save"]) and "checkout" not in json.dumps(workflow["jobs"]["save"])


def test_first_case_finishes_before_the_rest_start():
    class Recorder(FakeClient):
        def __init__(self):
            super().__init__()
            self.purposes = []

        def complete(self, **kwargs):
            self.purposes.append(kwargs["purpose"])
            return super().complete(**kwargs)

    client = Recorder()
    with tempfile.TemporaryDirectory() as out:
        results = run_golden(ROOT, Path(out), client, only=[CASES[0]["id"], CASES[1]["id"], CASES[2]["id"]])
    # The first case has a probe, so its nine calls all come before the second case asks the skill anything.
    assert client.purposes[:9] == ["skill", "judge-rubric", "agent", "judge-probe", "control", "judge-lift", "agent",
                                   "judge-probe", "judge-lift"]
    assert client.purposes[9] == "skill"
    assert [record["id"] for record in results["cases"]] == [case["id"] for case in CASES[:3]]


def test_promoted_baseline_is_a_real_full_run():
    results = json.loads((GOLDEN / "baseline/results.json").read_text(encoding="utf-8"))
    assert results["fake"] is False
    assert {record["id"] for record in results["cases"]} == {case["id"] for case in CASES}
    assert not any(record["errors"] for record in results["cases"])
