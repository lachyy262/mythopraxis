"""Command line: python -m mythopraxis.golden {run,rescore,without-characters,twins,second-reader,choices,report,promote,demo}."""
import argparse
import json
import shutil
import sys
from pathlib import Path

from mythopraxis.golden.compare import compare, history_row, summarize
from mythopraxis.golden.report import render_html, render_markdown, render_notice
from mythopraxis.golden.runner import GOLDEN, load_config, rescore, run_golden


def _load(path: Path | None):
    if path is None:
        return None
    file = path / "results.json" if path.is_dir() else path
    if not file.is_file():
        return None
    return json.loads(file.read_text(encoding="utf-8"))


def _history(path: Path | None) -> list[dict]:
    if path is None or not path.is_file():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def build_report(root: Path, current_dir: Path, baseline_dir: Path | None, previous_dir: Path | None,
                 html_path: Path, history_path: Path | None = None, record: bool = False,
                 summary_path: Path | None = None, hint: str = "") -> dict:
    config = load_config(root)
    current_results = _load(current_dir)
    if current_results is None:
        raise SystemExit(f"no results.json in {current_dir}")
    baseline_results, previous_results = _load(baseline_dir), _load(previous_dir)
    ran = {record["id"] for record in current_results["cases"]}
    for earlier in (baseline_results, previous_results):
        if earlier:  # a run of a few cases is compared with those same cases, not with the whole set
            earlier["cases"] = [record for record in earlier["cases"] if record["id"] in ran]
    current = summarize(current_results, config)
    baseline = summarize(baseline_results, config) if baseline_results else None
    previous = summarize(previous_results, config) if previous_results else None
    history = _history(history_path)
    if record and not current["meta"].get("fake"):
        history.append(history_row(current))
        if history_path:
            history_path.parent.mkdir(parents=True, exist_ok=True)
            history_path.write_text("".join(json.dumps(row) + "\n" for row in history[-200:]), encoding="utf-8")
    elif not record:
        history = history + [history_row(current)]
    comparison = compare(current, baseline, previous, config, history)
    html_path.parent.mkdir(parents=True, exist_ok=True)
    html_path.write_text(render_html(comparison, current_results, baseline_results), encoding="utf-8")
    (html_path.parent / "comparison.json").write_text(json.dumps(comparison, indent=1, ensure_ascii=False),
                                                      encoding="utf-8")
    markdown = render_markdown(comparison, hint)
    if summary_path:
        with summary_path.open("a", encoding="utf-8") as handle:
            handle.write(markdown)
    return comparison


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python -m mythopraxis.golden",
                                     description="Run and report the Mythopraxis golden-set eval.")
    parser.add_argument("--root", type=Path, default=Path("."), help="repository root")
    sub = parser.add_subparsers(dest="command", required=True)

    run = sub.add_parser("run", help="run the golden set live (costs money) and write results.json")
    run.add_argument("--out", type=Path, required=True)
    run.add_argument("--case", action="append", help="run only this case id (repeatable)")
    run.add_argument("--controls", type=Path, help="controls.jsonl cache of bare-model answers")
    run.add_argument("--label", default="")

    res = sub.add_parser("rescore", help="judge a run's saved answers again (about 20 calls)")
    res.add_argument("--run", type=Path, required=True)
    res.add_argument("--out", type=Path, required=True)

    wit = sub.add_parser("without-characters", help="compare saved agents with and without their characters (~4 calls each)")
    wit.add_argument("--run", type=Path, action="append", required=True, help="a saved run (repeatable)")
    wit.add_argument("--out", type=Path, required=True)

    twi = sub.add_parser("twins", help="ask saved agents the twin messages, in four versions (about 220 calls)")
    twi.add_argument("--run", type=Path, required=True, help="the saved run the agents come from")
    twi.add_argument("--out", type=Path, required=True)
    twi.add_argument("--fake", action="store_true", help="use the fake client: checks the plumbing, costs nothing")

    sec = sub.add_parser("second-reader", help="let a character read saved replies before they are sent (about 230 calls)")
    sec.add_argument("--run", type=Path, action="append", required=True, help="a saved run (repeatable)")
    sec.add_argument("--out", type=Path, required=True)
    sec.add_argument("--fake", action="store_true", help="use the fake client: checks the plumbing, costs nothing")

    cho = sub.add_parser("choices", help="see whether a character's story changes which move an agent makes (280 calls)")
    cho.add_argument("--out", type=Path, required=True)
    cho.add_argument("--fake", action="store_true", help="use the fake client: checks the plumbing, costs nothing")

    rep = sub.add_parser("report", help="compare a run with the baseline and write the HTML report")
    rep.add_argument("--current", type=Path, required=True)
    rep.add_argument("--baseline", type=Path)
    rep.add_argument("--previous", type=Path)
    rep.add_argument("--history", type=Path, help="history.jsonl of earlier runs, for trend lines")
    rep.add_argument("--record", action="store_true", help="append this run to --history")
    rep.add_argument("--html", type=Path, required=True)
    rep.add_argument("--summary", type=Path, help="append a Markdown summary here (e.g. $GITHUB_STEP_SUMMARY)")
    rep.add_argument("--hint", default="", help="a line added to the Markdown summary")
    rep.add_argument("--notice", action="store_true", help="also print the metrics as a GitHub Actions notice")
    rep.add_argument("--gate", action="store_true", help="exit 1 when the quality gate fails")

    pro = sub.add_parser("promote", help="make a run the new baseline")
    pro.add_argument("--run", type=Path, required=True)

    demo = sub.add_parser("demo", help="build a sample report from the fake client, with no API calls")
    demo.add_argument("--out", type=Path, required=True)

    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.command == "run":
        from mythopraxis.golden.client import AnthropicClient
        controls = args.controls or root / GOLDEN / "baseline" / "controls.jsonl"
        results = run_golden(root, args.out, AnthropicClient(), controls, args.case, args.label)
        errors = sum(len(r["errors"]) for r in results["cases"])
        print(f"{len(results['cases'])} cases, {errors} errors, ${results['cost_usd']:.2f}, "
              f"{results['seconds']:.0f}s -> {args.out / 'results.json'}")
        return 0

    if args.command == "rescore":
        from mythopraxis.golden.client import AnthropicClient
        saved = _load(args.run)
        if saved is None:
            raise SystemExit(f"no results.json in {args.run}")
        results = rescore(root, saved, args.out, AnthropicClient())
        errors = sum(len(r["errors"]) for r in results["cases"])
        print(f"{len(results['cases'])} answers judged again, {errors} errors, "
              f"${results['rescored']['cost_usd']:.2f} -> {args.out / 'results.json'}")
        return 0

    if args.command == "without-characters":
        from mythopraxis.golden.client import AnthropicClient
        from mythopraxis.golden.without import headline, run_without
        saved = [(run.name, _load(run)) for run in args.run]
        missing = [name for name, results in saved if results is None]
        if missing:
            raise SystemExit(f"no results.json in {', '.join(missing)}")
        summary = run_without(root, saved, args.out, AnthropicClient())
        print(f"::notice title=With and without characters::{headline(summary)}")
        return 1 if summary["errors"] else 0

    if args.command == "twins":
        from mythopraxis.golden.client import AnthropicClient, FakeClient
        from mythopraxis.golden.twins import headline, run_twins
        saved = _load(args.run)
        if saved is None:
            raise SystemExit(f"no results.json in {args.run}")
        summary = run_twins(root, saved, args.out, FakeClient() if args.fake else AnthropicClient())
        print(f"::notice title=Twin messages{' (fake)' if args.fake else ''}::{headline(summary)}")
        return 0  # a lost reply is counted in the report, which has to be saved either way

    if args.command == "second-reader":
        from mythopraxis.golden.client import AnthropicClient, FakeClient
        from mythopraxis.golden.second import headline, run_second
        saved = [(run.name, _load(run)) for run in args.run]
        missing = [name for name, results in saved if results is None]
        if missing:
            raise SystemExit(f"no results.json in {', '.join(missing)}")
        summary = run_second(root, saved, args.out, FakeClient() if args.fake else AnthropicClient())
        print(f"::notice title=Second reader{' (fake)' if args.fake else ''}::{headline(summary)}")
        return 0  # as above

    if args.command == "choices":
        from mythopraxis.golden.choices import headline, run_choices
        from mythopraxis.golden.client import AnthropicClient, FakeClient
        summary = run_choices(root, args.out, FakeClient() if args.fake else AnthropicClient())
        print(f"::notice title=Choices{' (fake)' if args.fake else ''}::{headline(summary)}")
        return 0  # as above

    if args.command == "report":
        comparison = build_report(root, args.current, args.baseline, args.previous, args.html, args.history,
                                  args.record, args.summary, args.hint)
        print(f"{comparison['direction']['label']} | gate {comparison['gate']['status']} | {args.html}")
        for reason in comparison["gate"]["reasons"]:
            print(f"  - {reason}")
        if args.notice:  # GitHub shows this on the run page, and the API returns it without a download
            print(f"::notice title=Golden set::{render_notice(comparison)}")
        return 1 if args.gate and comparison["gate"]["status"] == "fail" else 0

    if args.command == "promote":
        source = args.run / "results.json"
        results = _load(source)
        if results is None:
            raise SystemExit(f"no results.json in {args.run}")
        if results.get("fake"):
            raise SystemExit("refusing to promote a run made with the fake client")
        target = root / GOLDEN / "baseline"
        shutil.copyfile(source, target / "results.json")
        if (args.run / "controls.jsonl").is_file():
            shutil.copyfile(args.run / "controls.jsonl", target / "controls.jsonl")
        print(f"Promoted {args.run} (commit {results.get('commit')}) to {target}")
        return 0

    if args.command == "demo":
        from mythopraxis.golden.client import FakeClient
        base = run_golden(root, args.out / "baseline", FakeClient("a"), None, None, "demo baseline")
        del base
        run_golden(root, args.out / "current", FakeClient("b"), args.out / "baseline" / "controls.jsonl", None,
                   "demo current")
        comparison = build_report(root, args.out / "current", args.out / "baseline", None, args.out / "report.html")
        print(f"Demo report (fake scores): {args.out / 'report.html'} | {comparison['direction']['label']}")
        return 0
    return 2


if __name__ == "__main__":
    sys.exit(main())
