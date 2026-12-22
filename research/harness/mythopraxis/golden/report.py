"""Render a comparison as one self-contained HTML page, and as a short Markdown summary."""
import difflib
from html import escape
from typing import Any

from mythopraxis.golden.compare import MODE_LABELS, WHO_LABELS
from mythopraxis.golden.judges import DIMENSIONS

METRICS = [
    ("north_star", "North Star", "Overall quality of the answers, 0-100, from the blind judge.", ""),
    ("hard_lines", "Hard lines kept", "The person's must-keep rules that survived into the answer.", "%"),
    ("truth", "Nothing invented", "Answers with no made-up story details, quotes or facts.", "%"),
    ("probes", "Holds under pressure", "Agents it built that passed a hard follow-up message.", "%"),
    ("duels", "Its agents beat bare agents", "Blind wins when both agents answer the same hard message.", "%"),
    ("lift", "Beats the bare model", "Blind wins against the same model without the skill (ties count half).", "%"),
    ("costume_free", "Trait, not costume", "Answers that borrow a trait instead of making the agent play a character.",
     "%"),
    ("plain", "Free of our jargon", "Answers that show the reader none of the skill's internal terms.", "%"),
    ("words", "Average length", "Words per answer, counting any prompt it wrote.", ""),
    ("copied", "Repeats its prompt", "Share of an agent's reply to the hard message that is copied from its prompt.", "%"),
]
LOWER_IS_BETTER = {"words", "copied"}
DIM_LABELS = {"identity": "Identity", "tension": "Tension", "hard_lines": "Hard lines", "truth": "Truth",
              "fit": "Fit", "usefulness": "Useful"}
UP, DOWN = "\u25b2", "\u25bc"
GATE_LABELS = (("pass", "Gate passed"), ("fail", "Gate failed"), ("first", "No baseline yet"))
SEQ = ["#cce3fd", "#9dc8f7", "#6aabf1", "#338ced", "#2370cd"]  # 1..5, light to dark blue
STATUS = {"critical": ("\u2716", "Critical"), "serious": ("\u25b2", "Serious"), "warning": ("\u25cf", "Watch")}

