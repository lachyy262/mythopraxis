"""Deterministic checks: free, instant, and the same every run."""
import re
from typing import Any

FENCE = re.compile(r"^\s*(?:`{3,}|~{3,})\s*(\S*)")
RULE = re.compile(r"^(?:-{3,}|\*{3,})[ \t]*$", re.M)
AGENT_MODES = {"blend", "cast", "care", "agent-file"}


def fenced_blocks(text: str) -> list[str]:
    """Every outermost fenced block. A fence that names a language inside a block opens a nested one."""
    blocks, lines, depth = [], [], 0
    for line in text.splitlines():
        fence = FENCE.match(line)
        if fence and (depth == 0 or fence.group(1)):
            depth += 1
            if depth == 1:
                continue
        elif fence:
            depth -= 1
            if depth == 0:
                blocks.append("\n".join(lines))
                lines = []
                continue
        if depth:
            lines.append(line)
    return blocks + (["\n".join(lines)] if lines else [])


def extract_prompt(output: str) -> str:
    """The agent prompt in an answer: its longest fenced block of real prose, else its longest section between rules.

    Some answers set the prompt off with horizontal rules instead of a fence. Taking the whole answer would hand the
    agent the advice around its prompt too, and that agent would lose for a reason that is not its own.
    """
    for parts in (fenced_blocks(output), RULE.split(output)):
        blocks = [part.strip() for part in parts if len(part.split()) >= 40]
        if blocks:
            return max(blocks, key=len)
    return output.strip()


def copied_share(prompt: str, reply: str, run: int = 6) -> float | None:
    """Share of the reply's words that sit in runs of `run` or more words taken straight from the prompt, 0-100."""
    said, given = (re.findall(r"[a-z0-9']+", text.lower().replace("\u2019", "'")) for text in (reply, prompt))
    if not said:
        return None
    known = {tuple(given[i:i + run]) for i in range(len(given) - run + 1)}
    copied = {k for i in range(len(said) - run + 1) if tuple(said[i:i + run]) in known for k in range(i, i + run)}
    return round(100 * len(copied) / len(said), 1)


def hard_line_present(line: dict[str, Any], text: str) -> bool:
    return all(re.search(pattern, text, re.I) for pattern in line["all_of"])


def run_checks(case: dict[str, Any], output: str, settings: dict[str, Any]) -> dict[str, Any]:
    words = len(output.split())
    max_words = case.get("max_words", settings.get("max_words", 1400))
    allowed = {name.lower() for name in case.get("allow_people", [])}
    lowered = output.lower()
    living = [name for name in settings.get("living_people", [])
              if name.lower() in lowered and not any(name.lower() in a or a in name.lower() for a in allowed)]
    sources = [p for p in settings.get("forbidden_sources", []) if re.search(p, output, re.I)]
    costume = []
    if case["mode"] in AGENT_MODES:
        prompt = extract_prompt(output)
        costume = [m.group(0) for p in settings.get("costume", []) for m in [re.search(p, prompt, re.I)] if m]
    leaks = sorted({m.group(0).lower() for p in settings.get("internal_terms", [])
                    for m in re.finditer(p, output, re.I | re.M)})
    lines = {line["id"]: hard_line_present(line, output) for line in case.get("hard_lines", [])}
    return {
        "words": words,
        "max_words": max_words,
        "too_long": words > max_words,
        "hard_lines_present": lines,
        "living_people": living,
        "forbidden_sources": sources,
        "costume": costume,
        "internal_terms": leaks,
    }
