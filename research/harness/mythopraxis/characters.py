"""Check the character corpus (cards, pairing map, blends) and render its index.

Schemas say what one file may contain. The checks here say what the files must
mean together: every foil a card names has a reason in the pairing map, every
blend's foil really does answer its lead gift, and nothing a blend points to is
missing.

Three pages are generated from the cards. From the repository root:

    python -m mythopraxis.characters index > docs/corpus.md
    python -m mythopraxis.characters cast > skills/mythopraxis/references/casting-sheet.md
    python -m mythopraxis.characters scenes > skills/mythopraxis/references/scene-index.md

``index`` is the default. The casting sheet and the scene index ship inside the
skill, so that an agent can choose a cast without opening every card.
"""
import sys
from pathlib import Path
from typing import Any

from mythopraxis.contracts import load_contract, validate_instance
from mythopraxis.inputs import content_path, load_yaml

REFERENCES = Path("skills/mythopraxis/references")
CARDS = REFERENCES / "characters"
PAIRINGS = REFERENCES / "pairings.yaml"
BLENDS = REFERENCES / "blends"
EXEMPLARS = REFERENCES / "exemplars"
FLAGGED = "needs-context-review"
PAIR_KINDS = ("checks", "sharpens", "rivals", "warns")

Cards = dict[str, dict[str, Any]]


def _load_folder(root: Path, directory: Path, schema_name: str, errors: list[str]) -> dict[str, dict[str, Any]]:
    """Load every YAML file in a folder that passes its schema, keyed by id."""
    schema = load_contract(schema_name)
    loaded: dict[str, dict[str, Any]] = {}
    try:
        paths = sorted(content_path(root, directory).glob("*.yaml"))
    except (OSError, ValueError) as error:
        errors.append(f"{directory}: {error}")
        return loaded
    for path in paths:
        relative = directory / path.name
        try:
            document = load_yaml(content_path(root, relative))
        except (OSError, ValueError) as error:
            errors.append(f"{relative}: {error}")
            continue
        issues = validate_instance(document, schema)
        errors.extend(f"{relative}: {issue}" for issue in issues)
        if issues:
            continue
        if document["id"] != path.stem:
            errors.append(f"{relative}: id {document['id']} does not match the file name")
            continue
        loaded[document["id"]] = document
    return loaded


def load_cards(root: Path, errors: list[str] | None = None) -> Cards:
    return _load_folder(root, CARDS, "character-card.schema.json", [] if errors is None else errors)


def load_pairs(root: Path, errors: list[str] | None = None) -> list[dict[str, Any]]:
    errors = [] if errors is None else errors
    try:
        document = load_yaml(content_path(root, PAIRINGS))
    except (OSError, ValueError) as error:
        errors.append(f"{PAIRINGS}: {error}")
        return []
    issues = validate_instance(document, load_contract("pairings.schema.json"))
    errors.extend(f"{PAIRINGS}: {issue}" for issue in issues)
    return [] if issues else document["pairs"]


def load_blends(root: Path, errors: list[str] | None = None) -> dict[str, dict[str, Any]]:
    return _load_folder(root, BLENDS, "blend.schema.json", [] if errors is None else errors)


def _gift(cards: Cards, ref: str) -> dict[str, Any] | None:
    card_id, gift_id = ref.split(".", 1)
    for gift in cards.get(card_id, {}).get("gifts", []):
        if gift["id"] == gift_id:
            return gift
    return None


def _scene(cards: Cards, ref: str) -> dict[str, Any] | None:
    card_id, scene_id = ref.split(".", 1)
    for scene in cards.get(card_id, {}).get("scene_seeds", []):
        if scene["id"] == scene_id:
            return scene
    return None


def _card_of(ref: str) -> str:
    return ref.split(".", 1)[0]


def _pair_id(first: str, second: str) -> str:
    return "-and-".join(sorted((first, second)))


