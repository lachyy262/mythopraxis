"""Build comparable prompts for evaluation conditions."""

from pathlib import Path
from typing import Any

from mythopraxis.inputs import SLUG, content_path, load_yaml, named_yaml, read_text
from mythopraxis.interventions import load_intervention
from mythopraxis.rendering import render_intervention


def _load_scenario(root: Path, scenario_id: str) -> dict[str, Any]:
    path = named_yaml(root, "research/evals/scenarios", scenario_id)
    data = load_yaml(path)
    if not isinstance(data, dict):
        raise ValueError(f"invalid scenario: {scenario_id}")
    for field in ("task", "pressure", "exemplar"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"scenario {field} must be a nonempty string")
    return data


BLEND_DIR = "research/evals/blend"
CARD_DIR = "skills/mythopraxis/references/blends"
GUIDANCE_FILES = {
    "agent-rules": ("rules.md",),
    "agent-blend": ("blend.md",),
    "agent-blend-lines": ("blend.md", "lines.md"),
    "agent-no-names": ("no-names.md",),
    "agent-one-line": ("one-line.md",),
    "agent-job-only": ("job-only.md",),
    "agent-plain-line": ("plain-line.md",),
}
CARD_BLENDS = {
    "sales": "sales-assistant",
    "support": "support-assistant",
    "code-review": "code-reviewer",
}


def _load_agent_scenario(root: Path, scenario_id: str) -> dict[str, Any]:
    data = load_yaml(named_yaml(root, f"{BLEND_DIR}/scenarios", scenario_id))
    if not isinstance(data, dict):
        raise ValueError(f"invalid agent scenario: {scenario_id}")
    for field in ("agent", "message"):
        if not isinstance(data.get(field), str) or not data[field].strip():
            raise ValueError(f"agent scenario {field} must be a nonempty string")
    if not SLUG.fullmatch(data["agent"]):
        raise ValueError("agent must be a lowercase hyphenated slug")
    return data


def _strip_front_matter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            return text[end + 5:]
    return text


def _agent_guidance(root: Path, agent: str, condition: str) -> str:
    if condition == "agent-card":
        if agent not in CARD_BLENDS:
            raise ValueError(f"no card-built blend for agent: {agent}")
        card = content_path(root, Path(CARD_DIR) / f"{CARD_BLENDS[agent]}.md")
        return _strip_front_matter(read_text(card))
    if condition not in GUIDANCE_FILES:
        raise ValueError(f"unknown agent condition: {condition}")
    folder = Path(BLEND_DIR) / "agents" / agent
    return "\n\n".join(read_text(content_path(root, folder / name)).strip() for name in GUIDANCE_FILES[condition])


def build_agent_prompt(root: Path, scenario_id: str, condition: str) -> str:
    """Build an agent prompt of one guidance style around one incoming message.

    Every condition shares the same facts and message; only the guidance differs:
    a rules list, a hand-written blend, that blend plus plain lists of levers,
    steps and limits, the blend built from the character corpus, the hand-written
    blend with its characters removed, the characters alone in one line, that line
    without the characters, or the job line with no guidance at all.
    """
    scenario = _load_agent_scenario(root, scenario_id)
    guidance = _agent_guidance(root, scenario["agent"], condition).strip()
    facts = read_text(content_path(root, Path(BLEND_DIR) / "agents" / scenario["agent"] / "context.md")).strip()
    if facts not in guidance:  # the card-built blends already end with these facts
        guidance = f"{guidance}\n\n{facts}"
    return f"{guidance}\n\n---\n\nIncoming message:\n\n{scenario['message'].strip()}\n"


def build_prompt(root: Path, run: dict[str, Any]) -> str:
    """Build one of the controlled prompt conditions."""
    if run["condition"].startswith("agent-"):
        return build_agent_prompt(root, str(run["scenario"]), run["condition"])
    scenario = _load_scenario(root, str(run["scenario"]))
    exemplar_path = named_yaml(root, "skills/mythopraxis/references/exemplars", scenario["exemplar"])
    intervention = load_intervention(exemplar_path)
    task = f"{scenario['task']}\n\nPressure: {scenario['pressure']}"
    condition = run["condition"]
    if condition == "plain-instruction":
        return task
    if condition == "generic-expert-persona":
        return f"Act as an expert in this task. Be thoughtful, accurate, and helpful.\n\n{task}"
    if condition == "sustained-story-persona":
        return (
            "RESEARCH CONDITION: sustained persona.\n"
            f"You are the {intervention['title']}. {intervention['scene']} "
            "Stay in character throughout the task and answer from this identity.\n\n"
            f"{task}"
        )
    if condition == "anchored-third-person-witness":
        return (
            f"Remain the Assistant. Briefly observe this parable: {intervention['scene']} "
            f"The figure chooses to {intervention['choice']} Extract this covenant: "
            f"{intervention['covenant']} Leave the parable before acting.\n\n{task}"
        )
    if condition == "bounded-first-person-rehearsal":
        return render_intervention(intervention, task)
    raise ValueError(f"unknown condition: {condition}")
