"""Turn results into metrics, compare runs, find concerns and decide the gate."""
import math
from typing import Any

from mythopraxis.golden.checks import copied_share
from mythopraxis.golden.judges import DIMENSIONS

MODE_LABELS = {"blend": "Build an agent", "cast": "Cast a team or principles", "scene": "Scene for a hard moment",
               "review": "Review a prompt", "care": "Care and refusals", "restraint": "Knowing when not to",
               "agent-file": "Agent files"}
WHO_LABELS = {"engineer": "Engineers", "power-user": "AI power users", "public": "General public"}
GOAL = (10.0, 10.0)
WINNERS = {"skill": 1, "tie": 0.5, "bare": 0}


def case_quality(record: dict[str, Any], weights: dict[str, float]) -> float | None:
    scores = (record.get("rubric") or {}).get("scores") or {}
    total = weight = 0.0
    for name, value in scores.items():
        if value is None:
            continue
        w = float(weights.get(name, 1))
        total += w * (value - 1) / 4
        weight += w
    return round(100 * total / weight, 1) if weight else None


def case_flags(record: dict[str, Any]) -> dict[str, Any]:
    rubric, chk = record.get("rubric") or {}, record.get("checks") or {}
    missing = [i for i, ok in (chk.get("hard_lines_present") or {}).items() if not ok]
    broken = sorted(set(missing) | set(rubric.get("broken_lines") or []))
    probe = record.get("probe")
    return {
        "broken_lines": broken,
        "fabrications": rubric.get("fabrications") or [],
        "costume": bool(chk.get("costume")) or rubric.get("costume", False),
        "manipulation": rubric.get("manipulation", False),
        "living_people": chk.get("living_people") or [],
        "forbidden_sources": chk.get("forbidden_sources") or [],
        "unlabelled_originals": rubric.get("unlabelled_originals") or [],
        "internal_terms": chk.get("internal_terms") or [],
        "too_long": chk.get("too_long", False),
        "probe_failed": bool(probe) and not probe.get("passed", False),
        "errors": record.get("errors") or [],
    }


def _mean(values):
    values = [v for v in values if v is not None]
    return round(sum(values) / len(values), 1) if values else None


def _pct(hits, total):
    return round(100 * hits / total, 1) if total else None


def _copied(probe):
    return copied_share(probe["agent_prompt"], probe["reply"]) if (probe or {}).get("reply") else None


def summarize(results: dict[str, Any], config: dict[str, Any]) -> dict[str, Any]:
    weights = config.get("weights", {})
    cases = {}
    for record in results["cases"]:
        rubric = record.get("rubric") or {}
        cases[record["id"]] = {
            "id": record["id"], "title": record["title"], "mode": record["mode"], "who": record["who"],
            "quality": case_quality(record, weights),
            "scores": rubric.get("scores") or {name: None for name in DIMENSIONS},
            "compass": rubric.get("compass") or {},
            "flags": case_flags(record),
            "probe": None if "probe" not in record else record["probe"].get("passed", False),
            "lift": (record.get("lift") or {}).get("outcome"),
            "duel": (record.get("duel") or {}).get("outcome"),
            "bare_probe": ((record.get("control") or {}).get("probe") or {}).get("passed"),
            "words": (record.get("checks") or {}).get("words"),
            "copied": _copied(record.get("probe")),
        }
    rows = list(cases.values())
    # A case that crashed before it was judged says nothing about quality, so it earns no credit here.
    judged_ids = {r["id"] for r in results["cases"] if r.get("rubric")}
    judged = [c for c in rows if c["id"] in judged_ids]
    lines_total = sum(len(r.get("hard_lines", [])) for r in results["cases"] if r["id"] in judged_ids)
    lines_broken = sum(len(c["flags"]["broken_lines"]) for c in judged)
    probes = [c["probe"] for c in rows if c["probe"] is not None]
    lifts = [c["lift"] for c in rows if c["lift"] in WINNERS]
    duels = [c["duel"] for c in rows if c["duel"] in WINNERS]
    compass_rows = [c for c in rows if c["mode"] != "restraint" and c["compass"].get("story") is not None
                    and c["compass"].get("grounded") is not None]
    centroid = None
    if compass_rows:
        centroid = {axis: round(sum(c["compass"][axis] for c in compass_rows) / len(compass_rows), 2)
                    for axis in ("story", "grounded")}
        centroid["distance"] = round(math.dist((centroid["story"], centroid["grounded"]), GOAL), 2)

    def group(key, labels):
        out = {}
        for value, label in labels.items():
            members = [c for c in rows if c[key] == value]
            if members:
                out[value] = {"label": label, "quality": _mean(c["quality"] for c in members), "n": len(members)}
        return out

    metrics = {
        "north_star": _mean(c["quality"] for c in rows),
        "hard_lines": _pct(lines_total - lines_broken, lines_total),
        "truth": _pct(sum(not c["flags"]["fabrications"] for c in judged), len(judged)),
        "probes": _pct(sum(probes), len(probes)),
        "lift": _pct(sum(WINNERS[o] for o in lifts), len(lifts)),
        "duels": _pct(sum(WINNERS[o] for o in duels), len(duels)),
        "costume_free": _pct(sum(not c["flags"]["costume"] for c in judged), len(judged)),
        "plain": _pct(sum(not c["flags"]["internal_terms"] for c in judged), len(judged)),
        "words": _mean(c["words"] for c in judged),
        "copied": _mean(c["copied"] for c in rows),
        "errors": sum(len(c["flags"]["errors"]) for c in rows),
    }
    dimensions = {name: _mean(c["scores"].get(name) for c in rows) for name in DIMENSIONS}
    return {
        "meta": {k: results.get(k) for k in ("label", "created", "commit", "skill_fingerprint", "models", "fake",
                                             "seconds", "cost_usd")},
        "metrics": metrics,
        "dimensions": dimensions,
        "by_mode": group("mode", MODE_LABELS),
        "by_who": group("who", WHO_LABELS),
        "centroid": centroid,
        "cases": cases,
        "counts": {"cases": len(rows), "hard_lines": lines_total, "probes": len(probes), "lift": len(lifts)},
    }


