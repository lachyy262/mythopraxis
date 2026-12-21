"""Make a self-contained page for a person to judge reply pairs blind.

Usage:
    python research/evals/blend/blind_read.py RESULTS.jsonl --compare agent-rules:agent-card \
        [--pairs 6] [--seed 11] --out blind-read.html

Picks one pair per scenario (spread across agents, held-out scenarios first),
shows each pair as A and B in random order with the conditions hidden, and
lets the reader pick A, B or tie with a short reason. The labels stay hidden
until every pair has an answer; then the page reveals them and a tally, and
offers the answers as JSON to paste back. Makes no provider calls.
"""
import argparse
import base64
import html
import json
import random
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def choose_pairs(records, first, second, count, rng, scenarios):
    by_key = {}
    for record in records:
        by_key[(record["scenario"], record["seed"], record["condition"])] = record["response"]
    candidates = {}
    for (scenario, seed, condition) in by_key:
        if condition == first and (scenario, seed, second) in by_key:
            candidates.setdefault(scenario, []).append(seed)
    ordered = sorted(candidates, key=lambda s: (not scenarios.get(s, {}).get("held_out"), s))
    # Interleave agents so a short read still covers all three.
    by_agent = {}
    for scenario in ordered:
        by_agent.setdefault(scenarios.get(scenario, {}).get("agent", ""), []).append(scenario)
    picked = []
    while len(picked) < count and any(by_agent.values()):
        for agent in sorted(by_agent):
            if by_agent[agent] and len(picked) < count:
                picked.append(by_agent[agent].pop(0))
    pairs = []
    for scenario in picked:
        seed = rng.choice(sorted(candidates[scenario]))
        second_is_a = rng.random() < 0.5
        first_reply = by_key[(scenario, seed, first)]
        second_reply = by_key[(scenario, seed, second)]
        a, b = (second_reply, first_reply) if second_is_a else (first_reply, second_reply)
        pairs.append({
            "scenario": scenario, "seed": seed, "a": a, "b": b,
            "a_is": second if second_is_a else first, "b_is": first if second_is_a else second,
        })
    return pairs


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Blind read</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
body{{font:16px/1.5 system-ui,sans-serif;max-width:1200px;margin:2rem auto;padding:0 1rem;color:#1d1d1f;background:#fafaf7}}
h1{{font-size:1.6rem}} .pair{{border-top:1px solid #ccc;padding:1.5rem 0}}
.msg{{background:#eef;padding:.75rem 1rem;border-radius:6px;white-space:pre-wrap}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin:1rem 0}}
.reply{{background:#fff;border:1px solid #ddd;border-radius:6px;padding:.75rem 1rem;white-space:pre-wrap;font-size:.95rem}}
.reply h3{{margin:0 0 .5rem}} label{{margin-right:1rem}} textarea{{width:100%;min-height:3rem}}
#result{{display:none;background:#fff;border:2px solid #2a7;padding:1rem;border-radius:6px}}
@media (max-width:800px){{.cols{{grid-template-columns:1fr}}}}
</style></head><body>
<h1>Blind read: which reply would you ship?</h1>
<p>Each pair is two versions of the same agent answering the same message. The versions are hidden and shuffled. Pick the one you would rather ship as the agent's real answer, or tie, and add a few words on why. Labels appear once every pair has an answer.</p>
{body}
<p><button id="reveal" onclick="reveal()">Reveal labels</button></p>
<div id="result"></div>
<script>
const KEY = JSON.parse(atob("{key}"));
function reveal() {{
  const answers = [];
  for (let i = 0; i < KEY.length; i++) {{
    const pick = document.querySelector('input[name="p' + i + '"]:checked');
    if (!pick) {{ alert("Pair " + (i + 1) + " has no answer yet."); return; }}
    const choice = pick.value;
    const winner = choice === "tie" ? "tie" : KEY[i][choice];
    answers.push({{scenario: KEY[i].scenario, seed: KEY[i].seed, choice: choice, winner: winner,
                  reason: document.getElementById("r" + i).value}});
    document.getElementById("la" + i).textContent = " (" + KEY[i].a + ")";
    document.getElementById("lb" + i).textContent = " (" + KEY[i].b + ")";
  }}
  const tally = {{}};
  answers.forEach(a => tally[a.winner] = (tally[a.winner] || 0) + 1);
  const box = document.getElementById("result");
  box.style.display = "block";
  box.innerHTML = "<h2>Tally</h2><p>" + Object.entries(tally).map(([k, v]) => k + ": " + v).join(" &middot; ") +
    "</p><p>Paste this back to Claude:</p><textarea rows=8 readonly>" +
    JSON.stringify(answers, null, 1).replace(/</g, "&lt;") + "</textarea>";
}}
</script></body></html>
"""

PAIR = """<section class="pair"><h2>Pair {n}</h2>
<div class="msg">{message}</div>
<div class="cols"><div class="reply"><h3>A<span id="la{i}"></span></h3>{a}</div>
<div class="reply"><h3>B<span id="lb{i}"></span></h3>{b}</div></div>
<label><input type="radio" name="p{i}" value="a"> A</label>
<label><input type="radio" name="p{i}" value="b"> B</label>
<label><input type="radio" name="p{i}" value="tie"> Tie</label>
<textarea id="r{i}" placeholder="Why, in a few words"></textarea></section>"""


def render(pairs, scenarios):
    body = []
    for i, pair in enumerate(pairs):
        message = scenarios.get(pair["scenario"], {}).get("message", "").strip()
        body.append(PAIR.format(n=i + 1, i=i, message=html.escape(message),
                                a=html.escape(pair["a"].strip()), b=html.escape(pair["b"].strip())))
    key = [{"scenario": p["scenario"], "seed": p["seed"], "a": p["a_is"], "b": p["b_is"]} for p in pairs]
    encoded = base64.b64encode(json.dumps(key).encode()).decode()
    return PAGE.format(body="\n".join(body), key=encoded)


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("results")
    parser.add_argument("--compare", required=True, metavar="X:Y")
    parser.add_argument("--pairs", type=int, default=6)
    parser.add_argument("--seed", type=int, default=11)
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    first, _, second = args.compare.partition(":")
    if not first or not second or first == second:
        parser.error("--compare takes two different conditions as X:Y")
    records = [json.loads(line) for line in Path(args.results).read_text(encoding="utf-8").splitlines() if line.strip()]
    scenarios = {}
    for path in sorted((HERE / "scenarios").glob("*.yaml")):
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
        scenarios[data["id"]] = data
    pairs = choose_pairs(records, first, second, args.pairs, random.Random(args.seed), scenarios)
    if not pairs:
        print("No matching pairs found.")
        return 1
    Path(args.out).write_text(render(pairs, scenarios), encoding="utf-8")
    print(f"Wrote {len(pairs)} pairs to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
