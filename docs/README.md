# The guide

The [front page](../README.md) shows what Mythopraxis does. This page is for when you want to know how, and where everything is.

## Install in Claude Code

```text
/plugin marketplace add lachyy262/mythopraxis
/plugin install mythopraxis@mythopraxis
```

For any other agent that supports the open [Agent Skills specification](https://agentskills.io/specification), use `npx skills add lachyy262/mythopraxis`.

## Why stories

Most system prompts are a list of orders. Be persistent. Don't be pushy. Qualify the lead. Then a real conversation arrives, two of the orders pull in opposite directions, and the agent has nothing to go on.

People don't learn judgment from lists. We learn it from stories. Say "the persistence of Odysseus on the long road home" and you have handed over a whole pattern at once: what the goal is, what a setback feels like, why you keep going, and what it costs if you never stop.

Three ideas do most of the work.

**A trait is a quality in a moment.** "Persistence" is a word. "The persistence of Odysseus on the long road home" is a pattern with stakes, a mood and an ending. One character can give you several different things: Odysseus in the Cyclops's cave is resourceful, and Odysseus tied to the mast is guarding against his own weakness.

**Every strength goes wrong when nothing checks it, and a second character does the checking.** Persistence turns into pressure. Careful testing turns into testing that never ends. Naming the failure gives you something to watch for and test, and the second character is chosen to answer it.

**Borrow the trait, not the costume.** The agent carries a character's quality. It does not pretend to be the character, talk in their voice to your users, or claim their authority.

## The words we use

You don't need these to use the skill. You will meet them in the character cards and the design notes.

| Word | What it means | Example |
|---|---|---|
| **Character** | A figure from myth, legend, folktale or literature, written up so an agent can borrow from it. | Odysseus |
| **Gift** | A quality shown in one moment of the story. On the front page, the drive. | the persistence of Odysseus on the long road home |
| **Shadow** | The same gift with nothing to check it. On the front page, the alarm. | arriving alone: he gets home, and none of his crew does |
| **Foil** | A second character whose gift answers the first one's shadow. On the front page, the check. | Penelope decides who is worth persisting for |
| **Scene** | A short moment with a choice in it, kept for the hard part of the job. | tied to the mast, deciding in advance what to ignore |
| **Blend** | One agent's identity: a job, up to three gifts, one foil, the shadows to watch, and the scenes to remember. | the sales agent on the front page |
| **Cast** | Several blended agents that balance each other, for a team or a council. | a builder, a reviewer and a skeptic for one product decision |

## What you can ask for

**Recast an agent you already run.** Paste in the prompt and one bad conversation. You get back the two lines that pull apart and what settles them today, a new prompt with your own rules kept, up to three checks for software to make, and a hard moment with a lookalike to run on both prompts. It works on plain text, so it doesn't matter which platform your agent runs on. [See three agents recast](../research/pilots/recast), with every reply from the first trial run.

**Build a new one.** Say what the agent is for and what it must never do. [Blend](blend.md) explains how the parts are chosen, with three finished agents to read: [sales](../skills/mythopraxis/references/blends/sales-assistant.md), [support](../skills/mythopraxis/references/blends/support-assistant.md) and [code review](../skills/mythopraxis/references/blends/code-reviewer.md).

**Cast a team.** Several agents whose strengths and weak spots contrast, with a rule for who can stop the work.

**Review a prompt.** What it covers, what it leaves open, and the smallest fix. [A worked review](../skills/mythopraxis/references/reviews/code-review-blend.md) shows one on a real prompt.

**Learn from a failure.** Bring the conversation, the prompt and how the agent is run. You get a fix in the right place, a test that every later version has to pass, and a short chapter your team will remember by name. If the prompt already says the right thing, the fix belongs in the software around it: a check, a permission or a better tool. [See how a chapter is written](../skills/mythopraxis/references/chapters.md).

## Bring your own characters

The characters that ship with Mythopraxis come from myth, fiction and people who died long ago. Their stories are public domain, so anyone can build on them.

Your own prompts are yours. Name a coach you admired, a founder you study, or your favourite detective. The skill will find the quality, look for how it goes wrong in what is known about them, and pick a second character the same way. It will not put words in a real person's mouth.

## What is in the box

| Part | What it is |
|---|---|
| [The skill](../skills/mythopraxis/SKILL.md) | The instructions any agent can follow. |
| [Character cards](corpus.md) | 47 characters ready to use. Each [card](character-cards.md) holds a story, wants, voice, gifts, shadows, scenes and foils, written in our own words from public-domain sources. |
| [Pairing map](../skills/mythopraxis/references/pairings.yaml) | Which characters balance which, why, and the working rule each pair settles into. |
| [Casting sheet](../skills/mythopraxis/references/casting-sheet.md) | Every gift on one page with its shadow and the foil that checks it. |
| [Six scenes](../skills/mythopraxis/references/exemplars) | Original short scenes for hard moments in support, requirements, debugging, code review, design critique and incident response. |
| [Source library](../skills/mythopraxis/references/corpus) | Notes on the traditions the scenes draw from, with sources and rights status. |
| [Research](research.md) | What we have tested, what we claim, and what we don't. |

```text
skills/mythopraxis/       The portable skill, scenes and source library
docs/                     This guide, design notes and the research page
research/                 Evaluation harness, claims register and reading notes
assets/readme/            Original artwork and how it was made
tests/                    Contract, schema, plugin and asset tests
```

## Handled with care

Stories belong to people. The shipped characters follow a few rules:

- **Our own words.** Cards retell stories. They never copy a translation or someone else's summary.
- **Public-domain sources,** cited with the edition and translator.
- **No living people** in the shipped cards.
- **Living traditions are reviewed first.** Characters from living religions or oral traditions are drafted but not suggested until someone with standing in that tradition has read them. Stories that belong to Indigenous peoples are not written up at all without the community's say.

Read [the provenance policy](../PROVENANCE.md) before contributing source material.

## Common questions

### Is this just persona prompting?

No. A persona tells the model to be someone. Mythopraxis gives it a few specific qualities, each tied to a moment, each paired with the character who keeps it in check, and it never asks the agent to pretend.

### Do I need to know the myths?

No. Every card tells the story in a few plain sentences, and the skill explains each quality in terms of what the agent will actually do.

### Does Mythopraxis claim that models have feelings?

No. It is about the behaviour you can observe. See the [research page](research.md).

## Contribute

- a new character card, with a gift, a shadow taken from the story, and a foil
- a pairing that balances two characters well, and why
- a real agent failure that a second character could have caught
- a source correction or a better public-domain edition
- a cultural review that changes or removes a card

Start with [CONTRIBUTING.md](../CONTRIBUTING.md) and [PROVENANCE.md](../PROVENANCE.md).
