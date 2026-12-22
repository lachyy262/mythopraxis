# Character cards

A character card is one figure from myth, legend, folktale, literature or history, written so that an agent can borrow from it. The cards are the corpus. [`blend`](blend.md) composes them into an agent's identity, and the [pairing map](../skills/mythopraxis/references/pairings.yaml) records which characters balance which.

Cards live in [`skills/mythopraxis/references/characters/`](../skills/mythopraxis/references/characters), one YAML file per character. The schema is [`character-card.schema.json`](../research/harness/mythopraxis/schemas/character-card.schema.json). [`odysseus.yaml`](../skills/mythopraxis/references/characters/odysseus.yaml) and [`penelope.yaml`](../skills/mythopraxis/references/characters/penelope.yaml) are the reference pair to copy from.

## The idea behind the format

A rule list tells an agent what to do. A story tells it who to be when the rules run out. For that to work, a card has to hold the four things a story carries that a rule list struggles to spell out.

| A story carries | The card field that holds it |
|---|---|
| What the character is after | `wants` |
| How the character sounds | `voice` |
| What the character is good at, shown in a moment | `gifts` |
| How that strength goes wrong under pressure | each gift's `shadow` |

Three choices in the format do most of the work.

**A trait is a quality in a moment.** "Persistence" is a word. "The persistence of Odysseus on the long road home" is a pattern with stakes, a mood and an ending. So a card does not list adjectives. It lists gifts, and every gift names the moment in the story that carries it. One character can hold several: Odysseus on the road home, Odysseus in the Cyclops's cave and Odysseus tied to the mast are three different things to borrow.

**Every gift has its own shadow.** The shadow is the same strength with nothing to check it, and the story usually shows it too: Odysseus gets home, and none of his crew does. A shadow is the most useful line on the card, because it names a failure to try the agent on. The foil is chosen to answer it.

**Scenes are for the hard moment.** A scene seed is a short moment with a choice in it. Blend turns scene seeds into "when this happens, remember that" lines, so the story is there when the agent needs judgment and absent otherwise.

## Fields

| Field | What goes in it |
|---|---|
| `id` | Lowercase slug, the same as the file name. |
| `name` | The name people know the character by. |
| `epithet` | Up to 60 characters. The character in one phrase: "The one who gets home". |
| `kind` | `myth`, `legend`, `folktale`, `fable`, `literature`, `history` or `original`. |
| `tradition` | Where the story comes from, named specifically: "Greek epic", "Finnish epic (Kalevala)". |
| `archetype` | The part this character plays in a cast. One label from the list below. |
| `familiarity` | `household`, `known` or `specialist`. How likely a reader, or a model, is to know the story from the name alone. |
| `cautionary` | Optional. `true` when the character is mainly useful as a warning. Blend will not suggest it as a lead trait. |
| `story` | Two to four sentences in our own words. Enough that someone who has never heard of the character could use the card. |
| `wants` | One sentence. The motive. |
| `voice` | One to three short sentences on how the character sounds, including something it would never do. |
| `gifts` | One to three. See below. |
| `scene_seeds` | One to three. See below. |
| `agent_roles` | `suits`: jobs this character helps with. `avoid`: jobs where it does harm. |
| `foils` | The characters that best balance this one, each with one line of why. Every foil listed must also have an entry in the pairing map. |
| `sources` | Citations: title, creator and translator, URL, rights status. Public-domain editions only. |
| `rights_status` | Rights in the card's own wording. Always `original` for cards we write. |
| `review_status` | `cleared`, `needs-context-review`, `reviewed` or `excluded`. See "Care" below. |
| `care` | A note on how to use the card respectfully. Required for `history` cards and for anything marked `needs-context-review`. |
| `exemplar` | Optional. The id of a rehearsal story in `references/exemplars/` that this card was converted from. |

### A gift

```yaml
- id: persistence
  quality: persistence
  moment: on the long road home, where no storm, detour or closed door was ever the end of the journey
  line: the persistence of Odysseus on the long road home
  in_practice:
    - After a setback, names the next leg and takes it.
    - Keeps the real destination in view, and notices when a pleasant stop has gone on too long.
  shadow:
    name: arriving alone
    moment: He reaches Ithaca, and not one of the men who sailed with him does.
    in_practice: Keeps pushing after the goal has stopped serving the people it was for.
```

- `quality` is the plain word for the trait.
- `moment` is where in the story it shows. It should read naturally after the character's name.
- `line` is the finished phrase a blend drops into a prompt: "the *quality* of *name* *moment*". Keep it under about twelve words.
- `in_practice` is two to four things you could watch an agent do. No adjectives, only behaviour.
- `shadow.name` is a short handle for the failure. `shadow.moment` is where the story shows it. `shadow.in_practice` is what it looks like in an agent.

Other cards and the pairing map refer to a gift as `card-id.gift-id`, for example `odysseus.persistence`.

### A scene seed

```yaml
- id: the-mast
  scene: The island is still out of sight, but you know the song is coming and you know you will want to steer toward it.
  choice: Bind the decision now. Tell the crew in plain words which of your later orders to ignore.
  use_when: A tempting shortcut can be predicted in advance, such as a discount to close the deal.
```