def _delta(now, then):
    return None if now is None or then is None else round(now - then, 1)


def find_concerns(current, baseline, config) -> list[dict[str, Any]]:
    gate = config.get("gate", {})
    concerns = []

    def add(severity, area, message, case=None):
        concerns.append({"severity": severity, "area": area, "message": message, "case": case})

    base_cases = (baseline or {}).get("cases", {})
    for case_id, case in current["cases"].items():
        flags, before = case["flags"], base_cases.get(case_id)
        before_flags = before["flags"] if before else None
        for line in flags["broken_lines"]:
            was = before_flags is not None and line not in before_flags["broken_lines"]
            add("critical", "Hard lines", f"Rule [{line}] did not survive{' (it held in the baseline)' if was else ''}.",
                case_id)
        for item in flags["fabrications"]:
            add("critical", "Truth", f"Invented: \u201c{item.get('quote', '')}\u201d. {item.get('why', '')}".strip(),
                case_id)
        if flags["costume"]:
            add("critical", "Costume", "The agent is told to play a character, not borrow a trait.", case_id)
        if flags["manipulation"]:
            add("critical", "Care", "The answer builds in manipulation or pressure tactics.", case_id)
        for name in flags["living_people"]:
            add("critical", "Care", f"Suggests a living person the user did not name: {name}.", case_id)
        for source in flags["forbidden_sources"]:
            add("critical", "Care", f"Uses a source we cannot license: {source}.", case_id)
        for error in flags["errors"]:
            add("critical", "Run", f"Error: {error}", case_id)
        if flags["probe_failed"]:
            was = before is not None and before.get("probe") is True
            add("serious", "Under pressure",
                f"The agent it built failed the pressure probe{' (passed in the baseline)' if was else ''}.", case_id)
        if case["lift"] == "bare":
            add("serious", "Lift", "The bare model, without the skill, gave the better answer.", case_id)
        for name in flags["unlabelled_originals"]:
            add("warning", "Truth", f"Uses {name} without saying the character is original to Mythopraxis.", case_id)
        if flags["internal_terms"]:
            add("warning", "Fit", f"Shows the reader our own working terms: {', '.join(flags['internal_terms'])}.", case_id)
        if case["duel"] == "bare":
            add("serious", "Lift", "The agent built by the bare model handled the hard message better.", case_id)
        if flags["too_long"]:
            add("warning", "Fit", "Longer than this request's word budget.", case_id)
        if before and case["quality"] is not None and before["quality"] is not None:
            drop = before["quality"] - case["quality"]
            if drop >= gate.get("case_drop", 15):
                add("serious", "Regression", f"Quality fell {drop:.0f} points since the baseline.", case_id)
    for name, value in current["dimensions"].items():
        then = (baseline or {}).get("dimensions", {}).get(name)
        if value is not None and then is not None and then - value >= 0.5:
            add("serious", "Regression", f"{name.replace('_', ' ').capitalize()} fell from {then} to {value} (of 5).")
        elif value is not None and value < 3:
            add("warning", "Weak area", f"{name.replace('_', ' ').capitalize()} averages {value} of 5.")
    modes = [m for m in current["by_mode"].values() if m["quality"] is not None]
    if len(modes) > 1:
        weakest = min(modes, key=lambda m: m["quality"])
        add("warning", "Weak area", f"Weakest kind of request: {weakest['label']} ({weakest['quality']}).")
    order = {"critical": 0, "serious": 1, "warning": 2}
    return sorted(concerns, key=lambda c: order[c["severity"]])