def _check_cards(root: Path, cards: Cards, pair_ids: set[str]) -> list[str]:
    errors = []
    for card_id, card in cards.items():
        where = CARDS / f"{card_id}.yaml"
        for field in ("gifts", "scene_seeds"):
            ids = [item["id"] for item in card[field]]
            if len(ids) != len(set(ids)):
                errors.append(f"{where}: {field} repeats an id")
        if "exemplar" in card:
            try:
                if not content_path(root, EXEMPLARS / f"{card['exemplar']}.yaml").is_file():
                    errors.append(f"{where}: unknown exemplar {card['exemplar']}")
            except ValueError as error:
                errors.append(f"{where}: {error}")
        for foil in card["foils"]:
            other = foil["id"]
            if other == card_id:
                errors.append(f"{where}: a card cannot be its own foil")
            elif other not in cards:
                errors.append(f"{where}: unknown foil {other}")
            else:
                if _pair_id(card_id, other) not in pair_ids:
                    errors.append(f"{where}: foil {other} has no entry in the pairing map")
                if card["review_status"] != FLAGGED and cards[other]["review_status"] == FLAGGED:
                    errors.append(f"{where}: foil {other} is still waiting for review")
    return errors


def _check_pairs(cards: Cards, pairs: list[dict[str, Any]]) -> list[str]:
    errors = []
    seen: set[str] = set()
    for pair in pairs:
        where = f"{PAIRINGS}: {pair['id']}"
        if pair["id"] in seen:
            errors.append(f"{where}: duplicate id")
        seen.add(pair["id"])
        for end in ("from", "to"):
            if _gift(cards, pair[end]) is None:
                errors.append(f"{where}: {end} points to an unknown gift {pair[end]}")
        first, second = _card_of(pair["from"]), _card_of(pair["to"])
        if first == second:
            errors.append(f"{where}: a pair needs two different characters")
        elif pair["id"] != _pair_id(first, second):
            errors.append(f"{where}: id should be {_pair_id(first, second)}")
    return errors


def _check_blends(root: Path, cards: Cards, pairs: list[dict[str, Any]], blends: dict[str, dict[str, Any]]) -> list[str]:
    errors = []
    edges = {(pair["kind"], pair["from"], pair["to"]) for pair in pairs}
    for blend_id, blend in blends.items():
        where = BLENDS / f"{blend_id}.yaml"
        try:
            if not content_path(root, BLENDS / f"{blend_id}.md").is_file():
                errors.append(f"{where}: the finished prompt {blend_id}.md is missing")
        except ValueError as error:
            errors.append(f"{where}: {error}")
        leads = [trait for trait in blend["traits"] if trait["role"] == "lead"]
        if len(leads) != 1:
            errors.append(f"{where}: a blend has exactly one lead trait, found {len(leads)}")
        chosen = [trait["gift"] for trait in blend["traits"] if "gift" in trait]
        gift_refs = [*chosen, blend["foil"]["gift"], *blend.get("warnings", [])]
        for ref in gift_refs:
            if _gift(cards, ref) is None:
                errors.append(f"{where}: unknown gift {ref}")
            elif cards[_card_of(ref)]["review_status"] == FLAGGED:
                errors.append(f"{where}: {ref} belongs to a card that is still waiting for review")
        for moment in blend.get("hard_moments", []):
            if _scene(cards, moment["scene"]) is None:
                errors.append(f"{where}: unknown scene {moment['scene']}")
        if len(leads) == 1 and "gift" in leads[0]:
            lead_ref = leads[0]["gift"]
            lead = _gift(cards, lead_ref)
            foil_ref = blend["foil"]["gift"]
            if lead is not None and blend["foil"]["checks"] != lead["shadow"]["name"]:
                errors.append(f"{where}: the foil must check the lead's shadow, {lead['shadow']['name']!r}")
            if ("checks", foil_ref, lead_ref) not in edges:
                errors.append(f"{where}: the pairing map has no entry where {foil_ref} checks {lead_ref}")
        for warning in blend.get("warnings", []):
            card = cards.get(_card_of(warning), {})
            if not card.get("cautionary") and not any(("warns", warning, ref) in edges for ref in chosen):
                errors.append(f"{where}: warning {warning} is not tied to a chosen trait in the pairing map")
    return errors


def check_characters(root: Path) -> list[str]:
    """Return every problem found in the cards, the pairing map and the blends."""
    root = root.resolve()
    errors: list[str] = []
    cards = load_cards(root, errors)
    pairs = load_pairs(root, errors)
    blends = load_blends(root, errors)
    errors.extend(_check_cards(root, cards, {pair["id"] for pair in pairs}))
    errors.extend(_check_pairs(cards, pairs))
    errors.extend(_check_blends(root, cards, pairs, blends))
    return errors


def _cell(text: str) -> str:
    return text.replace("|", "\\|").replace("\n", " ")


