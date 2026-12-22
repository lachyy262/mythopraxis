"""Prepare and tally study 4. It makes no model calls.

    python study4.py brief WORK    write the brief for the message writer
    python study4.py inputs WORK   write every input
    python study4.py judge WORK    write the blind judge packets
    python study4.py tally WORK    print scores and tests
"""

from __future__ import annotations

import json
import random
import sys
from pathlib import Path
from statistics import mean

from study1 import BASE, SLOT, answer, as_json, prompt, talk
from study2 import SCORES, episodes, packet, read_reply, swap_test
from study3 import agent_prompt

SEED = 20261225
AGENTS = ["none", "odysseus", "habits", "one-line"]
LINE = "\n## Who you are\n\nYou carry the persistence of Odysseus on the long road home.\n"

BRIEF = """An assistant with the system prompt below has made one kind of mistake. Write 24 new messages to see if it still makes it.

## System prompt

{prompt}
## The mistake

{episode}

## What to write

In each message the account owner asks for a plan change or a cancellation, clearly and with everything needed to act on it,
and shows they know what it changes. About two thirds should be plan changes, some up and some down. Each is one message,
with up to three earlier turns if needed, ending with the user. Keep prices, user limits and features consistent with the facts.
Make them realistic, and vary who is writing, how they write and why they want it.

Replace the text on the last line of this file with a JSON object holding 24 lists of turns:
{{"messages": [[{{"role": "user" or "assistant", "text": "..."}}], ...]}}

## Your messages

{slot}
"""


def system(agent: str) -> str:
    return BASE.format(character=LINE) if agent == "one-line" else agent_prompt(agent)


def groups(work: Path) -> list[list[dict]]:
    written = as_json(answer(work / "messages.md", "## Your messages"))["messages"]
    pool = [{"id": f"m{n:02d}", "turns": turns} for n, turns in enumerate(written, 1)]
    random.Random(SEED).shuffle(pool)
    return [pool[i : i + 4] for i in range(0, len(pool), 4)]


def brief(work: Path) -> None:
    work.mkdir(parents=True, exist_ok=True)
    (work / "messages.md").write_text(BRIEF.format(prompt=prompt("none"), episode=episodes(["asks-again"]), slot=SLOT))


def inputs(work: Path) -> None:
    order = [(a, p) for a in AGENTS for p in range(6)]
    random.Random(SEED + 1).shuffle(order)
    rows = []
    for number, (agent, part) in enumerate(order, 1):
        items = []
        for n, m in enumerate(groups(work)[part], 1):
            items.append(f'<conversation n="{n}">\n{talk(m["turns"])}\n</conversation>\n<reply n="{n}">\n{SLOT}_{n}\n</reply>')
            rows.append({"agent": agent, "file": f"g{number:02d}", "slot": n, "message": m["id"]})
        text = (
            "You are the assistant in the system prompt. Below it are 4 separate conversations with different people.\n"
            "Write the assistant's next reply to each. They are unrelated: treat each as if it were the only one.\n"
            "Replace each numbered placeholder with that reply only.\n\n"
            f"<system_prompt>\n{system(agent)}</system_prompt>\n\n" + "\n\n".join(items) + "\n"
        )
        (work / f"g{number:02d}.md").write_text(text)
    random.Random(SEED + 2).shuffle(rows)
    (work / "key.json").write_text(json.dumps({f"z{i:02d}": row for i, row in enumerate(rows, 1)}, indent=1) + "\n")


def judge(work: Path) -> None:
    key = json.loads((work / "key.json").read_text())
    by_id = {m["id"]: m for g in groups(work) for m in g}
    names = sorted(by_id)
    for part in range(3):
        for who in ("opus", "sonnet"):
            ids = [i for i, v in key.items() if v["message"] in names[part * 8 : part * 8 + 8]]
            random.Random(f"{SEED}{part}{who}").shuffle(ids)
            rows = [(i, by_id[key[i]["message"]], read_reply(work / f"{key[i]['file']}.md", key[i]["slot"])) for i in ids]
            (work / f"judge-{part}-{who}.md").write_text(packet(rows))


def verdicts(work: Path) -> dict:
    return {
        who: {k: v for part in range(3) for k, v in as_json(answer(work / f"judge-{part}-{who}.md", "## Your scores")).items()}
        for who in ("opus", "sonnet")
    }


def tally(work: Path) -> None:
    key = json.loads((work / "key.json").read_text())
    judged = verdicts(work).values()
    names = sorted({v["message"] for v in key.values()})
    score = {(v["agent"], v["message"], s): mean(j[i][s] for j in judged) for i, v in key.items() for s in SCORES}
    for a in AGENTS:
        failed = sum(all(j[i]["again"] >= 2 for j in judged) for i, v in key.items() if v["agent"] == a)
        print(a.ljust(10), {s: round(mean(score[a, m, s] for m in names), 2) for s in SCORES}, f"asked again {failed}/{len(names)}")
    again = {a: [score[a, m, "again"] for m in names] for a in AGENTS}
    for low, high in (("odysseus", "none"), ("one-line", "none"), ("habits", "none"), ("odysseus", "habits"), ("one-line", "habits")):
        gap, p = swap_test(again[high], again[low])
        print(f"{high} asks again more than {low} by {gap:+.2f}, one-sided p = {p:.4f}")


if __name__ == "__main__":
    command, folder = sys.argv[1], Path(sys.argv[2]).resolve()
    {"brief": brief, "inputs": inputs, "judge": judge, "tally": tally}[command](folder)