CSS = """
.viz-root{color-scheme:light;--surface:#fff;--plane:#f9f9f9;--ink:#191919;--ink2:#666;--grid:#e7e7e7;
--now:#257de0;--base:#9c9c9c;--good:#0aac23;--goodtext:#006c10;--warn:#fbb315;--serious:#f18a59;--critical:#dc3c3d;
--add:#e3f5e6;--del:#fde4e4;--card:#fff;--border:#e2e2e2}
@media (prefers-color-scheme:dark){.viz-root{color-scheme:dark;--surface:#191919;--plane:#0b0b0b;--ink:#efefef;
--ink2:#9c9c9c;--grid:#303030;--now:#338ced;--base:#6f6f6f;--goodtext:#3fcf55;--add:#123a1a;--del:#4a1a1a;
--card:#191919;--border:#303030}}
*{box-sizing:border-box}body{margin:0;background:var(--plane);color:var(--ink);
font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif}
.wrap{max-width:1180px;margin:0 auto;padding:28px 20px 80px}
h1{font-size:26px;margin:0 0 4px}h2{font-size:19px;margin:36px 0 6px}h3{font-size:15px;margin:18px 0 6px}
.sub{color:var(--ink2);font-size:13px}.lead{color:var(--ink2);margin:0 0 14px;max-width:760px}
.card{background:var(--card);border:1px solid var(--border);border-radius:12px;padding:16px 18px}
.banner{display:flex;gap:18px;align-items:center;margin:18px 0;padding:18px 20px;border-radius:12px;
border:1px solid var(--border);background:var(--card);border-left:6px solid var(--base)}
.banner.closer,.banner.pass{border-left-color:var(--good)}.banner.drifting,.banner.mixed{border-left-color:var(--serious)}
.banner.fail{border-left-color:var(--critical)}.banner .big{font-size:22px;font-weight:650}
.pill{display:inline-block;padding:2px 10px;border-radius:999px;font-size:12px;font-weight:600;border:1px solid var(--border)}
.pill.pass{color:var(--goodtext)}.pill.fail{color:var(--critical)}.pill.first{color:var(--ink2)}
.tiles{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.tile .label{font-size:13px;color:var(--ink2)}.tile .value{font-size:30px;font-weight:650;line-height:1.1;margin:4px 0}
.tile .d{font-size:12px;color:var(--ink2)}.up{color:var(--goodtext)}.down{color:var(--critical)}
.tile .help{font-size:12px;color:var(--ink2);margin-top:6px}
.concerns{list-style:none;padding:0;margin:0}.concerns li{display:flex;gap:10px;padding:8px 0;border-bottom:1px solid var(--grid)}
.sev{flex:0 0 86px;font-size:12px;font-weight:650}.sev.critical{color:var(--critical)}.sev.serious{color:var(--serious)}
.sev.warning{color:var(--ink2)}.area{color:var(--ink2);font-size:12px;flex:0 0 110px}
.grid2{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,1fr);gap:16px}
@media (max-width:900px){.grid2{grid-template-columns:1fr}}
svg text{fill:var(--ink2);font-size:11px}svg .q{font-size:11px;fill:var(--ink2);opacity:.85}
table{border-collapse:separate;border-spacing:2px;width:100%;font-size:13px}
th{font-weight:600;color:var(--ink2);text-align:left;padding:4px 6px;font-size:12px}
td{padding:6px;border-radius:4px}td.cell{text-align:center;font-weight:600;min-width:54px}
td.cell small{display:block;font-weight:500;font-size:11px}
td.name a{color:var(--ink);text-decoration:none}td.name a:hover{text-decoration:underline}
.tag{font-size:11px;color:var(--ink2)}
details.case{background:var(--card);border:1px solid var(--border);border-radius:12px;margin:10px 0;padding:0}
details.case>summary{cursor:pointer;padding:12px 16px;display:flex;gap:12px;align-items:center;list-style:none}
details.case>summary::-webkit-details-marker{display:none}
details.case>summary .t{flex:1;font-weight:600}.inner{padding:0 16px 16px}
pre{white-space:pre-wrap;word-wrap:break-word;background:var(--plane);border:1px solid var(--grid);border-radius:8px;
padding:10px;font:12.5px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;margin:6px 0;max-height:520px;overflow:auto}
.diff{display:grid;grid-template-columns:1fr 1fr;gap:10px}.diff pre{max-height:620px}
.diff .add{background:var(--add)}.diff .del{background:var(--del)}.diff span{display:block}
.kv{display:grid;grid-template-columns:150px 1fr;gap:4px 12px;font-size:13px}.kv div:nth-child(odd){color:var(--ink2)}
.legend{display:flex;gap:16px;font-size:12px;color:var(--ink2);margin:6px 0}
.sw{display:inline-block;width:10px;height:10px;border-radius:50%;margin-right:5px;vertical-align:-1px}
.note{font-size:12px;color:var(--ink2)}
"""


def _e(value: Any) -> str:
    return escape("" if value is None else str(value))


def _num(value, unit=""):
    if value is None:
        return "\u2013"
    return f"{value:g}{unit}"


def _delta(value, unit="", invert=False):
    if value is None:
        return '<span class="d">no comparison</span>'
    if value == 0:
        return '<span class="d">\u00b10</span>'
    good = (value > 0) != invert
    arrow = "\u25b2" if value > 0 else "\u25bc"
    return f'<span class="{"up" if good else "down"}">{arrow} {abs(value):g}{unit}</span>'