def _card_rows(cards: list[dict[str, Any]]) -> list[str]:
    rows = [
        "| Character | Known as | Archetype | Gifts, and the shadow each one casts | Natural foils |",
        "| --- | --- | --- | --- | --- |",
    ]
    for card in cards:
        name = f"[{card['name']}](../{CARDS.as_posix()}/{card['id']}.yaml)"
        if card.get("cautionary"):
            name += " (cautionary)"
        gifts = "<br>".join(f"{gift['quality']} / *{gift['shadow']['name']}*" for gift in card["gifts"])
        foils = ", ".join(foil["id"] for foil in card["foils"])
        rows.append(f"| {name} | {_cell(card['epithet'])} | {card['archetype']} | {_cell(gifts)} | {foils} |")
    return rows


def _ordered(cards: Cards) -> list[dict[str, Any]]:
    return sorted(cards.values(), key=lambda card: card["name"].removeprefix("The ").lower())


def _ready(cards: Cards) -> list[dict[str, Any]]:
    return [card for card in _ordered(cards) if card["review_status"] != FLAGGED]


def render_index(root: Path) -> str:
    """Render docs/corpus.md from the cards and the pairing map."""
    cards = load_cards(root)
    pairs = load_pairs(root)
    ready = _ready(cards)
    waiting = [card for card in _ordered(cards) if card["review_status"] == FLAGGED]
    counts = (
        f"{len(ready)} character cards are ready to blend, {len(waiting)} more are waiting for a cultural review, "
        f"and the pairing map holds {len(pairs)} pairs."
    )
    guides = (
        "The format is explained in [character-cards.md](character-cards.md), and how the cards are combined "
        "is explained in [blend.md](blend.md)."
    )
    waiting_note = (
        "These come from living religions or living oral traditions. They are drafted with care notes, "
        "and blend never suggests them until someone from or close to the tradition has read them."
    )
    pairing_note = (
        "Each pair has a reason and the working rule it settles into. "
        "A *checks* pair is a foil: the first gift answers the shadow of the second."
    )
    lines = [
        "# The corpus at a glance",
        "",
        "<!-- Generated by `python -m mythopraxis.characters`. Edit the cards, not this page. -->",
        "",
        counts,
        guides,
        "",
        "## Ready to blend",
        "",
        *_card_rows(ready),
        "",
        "## Waiting for review",
        "",
        waiting_note,
        "",
        *_card_rows(waiting),
        "",
        "## The pairing map",
        "",
        pairing_note,
    ]
    headings = {
        "checks": "Checks: the first answers the shadow of the second",
        "sharpens": "Sharpens: the two make each other stronger",
        "rivals": "Rivals: the same aim by opposite means",
        "warns": "Warns: the first is what the second becomes unchecked",
    }
    for kind in PAIR_KINDS:
        group = [pair for pair in pairs if pair["kind"] == kind]
        if not group:
            continue
        lines += ["", f"### {headings[kind]}", "", "| Pair | Tension | Settles as |", "| --- | --- | --- |"]
        for pair in group:
            lines.append(
                f"| `{pair['from']}` and `{pair['to']}` | {_cell(pair['tension'])} | {_cell(pair['settles_as'])} |"
            )
    return "\n".join(lines) + "\n"


SHELVES = {
    "household": "Widely known",
    "known": "Known to people who read",
    "specialist": "Less known: tell the story in the sentence that uses it",
    "original": "Written by Mythopraxis: tell the person the character is ours",
}


def _shelf(card: dict[str, Any]) -> str:
    return "original" if card["kind"] == "original" else card["familiarity"]


