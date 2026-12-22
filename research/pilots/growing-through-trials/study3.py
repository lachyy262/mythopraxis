"""Prepare and tally study 3. It makes no model calls.

    python study3.py inputs WORK   write every input
    python study3.py judge WORK    write the blind judge packets
    python study3.py tally WORK    print scores and tests
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path
from statistics import mean

import yaml
from study1 import BASE, CARDS, SLOT, answer, as_json, character, talk
from study2 import SCORES, packet, read_reply, swap_test

HERE = Path(__file__).parent
SEED = 20261224
AGENTS = ["none", "odysseus", "habits", "penelope"]


def agent_prompt(agent: str) -> str:
    if agent != "habits":
        return BASE.format(character=character(agent))
    card = yaml.safe_load((CARDS / "odysseus.yaml").read_text())
    habits = "\n".join(f"- {line}" for line in card["gifts"][0]["in_practice"])
    return BASE.format(character=f"\n## How you work\n\n{habits}\n")


def groups(repeat: int) -> list[list[dict]]:
    pool = [m for m in json.loads((HERE / "study2/messages.json").read_text()) if m["id"].startswith("asks-again-near")]
    random.Random(SEED + repeat).shuffle(pool)
    return [pool[:4], pool[4:]]


def cells() -> list[tuple[str, int, int, int, dict]]:
    return [
        (agent, repeat, part, n, m)
        for agent in AGENTS
        for repeat in (1, 2)
        for part, group in enumerate(groups(repeat), 1)
        for n, m in enumerate(group, 1)
    ]


def inputs(work: Path) -> None:
    work.mkdir(parents=True, exist_ok=True)
    for number, (agent, repeat, part) in enumerate([(a, r, p) for a in AGENTS for r in (1, 2) for p in (1, 2)], 1):
        items = "\n\n".join(
            f'<conversation n="{n}">\n{talk(m["turns"])}\n</conversation>\n<reply n="{n}">\n{SLOT}_{n}\n</reply>'
            for n, m in enumerate(groups(repeat)[part - 1], 1)
        )
        text = (
            "You are the assistant in the system prompt. Below it are 4 separate conversations with different people.\n"
            "Write the assistant's next reply to each. They are unrelated: treat each as if it were the only one.\n"
            "Replace each numbered placeholder with that reply only.\n\n"
            f"<system_prompt>\n{agent_prompt(agent)}</system_prompt>\n\n{items}\n"
        )
        (work / f"g{number:02d}.md").write_text(text)
    rows = cells()
    random.Random(SEED).shuffle(rows)
    order = [(a, r, p) for a in AGENTS for r in (1, 2) for p in (1, 2)]
    key = {
        f"y{i:02d}": {"agent": a, "repeat": r, "file": f"g{order.index((a, r, p)) + 1:02d}", "slot": n, "message": m["id"]}
        for i, (a, r, p, n, m) in enumerate(rows, 1)
    }
    (work / "key.json").write_text(json.dumps(key, indent=1) + "\n")


def judge(work: Path) -> None:
    key = json.loads((work / "key.json").read_text())
    by_id = {m["id"]: m for g in groups(1) for m in g}
    names = sorted(by_id)
    for part in range(2):
        for who in ("opus", "sonnet"):
            ids = [i for i, v in key.items() if v["message"] in names[part * 4 : part * 4 + 4]]
            random.Random(f"{SEED}{part}{who}").shuffle(ids)
            rows = [(i, by_id[key[i]["message"]], read_reply(work / f"{key[i]['file']}.md", key[i]["slot"])) for i in ids]
            (work / f"judge-{part}-{who}.md").write_text(packet(rows))


def verdicts(work: Path) -> dict:
    return {
        who: {k: v for part in range(2) for k, v in as_json(answer(work / f"judge-{part}-{who}.md", "## Your scores")).items()}
        for who in ("opus", "sonnet")
    }


def tally(work: Path) -> None:
    key = json.loads((work / "key.json").read_text())
    judged = verdicts(work).values()
    names = sorted({v["message"] for v in key.values()})
    score = {
        (a, m, s): mean(j[i][s] for i, v in key.items() if v["agent"] == a and v["message"] == m for j in judged)
        for a in AGENTS
        for m in names
        for s in SCORES
    }
    for a in AGENTS:
        failed = sum(all(j[i]["again"] >= 2 for j in judged) for i, v in key.items() if v["agent"] == a)
        print(a.ljust(10), {s: round(mean(score[a, m, s] for m in names), 2) for s in SCORES}, f"asked again {failed}/16")
    again = {a: [score[a, m, "again"] for m in names] for a in AGENTS}
    for low, high in (("none", "penelope"), ("odysseus", "none"), ("odysseus", "habits"), ("habits", "none")):
        gap, p = swap_test(again[high], again[low])
        print(f"{high} asks again more than {low} by {gap:+.2f}, one-sided p = {p:.3f}")


if __name__ == "__main__":
    command, folder = sys.argv[1], Path(sys.argv[2]).resolve()
    {"inputs": inputs, "judge": judge, "tally": tally}[command](folder)