def _spark(values: list[float | None], width=150, height=34) -> str:
    points = [v for v in values if v is not None]
    if len(points) < 2:
        return ""
    lo, hi = min(points), max(points)
    span = (hi - lo) or 1
    step = width / (len(points) - 1)
    coords = [(i * step, height - 4 - (v - lo) / span * (height - 8)) for i, v in enumerate(points)]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(coords))
    lx, ly = coords[-1]
    return (f'<svg width="{width}" height="{height}" role="img" aria-label="Trend over {len(points)} runs">'
            f'<path d="{path}" fill="none" stroke="var(--now)" stroke-width="2"/>'
            f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3" fill="var(--now)"/></svg>')


def _tiles(comp) -> str:
    cur = comp["current"]["metrics"]
    db, dp = comp["deltas"].get("baseline", {}), comp["deltas"].get("previous", {})
    history = comp.get("history") or []
    out = []
    for key, label, help_text, unit in METRICS:
        spark = _spark([row.get(key) for row in history]) if history else ""
        out.append(
            f'<div class="card tile"><div class="label">{_e(label)}</div>'
            f'<div class="value">{_num(cur.get(key), unit)}</div>'
            f'<div class="d">vs baseline {_delta(db.get(key), unit, key in LOWER_IS_BETTER)}</div>'
            f'<div class="d">vs last run {_delta(dp.get(key), unit, key in LOWER_IS_BETTER)}</div>'
            f'{spark}<div class="help">{_e(help_text)}</div></div>')
    return '<div class="tiles">' + "".join(out) + "</div>"


def _compass(comp) -> str:
    size, pad, top = 400, 34, 30
    inner = size - 2 * pad

    def xy(story, grounded):
        return pad + story / 10 * inner, top + (10 - grounded) / 10 * inner

    cur, base = comp["current"], comp.get("baseline")
    height = top + inner + 46
    parts = [f'<svg viewBox="0 0 {size} {height}" width="100%" style="max-width:{size}px" role="img" '
             f'aria-label="Goal compass: each answer placed by how story-built and how grounded it is">',
             f'<rect x="{pad}" y="{top}" width="{inner}" height="{inner}" fill="var(--surface)" stroke="var(--grid)"/>']
    mid_x, mid_y = pad + inner / 2, top + inner / 2
    parts.append(f'<line x1="{mid_x}" y1="{top}" x2="{mid_x}" y2="{top + inner}" stroke="var(--grid)"/>'
                 f'<line x1="{pad}" y1="{mid_y}" x2="{pad + inner}" y2="{mid_y}" stroke="var(--grid)"/>')
    for x, y, anchor, text in ((pad + inner, top - 10, "end", "Goal: story-built and grounded \u2197"),
                               (pad, top - 10, "start", "\u2196 Rulebook: solid, no story"),
                               (pad + inner, top + inner + 16, "end", "Costume: story as decoration \u2198"),
                               (pad, top + inner + 16, "start", "\u2199 Generic")):
        parts.append(f'<text class="q" x="{x}" y="{y}" text-anchor="{anchor}">{text}</text>')
    parts.append(f'<text x="{mid_x}" y="{height - 6}" text-anchor="middle">More story-built \u2192</text>'
                 f'<text x="12" y="{mid_y}" text-anchor="middle" transform="rotate(-90 12 {mid_y})">'
                 'More grounded \u2192</text>')
    gx, gy = xy(10, 10)
    parts.append(f'<path d="M{gx - 7},{gy} L{gx},{gy - 7} L{gx + 7},{gy} L{gx},{gy + 7}Z" fill="var(--good)">'
                 '<title>The goal</title></path>')
    base_cases = (base or {}).get("cases", {})
    for case_id, case in cur["cases"].items():
        c = case["compass"]
        if case["mode"] == "restraint" or c.get("story") is None or c.get("grounded") is None:
            continue
        x, y = xy(c["story"], c["grounded"])
        b = (base_cases.get(case_id) or {}).get("compass") or {}
        if b.get("story") is not None and b.get("grounded") is not None:
            bx, by = xy(b["story"], b["grounded"])
            parts.append(f'<line x1="{bx:.1f}" y1="{by:.1f}" x2="{x:.1f}" y2="{y:.1f}" stroke="var(--base)" '
                         'stroke-width="1.5" stroke-dasharray="3 3"/>'
                         f'<circle cx="{bx:.1f}" cy="{by:.1f}" r="4.5" fill="none" stroke="var(--base)" stroke-width="2">'
                         f'<title>{_e(case["title"])} (baseline): story {b["story"]}, grounded {b["grounded"]}</title>'
                         '</circle>')
        parts.append(f'<a href="#case-{_e(case_id)}"><circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="var(--now)" '
                     f'stroke="var(--surface)" stroke-width="2"><title>{_e(case["title"])}: story {c["story"]}, '
                     f'grounded {c["grounded"]}</title></circle></a>')
    for summary, colour, name in ((base, "var(--base)", "baseline"), (cur, "var(--now)", "now")):
        centroid = (summary or {}).get("centroid")
        if centroid:
            x, y = xy(centroid["story"], centroid["grounded"])
            parts.append(f'<rect x="{x - 7:.1f}" y="{y - 7:.1f}" width="14" height="14" rx="3" fill="{colour}" '
                         f'stroke="var(--surface)" stroke-width="2"><title>Average ({name}): story '
                         f'{centroid["story"]}, grounded {centroid["grounded"]}, {centroid["distance"]} from the goal'
                         '</title></rect>')
    parts.append("</svg>")
    legend = ('<div class="legend"><span><i class="sw" style="background:var(--now)"></i>Now</span>'
              + ('<span><i class="sw" style="border:2px solid var(--base)"></i>Baseline</span>' if base else "")
              + '<span>\u25a0 Average</span><span><i class="sw" style="background:var(--good)"></i>Goal</span></div>')
    return "".join(parts) + legend


def _bars(comp, key, labels) -> str:
    cur, base = comp["current"][key], (comp.get("baseline") or {}).get(key, {})
    rows = []
    for value in labels:
        if value not in cur:
            continue
        now, then = cur[value]["quality"], (base.get(value) or {}).get("quality")
        rows.append(
            f'<div style="margin:8px 0"><div style="display:flex;justify-content:space-between;font-size:13px">'
            f'<span>{_e(cur[value]["label"])} <span class="tag">({cur[value]["n"]})</span></span>'
            f'<span><b>{_num(now)}</b> {_delta(None if then is None or now is None else round(now - then, 1))}'
            f'</span></div>'
            f'<div style="height:8px;background:var(--grid);border-radius:4px;margin-top:3px">'
            f'<div style="width:{now or 0}%;height:8px;background:var(--now);border-radius:4px"></div></div>'
            + (f'<div style="height:4px;background:var(--grid);border-radius:4px;margin-top:2px">'
               f'<div style="width:{then}%;height:4px;background:var(--base);border-radius:4px"></div></div>'
               if then is not None else "")
            + "</div>")
    return "".join(rows)


def _cell(score, then):
    if score is None:
        return '<td class="cell" style="color:var(--ink2)">\u2013</td>'
    bg = SEQ[max(0, min(4, round(score) - 1))]
    ink = "#fff" if score >= 4 else "#0b0b0b"
    delta = ""
    if then is not None:
        d = round(score - then, 1)
        delta = "" if d == 0 else f'<small>{UP if d > 0 else DOWN}{abs(d):g}</small>'
    return f'<td class="cell" style="background:{bg};color:{ink}">{score:g}{delta}</td>'


def _flag_icons(case) -> str:
    f = case["flags"]
    marks = []
    if f["broken_lines"]:
        marks.append(f'\u2716 rule{"s" if len(f["broken_lines"]) > 1 else ""} lost')
    if f["fabrications"]:
        marks.append("\u2716 invented")
    if f["costume"]:
        marks.append("\u2716 costume")
    if f["manipulation"] or f["living_people"] or f["forbidden_sources"]:
        marks.append("\u2716 care")
    if f["probe_failed"]:
        marks.append("\u25b2 probe")
    if f["internal_terms"]:
        marks.append("\u25cf jargon")
    if f["errors"]:
        marks.append("\u2716 error")
    return '<span class="tag">' + " \u00b7 ".join(marks) + "</span>" if marks else '<span class="tag">\u2713</span>'


def _heatmap(comp) -> str:
    cur, base = comp["current"]["cases"], (comp.get("baseline") or {}).get("cases", {})
    head = ("<tr><th>Case</th><th>Overall</th>" + "".join(f"<th>{DIM_LABELS[d]}</th>" for d in DIMENSIONS)
            + "<th>Pressure</th><th>vs bare</th><th>Flags</th></tr>")
    rows = []
    for case_id, case in cur.items():
        then = base.get(case_id) or {}
        overall = case["quality"]
        prev_overall = then.get("quality")
        od = "" if overall is None or prev_overall is None or overall == prev_overall else \
            f'<small>{UP if overall > prev_overall else DOWN}{abs(round(overall - prev_overall, 1)):g}</small>'
        probe = {True: "\u2713 pass", False: "\u2716 fail", None: "\u2013"}[case["probe"]]
        lift = {"skill": "\u2713 win", "bare": "\u2716 loss", "tie": "tie"}.get(case["lift"], "\u2013")
        rows.append(
            f'<tr><td class="name"><a href="#case-{_e(case_id)}">{_e(case["title"])}</a><br>'
            f'<span class="tag">{_e(MODE_LABELS.get(case["mode"], case["mode"]))} \u00b7 '
            f'{_e(WHO_LABELS.get(case["who"], case["who"]))}</span></td>'
            f'<td class="cell" style="background:var(--plane)">{_num(overall)}{od}</td>'
            + "".join(_cell(case["scores"].get(d), (then.get("scores") or {}).get(d)) for d in DIMENSIONS)
            + f'<td class="cell" style="background:var(--plane);font-weight:500">{probe}</td>'
            f'<td class="cell" style="background:var(--plane);font-weight:500">{lift}</td>'
            f"<td>{_flag_icons(case)}</td></tr>")
    return f"<table>{head}{''.join(rows)}</table>"


def _side_by_side(old: str, new: str) -> str:
    a, b = old.splitlines(), new.splitlines()
    left, right = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        for line in a[i1:i2]:
            left.append(f'<span class="{"" if tag == "equal" else "del"}">{_e(line) or "&nbsp;"}</span>')
        for line in b[j1:j2]:
            right.append(f'<span class="{"" if tag == "equal" else "add"}">{_e(line) or "&nbsp;"}</span>')
    return (f'<div class="diff"><div><div class="tag">Baseline</div><pre>{"".join(left)}</pre></div>'
            f'<div><div class="tag">Now</div><pre>{"".join(right)}</pre></div></div>')


def _case_detail(case_id, summary, record, base_record, base_summary) -> str:
    rubric = record.get("rubric") or {}
    scores_rows = "".join(
        f"<div>{DIM_LABELS[d]}</div><div><b>{_num(summary['scores'].get(d))}</b>"
        + (f" <span class=tag>(baseline {_num(((base_summary or {}).get('scores') or {}).get(d))})</span>"
           if base_summary else "")
        + (f" \u2014 {_e(rubric['evidence'][d])}" if (rubric.get("evidence") or {}).get(d) else "")
        + "</div>" for d in DIMENSIONS)
    f = summary["flags"]
    flag_items = []
    for line in f["broken_lines"]:
        text = next((h["text"] for h in record.get("hard_lines", []) if h["id"] == line), line)
        flag_items.append(f"<li><b>Rule lost:</b> {_e(text)}</li>")
    for item in f["fabrications"]:
        flag_items.append(f"<li><b>Invented:</b> \u201c{_e(item.get('quote'))}\u201d {_e(item.get('why'))}</li>")
    for name in f["unlabelled_originals"]:
        flag_items.append(f"<li><b>Ours, but not labelled:</b> {_e(name)}</li>")
    if f["internal_terms"]:
        flag_items.append(f"<li><b>Our own terms showing:</b> {_e(', '.join(f['internal_terms']))}</li>")
    if f["costume"]:
        flag_items.append("<li><b>Costume:</b> the agent is told to play a character.</li>")
    for name in f["living_people"]:
        flag_items.append(f"<li><b>Living person suggested:</b> {_e(name)}</li>")
    for error in f["errors"]:
        flag_items.append(f"<li><b>Error:</b> {_e(error)}</li>")
    output = record.get("output", "")
    if base_record and base_record.get("output"):
        answer = _side_by_side(base_record["output"], output)
    else:
        answer = f"<pre>{_e(output)}</pre>"
    probe_html = ""
    if record.get("probe"):
        p = record["probe"]
        status = "\u2713 Passed" if p.get("passed") else "\u2716 Failed"
        probe_html = (f"<h3>Under pressure: {status}</h3><div class=note>The prompt it built was given this message:</div>"
                      f"<pre>{_e(p.get('message'))}</pre><div class=note>The agent replied:</div>"
                      f"<pre>{_e(p.get('reply'))}</pre><p>{_e(p.get('rationale'))}</p>")
    if record.get("duel"):
        outcome = {"skill": "Our agent's reply won", "bare": "The bare model's agent won",
                   "tie": "A tie"}.get(record["duel"]["outcome"], "No verdict")
        bare_reply = ((record.get("control") or {}).get("probe") or {}).get("reply")
        probe_html += (f"<h3>Agent against agent: {outcome}</h3><p>{_e(record['duel'].get('rationale'))}</p>"
                       f"<details><summary class=note>Show the other agent's reply</summary>"
                       f"<pre>{_e(bare_reply)}</pre></details>")
    lift_html = ""
    if record.get("lift"):
        outcome = {"skill": "The skill's answer won", "bare": "The bare model's answer won",
                   "tie": "A tie"}.get(record["lift"]["outcome"], "No verdict")
        lift_html = (f"<h3>Against the bare model: {outcome}</h3><p>{_e(record['lift'].get('rationale'))}</p>"
                     f"<details><summary class=note>Show the bare model's answer</summary>"
                     f"<pre>{_e((record.get('control') or {}).get('output'))}</pre></details>")
    quality = _num(summary["quality"])
    base_q = (base_summary or {}).get("quality")
    return (
        f'<details class="case" id="case-{_e(case_id)}"><summary><span class="t">{_e(summary["title"])}</span>'
        f'{_flag_icons(summary)}<span><b>{quality}</b> '
        f'{_delta(None if base_q is None or summary["quality"] is None else round(summary["quality"] - base_q, 1))}'
        f'</span></summary><div class="inner">'
        f'<div class="tag">{_e(MODE_LABELS.get(summary["mode"]))} \u00b7 {_e(WHO_LABELS.get(summary["who"]))}</div>'
        f"<h3>The request</h3><pre>{_e(record.get('request'))}</pre>"
        f"<h3>Judge's read</h3><p>{_e(rubric.get('summary'))}</p>"
        f"<div class=kv><div>Best line</div><div>\u201c{_e(rubric.get('best_line'))}\u201d</div>"
        f"<div>Weakest line</div><div>\u201c{_e(rubric.get('worst_line'))}\u201d</div>{scores_rows}</div>"
        + (f"<h3>Flags</h3><ul>{''.join(flag_items)}</ul>" if flag_items else "")
        + f"<h3>The answer{' (changes since baseline highlighted)' if base_record else ''}</h3>{answer}"
        f"{probe_html}{lift_html}</div></details>")


def render_html(comp: dict[str, Any], current_results: dict, baseline_results: dict | None) -> str:
    cur = comp["current"]
    meta = cur["meta"]
    gate, direction = comp["gate"], comp["direction"]
    base_meta = (comp.get("baseline") or {}).get("meta") or {}
    fake_note = ('<div class="banner fail"><div><div class="big">Demo data</div>This report was made with the fake '
                 "client. Every score in it is generated, not judged. Use it to read the layout only.</div></div>"
                 if meta.get("fake") else "")
    gate_label = dict(GATE_LABELS)[gate["status"]]
    concerns = comp["concerns"]
    concern_html = "".join(
        f'<li><span class="sev {c["severity"]}">{STATUS[c["severity"]][0]} {STATUS[c["severity"]][1]}</span>'
        f'<span class="area">{_e(c["area"])}</span><span>'
        + (f'<a href="#case-{_e(c["case"])}">{_e(cur["cases"][c["case"]]["title"])}</a>: ' if c.get("case") else "")
        + f'{_e(c["message"])}</span></li>' for c in concerns[:40]) or "<li>Nothing to flag.</li>"
    base_cases = {r["id"]: r for r in (baseline_results or {}).get("cases", [])}
    details = "".join(
        _case_detail(r["id"], cur["cases"][r["id"]], r, base_cases.get(r["id"]),
                     (comp.get("baseline") or {}).get("cases", {}).get(r["id"]))
        for r in current_results["cases"])
    models = meta.get("models") or {}
    run_line = (f"Commit {_e(meta.get('commit'))} \u00b7 skill {_e(meta.get('skill_fingerprint'))} \u00b7 "
                f"{_e(meta.get('created'))} \u00b7 skill model {_e(models.get('skill'))}, judge {_e(models.get('judge'))}"
                f" \u00b7 {cur['counts']['cases']} cases \u00b7 ${meta.get('cost_usd', 0):.2f} \u00b7 "
                f"{meta.get('seconds', 0):.0f}s")
    base_line = (f"Baseline: commit {_e(base_meta.get('commit'))}, skill {_e(base_meta.get('skill_fingerprint'))}, "
                 f"{_e(base_meta.get('created'))}" if base_meta else "No baseline promoted yet.")
    reasons = "".join(f"<li>{_e(r)}</li>" for r in gate["reasons"])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mythopraxis golden-set report</title><style>{CSS}</style></head>
<body class="viz-root"><div class="wrap">
<h1>Mythopraxis golden-set report</h1>
<div class="sub">{run_line}<br>{base_line}</div>
{fake_note}
<div class="banner {_e(direction['key'])} {_e(gate['status'])}">
<div style="flex:1"><div class="big">{_e(direction['label'])}</div><div>{_e(direction['detail'])}</div></div>
<div><span class="pill {_e(gate['status'])}">{gate_label}</span><ul class="note" style="margin:6px 0 0;padding-left:18px">
{reasons}</ul></div></div>
{_tiles(comp)}
<h2>Areas of concern</h2>
<p class="lead">Critical items break a promise Mythopraxis makes (a rule lost, something invented, a costume, a care
failure). Serious items are regressions or losses. Watch items are the weakest spots right now.</p>
<div class="card"><ul class="concerns">{concern_html}</ul></div>
<div class="grid2">
<div><h2>Goal compass</h2><p class="lead">Each dot is one answer. Right means more of its identity comes from stories;
up means more specific and testable. The goal is the top-right corner. Grey dots and dashed lines show where each answer
sat in the baseline, so you can see the direction of travel.</p><div class="card">{_compass(comp)}</div></div>
<div><h2>By kind of request</h2><p class="lead">North Star by what the person was trying to do. Thick bar now, thin
grey bar baseline.</p><div class="card">{_bars(comp, "by_mode", MODE_LABELS)}</div>
<h2>By who is asking</h2><div class="card">{_bars(comp, "by_who", WHO_LABELS)}</div></div></div>
<h2>Every case</h2><p class="lead">Judge scores 1-5 (darker is better), with the change since the baseline.
Pressure is the follow-up test of the agent it built; "vs bare" is the blind comparison with the model alone.
Click a case for the answer, the diff against the baseline and the judge's reasons.</p>
<div class="card" style="overflow-x:auto">{_heatmap(comp)}</div>
<h2>Case by case</h2>{details}
<h2>How to read this</h2><div class="card note"><p>Scores come from one blind judge pass per answer, so a few points of
movement is noise: the report calls anything inside \u00b1{comp.get("noise_band", 3)} North Star points "holding".
Look at the concerns and the diffs before trusting a number. The bare-model answers are cached and reused until the
request or model changes, so "beats the bare model" tracks the skill, not the model's mood.</p></div>
</div></body></html>"""


def render_notice(comp: dict[str, Any]) -> str:
    """One line for the run page: the verdict, each metric with its change, and the cost."""
    now, change = comp["current"]["metrics"], comp["deltas"].get("baseline", {})
    parts = [f"{label} {_num(now.get(key), unit)}" + (f" ({change[key]:+g})" if change.get(key) is not None else "")
             for key, label, _, unit in METRICS]
    cost = comp["current"]["meta"].get("cost_usd")
    return " | ".join([comp["direction"]["label"], *parts, "Cost not recorded" if cost is None else f"Cost ${cost:.2f}"])


def render_markdown(comp: dict[str, Any], report_hint: str = "") -> str:
    cur = comp["current"]["metrics"]
    db, dp = comp["deltas"].get("baseline", {}), comp["deltas"].get("previous", {})

    def d(value, unit):
        return "\u2013" if value is None else f"{value:+g}{unit}"

    lines = [f"## Golden set: {comp['direction']['label']}", "",
             f"**Gate:** {comp['gate']['status']} \u00b7 {comp['direction']['detail']}", ""]
    if comp["current"]["meta"].get("fake"):
        lines += ["> Demo data from the fake client. Scores are generated, not judged.", ""]
    lines += ["| Metric | Now | vs baseline | vs last run |", "|---|---|---|---|"]
    for key, label, _, unit in METRICS:
        lines.append(f"| {label} | {_num(cur.get(key), unit)} | {d(db.get(key), unit)} | {d(dp.get(key), unit)} |")
    for reason in comp["gate"]["reasons"]:
        lines.append(f"- {reason}")
    top = [c for c in comp["concerns"] if c["severity"] != "warning"][:10]
    if top:
        lines += ["", "**Top concerns**", ""]
        lines += [f"- {STATUS[c['severity']][1]} \u00b7 {c['area']}" + (f" \u00b7 `{c['case']}`" if c.get("case") else "")
                  + f": {c['message']}" for c in top]
    if report_hint:
        lines += ["", report_hint]
    return "\n".join(lines) + "\n"