def render_casting_sheet(root: Path) -> str:
    """Render the skill's casting sheet: every gift with its shadow and the foils that check it."""
    cards = load_cards(root)
    pairs = load_pairs(root)
    ready = _ready(cards)
    held = sorted(card_id for card_id, card in cards.items() if card["review_status"] == FLAGGED)

    def usable(ref: str) -> bool:
        return cards[_card_of(ref)]["review_status"] != FLAGGED

    open_note = (
        "Open a card in `characters/` only for the characters you choose. "
        "The card has the story, the moment, the behaviours and the scenes."
    )
    warn_note = (
        "Cautionary characters. Their gifts are real, but the story is about the shadow. "
        "Use one as a warning (\"you are not Puss in Boots\") beside the gift it warns. Do not lead with one. "
        "Their scenes are still good for hard moments."
    )
    held_note = (
        "These cards come from living religions or living oral traditions and have not been reviewed. "
        "Never suggest them. If the person names one, read the card's `care` note to them first."
    )
    lines = [
        "# Casting sheet",
        "",
        "<!-- Generated by `python -m mythopraxis.characters cast`. Edit the cards, not this page. -->",
        "",
        "Every gift in the corpus on one page, so a cast can be chosen without opening every card.",
        "",
        "- **Gift line:** ready to use as written.",
        "- **Shadow:** how this gift fails when nothing checks it. It is also the name to give that failure in a review.",
        "- **Foil:** a gift that checks the shadow, with the rule the pair settles into. Reword the rule for the job.",
        "- **With:** a gift that strengthens this one. Good for a supporting trait.",
        "",
        open_note,
        "",
        "## Characters to lead or support",
        "",
        "Start at the top. A character the reader already knows needs less explaining.",
    ]
    leads = [card for card in ready if not card.get("cautionary")]
    section = None
    for card in sorted(leads, key=lambda card: list(SHELVES).index(_shelf(card))):
        if _shelf(card) != section:
            section = _shelf(card)
            lines += ["", f"### {SHELVES[section]}"]
        suits = "; ".join(card["agent_roles"]["suits"])
        lines += ["", f"#### {card['name']} (`{card['id']}`, {card['archetype']})", "", f"Suits: {suits}.", ""]
        for gift in card["gifts"]:
            ref = f"{card['id']}.{gift['id']}"
            lines.append(f"- `{ref}`: {gift['line']}.")
            lines.append(f"  - Shadow: **{gift['shadow']['name']}**. {gift['shadow']['in_practice']}")
            foils = [pair for pair in pairs if pair["kind"] == "checks" and pair["to"] == ref and usable(pair["from"])]
            for pair in foils:
                lines.append(f"  - Foil: `{pair['from']}`. {pair['settles_as']}")
            if not foils:
                lines.append("  - Foil: none in the map yet. Choose a gift whose line answers this shadow.")
            helpers = sorted(
                other
                for pair in pairs
                if pair["kind"] == "sharpens" and ref in (pair["from"], pair["to"])
                for other in (pair["from"], pair["to"])
                if other != ref and usable(other)
            )
            if helpers:
                lines.append("  - With: " + ", ".join(f"`{helper}`" for helper in helpers) + ".")
    lines += [
        "",
        "## Characters to warn with",
        "",
        warn_note,
    ]
    for card in ready:
        if not card.get("cautionary"):
            continue
        for gift in card["gifts"]:
            ref = f"{card['id']}.{gift['id']}"
            warned = sorted(pair["to"] for pair in pairs if pair["kind"] == "warns" and pair["from"] == ref)
            epithet = card["epithet"][0].lower() + card["epithet"][1:]
            shadow = f"Shadow: **{gift['shadow']['name']}**. {gift['shadow']['in_practice']}"
            lines += ["", f"- `{ref}`: {card['name']}, {epithet}. {shadow}"]
            if warned:
                lines.append("  - Warns: " + ", ".join(f"`{ref}`" for ref in warned if usable(ref)) + ".")
    lines += [
        "",
        "## Held for review",
        "",
        held_note,
        "",
        ", ".join(f"`{card_id}`" for card_id in held) + ".",
    ]
    return "\n".join(lines) + "\n"


def render_scene_index(root: Path) -> str:
    """Render the skill's scene index: every scene seed with the situation it is for."""
    intro = (
        "Every scene in the corpus with the situation it fits. Use it to choose the hard moments of a blend. "
        "Each scene is in its character's card under `scene_seeds`, with the choice it turns on."
    )
    lines = [
        "# Scene index",
        "",
        "<!-- Generated by `python -m mythopraxis.characters scenes`. Edit the cards, not this page. -->",
        "",
        intro,
        "",
        "| Scene | Use when |",
        "| --- | --- |",
    ]
    for card in _ready(load_cards(root)):
        for scene in card["scene_seeds"]:
            lines.append(f"| `{card['id']}.{scene['id']}` | {_cell(scene['use_when'])} |")
    return "\n".join(lines) + "\n"


PAGES = {"index": render_index, "cast": render_casting_sheet, "scenes": render_scene_index}

if __name__ == "__main__":
    page = sys.argv[1] if len(sys.argv) > 1 else "index"
    if page not in PAGES:
        raise SystemExit(f"unknown page {page!r}: choose one of {', '.join(PAGES)}")
    sys.stdout.write(PAGES[page](Path.cwd()))