Write the `scene` in the second person and the present tense, so it can be used for rehearsal as it stands. The `choice` is what the agent should do. Sometimes that is what the character did, and sometimes, as with Don Quixote and the windmills, it is what they should have done. `use_when` names the real working situation the scene is for.

### Archetypes

The archetype is a casting label: the part a character tends to play when you put several in a team. It is a working shorthand for choosing a balanced cast, not a claim about psychology and not a claim that traditions are interchangeable.

| Label | The part it plays |
|---|---|
| `wayfinder` | Gets somewhere that is hard to reach. |
| `maker` | Builds the thing. |
| `guardian` | Watches and protects. |
| `messenger` | Carries meaning across a boundary. |
| `seer` | Sees what is coming. |
| `truth-teller` | Says what the room will not. |
| `trickster` | Finds the sideways way through. |
| `counselor` | Advises and teaches. |
| `questioner` | Finds out. |
| `companion` | Stays beside someone and makes their work possible. |
| `sovereign` | Leads, convenes and answers for the whole. |
| `keeper` | Tends, records and holds things in trust. |
| `dreamer` | Sees what could be. |
| `storyteller` | Changes minds by telling. |
| `examiner` | Tests whether the work or the person is ready. |
| `judge` | Weighs and decides. |
| `champion` | Takes on the task on someone else's behalf. |

## Writing rules

1. **Our own words, always.** Retell; never copy a translation or a modern summary. Ideas, plots and characters are free to use. Someone else's sentences are not.
2. **Public-domain sources only.** Cite the edition you checked, with its translator. In the United States that currently means published before 1931.
3. **No TV Tropes.** Its licence forbids commercial use. Do not consult it, paraphrase it or borrow its trope names.
4. **No living people.** The shipped corpus holds myth, fiction and the long dead. Users may name anyone they like in their own blends; see [blend](blend.md#bring-your-own-character).
5. **Take the shadow from the story.** Do not invent a flaw. If the story does not show the gift going wrong, find the nearest moment that does, or choose a different gift.
6. **Behaviour, not praise.** `in_practice` lines describe what an agent does. "Is wise" is not a behaviour. "Asks the one question that would change the decision" is.
7. **Real events in the story, instructions in the practice.** A `story`, `moment` or `line` gets retold as something that happened, so each must be a scene you can point to in the source. Watch for "every", "never" and motives the text does not give. An `in_practice` line is for the agent, so write it so that nobody could mistake it for a scene. "Asks the plain question the person was afraid to ask" was retold as something Dr Watson did in the stories, and we had made it up.
8. **Keep the unflattering parts.** A character with no real shadow is a mascot. The cards work because Odysseus loses his crew and Holmes shows off.
9. **Be specific about the tradition.** "Greek epic", not "ancient wisdom". Name the text.

## Care

Some stories are not ours to hand out as agent parts. The `review_status` field decides what blend is allowed to do with a card.

| Status | Meaning | What blend does |
|---|---|---|
| `cleared` | From literature, or from a tradition with no continuous living religious practice and no community that holds authority over the telling. | Suggests it freely. |
| `needs-context-review` | Drawn from a living religion or a living oral tradition. Drafted, but not yet read by someone with standing in that tradition. | Never suggests it. Uses it only when the user asks for it by name, and shows the card's `care` note. |
| `reviewed` | Was `needs-context-review` and has been read and accepted by a suitable reviewer. | Suggests it, and still shows the `care` note. |
| `excluded` | Decided against. Kept so the decision is on record. | Refuses it. |

Where the line sits in this first corpus:

- **Cleared:** Greek, Roman, Mesopotamian and ancient Egyptian myth, the Norse and Finnish literary sources, Arthurian romance, European fables and fairy tales, the *Arabian Nights*, and public-domain novels and plays. Modern revivals of some of these religions exist, so cards draw on the literary sources only and include no ritual material.
- **Needs review:** anything from Hindu, Buddhist, Jewish, Christian, Islamic, Daoist or Chinese folk-religious tradition, and living oral traditions such as the Akan and Caribbean Anansi stories. Four such cards are drafted in this corpus and marked.
- **Not drafted at all:** stories that belong to Indigenous peoples, including Aboriginal and Torres Strait Islander, Māori, Pacific and Native American traditions. These need the community's own say before anything is written, not a review afterwards.

Historical figures get a `care` note as well. A card may borrow a documented or legendary act (Cincinnatus handing back power) but must not put words in a real person's mouth, and a blend never asks an agent to speak as that person.

One rule holds for every card whatever its status: **borrow the trait, not the costume.** A blended agent carries a character's gift. It does not pretend to be the character, speak in the character's voice to users, or claim the character's authority.

## Adding a card

1. Check the story is public domain and find an edition you can cite.
2. Copy `odysseus.yaml` and rewrite every field.
3. Pick foils from the existing cards and add each pairing to `pairings.yaml`, with the reason and the rule the pair settles into. Unless the card is cautionary, at least one pairing must be a `checks` entry aimed at one of its gifts, so that the card can lead a blend.
4. Rebuild the three generated pages. The commands are at the top of `research/harness/mythopraxis/characters.py`.
5. Run `pytest tests/test_character_corpus.py`.
