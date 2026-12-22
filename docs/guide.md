# The guide

The [README](../README.md) is the short version. This page has the rest: the words the project uses, what each part does and the questions people ask.

## How it works

Mythopraxis has a small vocabulary. You only need seven words.

| Word | What it means | Example |
|---|---|---|
| **Character** | A figure from myth, legend, folktale or literature, written up so an agent can borrow from it. | Odysseus |
| **Gift** | A quality shown in one moment of the story. The moment is what makes it useful. | the persistence of Odysseus on the long road home |
| **Shadow** | The same gift with nothing to check it. The story usually shows it too. | arriving alone: he gets home, and none of his crew does |
| **Foil** | A second character whose gift answers the first one's shadow. | Penelope's discernment decides who is worth persisting for |
| **Scene** | A short moment with a choice in it, kept for the hard part of the job. | tied to the mast, deciding in advance what to ignore |
| **Blend** | One agent identity: a job, up to three gifts, one foil, the shadows to watch, and the scenes to remember. | [a finished sales agent](../skills/mythopraxis/references/blends/sales-assistant.md) |
| **Cast** | Several blended agents that balance each other, for a team or a council. | a builder, a reviewer and a skeptic for one product decision |

Three ideas do most of the work.

**A trait is a quality in a moment.** "Persistence" is a word. "The persistence of Odysseus on the long road home" is a pattern with stakes, a mood and an ending. One character can give you several different things: Odysseus in the Cyclops's cave is resourcefulness, and Odysseus tied to the mast is foresight about his own weakness.

**Every gift has a shadow, and the foil answers it.** A strength with nothing to check it becomes a failure: persistence turns into pressure, discernment turns into testing that never ends. The shadow gives you a failure to watch for and test. The foil is chosen to answer it.

**Borrow the trait, not the costume.** A blended agent carries a character's gift. It does not pretend to be the character, talk in their voice to your users, or claim their authority. Your customer meets a good sales agent, not someone roleplaying a Greek king.

## Who it's for

- **Engineers building agents.** Write system prompts, agent files and design principles made for the moments when instructions collide, each with a named list of failures to watch for.
- **People who want more out of AI.** Turn a vague "I want it to be more like..." into a prompt with a clear character, one you can read, try and adjust.
- **Anyone who likes a good story.** If you can say "I want it to be brave like this, but careful like that", you can build an agent.

## Recast an agent you already run

Your support, sales or voice agent works until a customer pushes. Then two of its rules collide and it picks the wrong one. Paste in the prompt and one bad conversation, and Recast gives you back:

- **the collision:** the two lines that pull apart, and what settles them today
- **a new prompt,** ready to paste over the old one, with a short character that settles the clash and your own rules kept
- **harness rules:** the one check that software should make, so the hardest moment doesn't rest on the prompt alone
- **a replay:** the hard moment and a lookalike where the right answer is a quick yes, to run on both prompts

It works on plain text, so it doesn't matter which platform your agent runs on. [See three agents recast](../research/pilots/recast), with every reply from the first trial run.

## When your agent gets it wrong

An agent's first bad day is worth keeping. Bring the conversation, and Mythopraxis turns it into three things: a fix in the right place, a test that every later version has to pass, and a short chapter your team will remember by name.

```text
Use Mythopraxis to stop our support agent doing this again.

[paste the conversation, the prompt, and how the agent is run]
```

Sometimes the fix is a line in the prompt. If the prompt already says it, the fix belongs in the harness: a check in the loop, a permission or a better tool. In our first example, *The Second Yes*, an agent asked a customer to confirm something she had already confirmed. [See how a chapter is written](../skills/mythopraxis/references/chapters.md).

## Bring your own characters

The characters that ship with Mythopraxis come from myth, fiction and people who died long ago. Their stories are public domain, so anyone can build on them.

Your own prompts are yours. Name a coach you admired, a founder you study, or your favourite detective. The skill will find the gift, look for its shadow in what is known about them, and pick a foil the same way. It will still borrow the trait and leave the costume, and it will not put words in a real person's mouth. [Two finished examples](bring-your-own.md), built from Hokusai and Plato, are there to copy.

## What's in the box

| Part | What it is |
|---|---|
| [The skill](../skills/mythopraxis/SKILL.md) | Instructions any agent can follow to recast a prompt, blend, cast, rehearse a scene, review a prompt and learn from a failure. |
| [Character cards](corpus.md) | The corpus: 47 characters ready to blend, from Odysseus and Scheherazade to Sherlock Holmes and Sancho Panza. Each [card](character-cards.md) holds a character's story, wants, voice, gifts, shadows, scenes and foils, written in our own words from public-domain sources. |
| [Pairing map](../skills/mythopraxis/references/pairings.yaml) | Which characters balance which, why, and the working rule each pair settles into. |
| [Casting sheet](../skills/mythopraxis/references/casting-sheet.md) | Every gift on one page with its shadow and the foil that checks it, so an agent can choose a cast without opening every card. |
| [A worked review](../skills/mythopraxis/references/reviews/code-review-blend.md) | Review run on a real prompt: the ledger, the findings in order, and the smallest fix. |
| [Blend guide](blend.md) | How a blend is put together, with three finished agents to read: [sales](../skills/mythopraxis/references/blends/sales-assistant.md), [support](../skills/mythopraxis/references/blends/support-assistant.md) and [code review](../skills/mythopraxis/references/blends/code-reviewer.md). |
| [Six scenes](../skills/mythopraxis/references/exemplars) | Original short scenes for hard moments in support, requirements, debugging, code review, design critique and incident response. |
| [Source library](../skills/mythopraxis/references/corpus) | Notes on the traditions the scenes draw from, with sources and rights status. |

Coming next: more cards, and a hosted version that plugs into your tools so any agent you build can draw on the whole cast.

## Handled with care

Stories belong to people. The shipped corpus follows a few rules:

- **Our own words.** Cards retell stories. They never copy a translation or someone else's summary.
- **Public-domain sources,** cited with the edition and translator.
- **No living people** in the shipped cards.
- **Living traditions are reviewed first.** Characters from living religions or oral traditions are drafted but not suggested until someone with standing in that tradition has read them. Stories that belong to Indigenous peoples are not written up at all without the community's say.

Read [the provenance policy](../PROVENANCE.md) before contributing source material.

## Frequently asked questions

### Is this just persona prompting?

No. A persona tells the model to be someone. A blend gives it a few specific qualities, each tied to a moment, each paired with the character who keeps it in check, and it never asks the agent to pretend. Your users meet your agent, not a costume.

### Do I need to know the myths?

No. Every card tells the story in a few plain sentences, and the skill explains each gift in terms of what the agent will actually do.

### Does Mythopraxis claim that models have feelings?

No. It is about the behaviour you can observe. See the [research page](research.md).

### Why stories?

Because a story carries a whole pattern of judgment in a few words: what someone wants, what they are good at, how that goes wrong, and what they chose when it mattered. That is exactly what a list of rules leaves out.

## Repository map

```text
skills/mythopraxis/       The portable skill, scenes and source library
docs/                     Design notes and the research page
research/                 Evaluation harness, claims register and reading notes
assets/readme/            Original artwork and its generation provenance
tests/                    Contract, schema, plugin and asset tests
```