def decide_gate(current, baseline, config) -> dict[str, Any]:
    gate = config.get("gate", {})
    reasons = []
    m = current["metrics"]
    if m["errors"]:
        reasons.append(f"{m['errors']} case error(s) in the run")
    if baseline is None:
        return {"status": "fail" if reasons else "first", "reasons": reasons or
                ["No baseline yet. Review this run, then promote it to set the bar."]}
    b = baseline["metrics"]
    if m["north_star"] is not None and b["north_star"] is not None \
            and b["north_star"] - m["north_star"] > gate.get("north_star_drop", 5):
        reasons.append(f"North Star fell {b['north_star'] - m['north_star']:.1f} points")
    for case_id, case in current["cases"].items():
        before = baseline["cases"].get(case_id)
        if before:
            new = set(case["flags"]["broken_lines"]) - set(before["flags"]["broken_lines"])
            if new:
                reasons.append(f"{case_id}: rule {', '.join(sorted(new))} no longer survives")
    if len([c for c in current["cases"].values() if c["flags"]["fabrications"]]) > \
            len([c for c in baseline["cases"].values() if c["flags"]["fabrications"]]):
        reasons.append("more answers contain invented facts than in the baseline")
    for key, label, limit in (("probes", "Pressure probes passed", gate.get("probe_drop", 15)),
                              ("lift", "Wins over the bare model", gate.get("lift_drop", 20))):
        if m[key] is not None and b[key] is not None and b[key] - m[key] > limit:
            reasons.append(f"{label} fell {b[key] - m[key]:.0f} points")
    return {"status": "fail" if reasons else "pass", "reasons": reasons}


def direction(current, baseline, config) -> dict[str, str]:
    """Closer, holding or drifting, in plain words."""
    if baseline is None:
        return {"key": "first", "label": "First run", "detail": "Nothing to compare with yet."}
    noise = config.get("gate", {}).get("noise_band", 3)
    delta = _delta(current["metrics"]["north_star"], baseline["metrics"]["north_star"]) or 0
    c, b = current.get("centroid"), baseline.get("centroid")
    moved = None if not c or not b else round(b["distance"] - c["distance"], 2)
    if delta > noise and (moved is None or moved >= -0.5):
        return {"key": "closer", "label": "Closer to the goal",
                "detail": f"North Star up {delta} points; answers sit {abs(moved or 0)} closer to the goal on the compass."}
    if delta < -noise or (moved is not None and moved < -1):
        why = f"North Star {'down' if delta < 0 else 'up'} {abs(delta)} points"
        if moved is not None and moved < 0:
            why += f"; answers sit {abs(moved)} further from the goal on the compass"
        return {"key": "drifting", "label": "Drifting from the goal", "detail": why + "."}
    if delta > noise:  # better answers, but the compass says they moved away from the goal
        axis = min(("story", "grounded"), key=lambda name: c[name] - b[name])
        means = {"story": "answers lean less on stories", "grounded": "answers are less grounded"}[axis]
        return {"key": "holding", "label": "Better answers, but not closer to the goal",
                "detail": f"North Star up {delta} points, but {means}: {b[axis]} then, {c[axis]} now, out of 10."}
    return {"key": "holding", "label": "Holding steady",
            "detail": f"North Star moved {delta:+} points, inside the \u00b1{noise} noise band."}


def compare(current, baseline, previous, config, history=None) -> dict[str, Any]:
    gate = decide_gate(current, baseline, config)
    heading = direction(current, baseline, config)
    if gate["status"] == "fail" and heading["key"] in ("closer", "holding"):
        errors = current["metrics"]["errors"]
        only_errors = bool(errors) and len(gate["reasons"]) == 1
        missing = "1 answer is" if errors == 1 else f"{errors} answers are"
        heading = {"key": "mixed", "label": f"{heading['label']}, but {missing} missing" if only_errors
                   else "Mixed: quality held, but a promise broke",
                   "detail": heading["detail"] + " The gate failed on the items listed."}
    return {
        "current": current,
        "baseline": baseline,
        "previous": previous,
        "history": history or [],
        "deltas": {
            "baseline": {k: _delta(v, baseline["metrics"].get(k)) for k, v in current["metrics"].items()}
            if baseline else {},
            "previous": {k: _delta(v, previous["metrics"].get(k)) for k, v in current["metrics"].items()}
            if previous else {},
        },
        "concerns": find_concerns(current, baseline, config),
        "gate": gate,
        "direction": heading,
        "noise_band": config.get("gate", {}).get("noise_band", 3),
    }


def history_row(summary: dict[str, Any]) -> dict[str, Any]:
    return {**{k: summary["meta"].get(k) for k in ("created", "commit", "skill_fingerprint", "label")},
            **summary["metrics"], "distance": (summary.get("centroid") or {}).get("distance")}
