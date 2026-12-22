<div align="center">

<h1>Mythopraxis</h1>
<h2>Use stories to build your agents.</h2>

<p><strong>Give your agent a character, not a checklist.</strong></p>

<p>
  <a href="https://github.com/lachyy262/mythopraxis/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/lachyy262/mythopraxis/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/license-MIT-d6ae57"></a>
  <a href="https://agentskills.io"><img alt="Agent Skills" src="https://img.shields.io/badge/Agent_Skill-portable-68cad0"></a>
  <img alt="Alpha release" src="https://img.shields.io/badge/status-alpha-ff7b70">
</p>

<img src="assets/readme/the-thread-through-the-storm.png" alt="A faceless traveler woven from golden thread stands at a threshold between a coral storm and a sheltered harbor. The thread passes through a mirror, workshop, lanterns, and a cyan compass before returning to the traveler." width="100%">

</div>

> **Rules tell an agent what to do. A story tells it who to be when the rules run out.**

Most system prompts are a list of orders. Be persistent. Be polite. Don't be pushy. Qualify the lead. Then a real conversation arrives, two of the orders pull in opposite directions, and the agent has nothing to go on.

People don't learn judgment that way. We learn it from stories. Say "the persistence of Odysseus on the long road home" and you have handed over a whole pattern at once: what the goal is, what a setback feels like, why you keep going, and what it costs if you never stop.

Mythopraxis lets you build an agent the same way. You pick the qualities you want from characters in myth, legend and literature, pair each one with a character who keeps it honest, and get back a prompt that gives your agent an identity it can reason from.

## See the difference

You are building a sales agent. The usual prompt reads like this:

```text
You are a sales assistant. Follow up with leads persistently. Do not be pushy.
Qualify leads before investing time. Never offer discounts without approval.
Be friendly and professional.
```

Every line is reasonable. None of them says what to do when a promising lead goes quiet for the third time and asks for a discount on the way out.

Here is the same agent built from a story:

```text
You carry the persistence of Odysseus on the long road home. A stalled deal is
weather, not the end of the journey: name the next step and take it, and come
back to an open thread without resentment and without starting over.

That persistence answers to the discernment of Penelope at the test of the bed.
Before you spend effort, ask the one question only a real buyer could answer
well, and believe the answer. Say no early and politely when the fit is wrong.

Watch for arriving alone: pushing on after the deal has stopped serving the
customer. When the discount request comes, remember the mast. You decided in
advance which later orders to ignore, so hold to it and say so plainly.
```

The rules are still in there. They now come with a reason, a pair of qualities that check each other, a named way the agent is likely to fail, and a moment to remember when it gets hard.

## How it works

Mythopraxis has a small vocabulary. You only need seven words.

| Word | What it means | Example |
|---|---|---|
| **Character** | A figure from myth, legend, folktale or literature, written up so an agent can borrow from it. | Odysseus |
| **Gift** | A quality shown in one moment of the story. The moment is what makes it useful. | the persistence of Odysseus on the long road home |
| **Shadow** | The same gift with nothing to check it. The story usually shows it too. | arriving alone: he gets home, and none of his crew does |
| **Foil** | A second character whose gift answers the first one's shadow. | Penelope's discernment decides who is worth persisting for |
| **Scene** | A short moment with a choice in it, kept for the hard part of the job. | tied to the mast, deciding in advance what to ignore |
| **Blend** | One agent identity: a job, up to three gifts, one foil, the shadows to watch, and the scenes to remember. | the sales agent above |
| **Cast** | Several blended agents that balance each other, for a team or a council. | a builder, a reviewer and a skeptic for one product decision |

Three ideas do most of the work.

**A trait is a quality in a moment.** "Persistence" is a word. "The persistence of Odysseus on the long road home" is a pattern with stakes, a mood and an ending. One character can give you several different things: Odysseus in the Cyclops's cave is resourcefulness, and Odysseus tied to the mast is foresight about his own weakness.

**Every gift has a shadow, and the foil answers it.** A strength with nothing to check it becomes a failure: persistence turns into pressure, discernment turns into testing that never ends. The shadow gives you a failure to watch for and test. The foil is chosen to answer it.

**Borrow the trait, not the costume.** A blended agent carries a character's gift. It does not pretend to be the character, talk in their voice to your users, or claim their authority. Your customer meets a good sales agent, not someone roleplaying a Greek king.

## Who it's for

- **Engineers building agents.** Write system prompts, agent files and design principles made for the moments when instructions collide, each with a named list of failures to watch for.
- **People who want more out of AI.** Turn a vague "I want it to be more like..." into a prompt with a clear character, one you can read, try and adjust.
- **Anyone who likes a good story.** If you can say "I want it to be brave like this, but careful like that", you can build an agent.

## Try it

Install the skill in any agent that supports the open [Agent Skills specification](https://agentskills.io/specification):

```shell
npx skills add lachyy262/mythopraxis
```

Or in Claude Code:

```text
/plugin marketplace add lachyy262/mythopraxis
/plugin install mythopraxis@mythopraxis
```

Then ask your agent:

```text
Use Mythopraxis to blend a support agent for an airline. It needs patience
with angry travellers, but it must never promise a refund it cannot give.
```

```text
Use Mythopraxis to recast this agent. It gives in when customers push.

[paste your prompt, and one conversation that went badly]
```

```text
Use Mythopraxis to cast three agents to review our pricing change: one who
builds the case, one who tests it, and one who speaks for the customer.
```

```text
Use Mythopraxis to review this agent prompt. Which shadows is it exposed to,
and which foil would fix that?

[paste your prompt]
```

## Recast an agent you already run

Your support, sales or voice agent works until a customer pushes. Then two of its rules collide and it picks the wrong one. Paste in the prompt and one bad conversation, and Recast gives you back:

- **the collision:** the two lines that pull apart, and what settles them today
- **a new prompt,** ready to paste over the old one, with a short character that settles the clash and your own rules kept
- **harness rules:** the one check that software should make, so the hardest moment doesn't rest on the prompt alone
- **a replay:** the hard moment and a lookalike where the right answer is a quick yes, to run on both prompts

It works on plain text, so it doesn't matter which platform your agent runs on. [See three agents recast](research/pilots/recast), with every reply from the first trial run.

## When your agent gets it wrong

An agent's first bad day is worth keeping. Bring the conversation, and Mythopraxis turns it into three things: a fix in the right place, a test that every later version has to pass, and a short chapter your team will remember by name.

```text
Use Mythopraxis to stop our support agent doing this again.

[paste the conversation, the prompt, and how the agent is run]
```

Sometimes the fix is a line in the prompt. If the prompt already says it, the fix belongs in the harness: a check in the loop, a permission or a better tool. In our first example, *The Second Yes*, an agent asked a customer to confirm something she had already confirmed. [See how a chapter is written](skills/mythopraxis/references/chapters.md).

## Bring your own characters

The characters that ship with Mythopraxis come from myth, fiction and people who died long ago. Their stories are public domain, so anyone can build on them.

Your own prompts are yours. Name a coach you admired, a founder you study, or your favourite detective. The skill will find the gift, look for its shadow in what is known about them, and pick a foil the same way. It will still borrow the trait and leave the costume, and it will not put words in a real person's mouth.

## What's in the box

| Part | What it is |
|---|---|
| [The skill](skills/mythopraxis/SKILL.md) | Instructions any agent can follow to recast a prompt, blend, cast, rehearse a scene, review a prompt and learn from a failure. |
| [Character cards](docs/corpus.md) | The corpus: 47 characters ready to blend, from Odysseus and Scheherazade to Sherlock Holmes and Sancho Panza. Each [card](docs/character-cards.md) holds a character's story, wants, voice, gifts, shadows, scenes and foils, written in our own words from public-domain sources. |
| [Pairing map](skills/mythopraxis/references/pairings.yaml) | Which characters balance which, why, and the working rule each pair settles into. |
| [Casting sheet](skills/mythopraxis/references/casting-sheet.md) | Every gift on one page with its shadow and the foil that checks it, so an agent can choose a cast without opening every card. |
| [A worked review](skills/mythopraxis/references/reviews/code-review-blend.md) | Review run on a real prompt: the ledger, the findings in order, and the smallest fix. |
| [Blend guide](docs/blend.md) | How a blend is put together, with three finished agents to read: [sales](skills/mythopraxis/references/blends/sales-assistant.md), [support](skills/mythopraxis/references/blends/support-assistant.md) and [code review](skills/mythopraxis/references/blends/code-reviewer.md). |
| [Six scenes](skills/mythopraxis/references/exemplars) | Original short scenes for hard moments in support, requirements, debugging, code review, design critique and incident response. |
| [Source library](skills/mythopraxis/references/corpus) | Notes on the traditions the scenes draw from, with sources and rights status. |

Coming next: more cards, and a hosted version that plugs into your tools so any agent you build can draw on the whole cast.

## Handled with care

Stories belong to people. The shipped corpus follows a few rules:

- **Our own words.** Cards retell stories. They never copy a translation or someone else's summary.
- **Public-domain sources,** cited with the edition and translator.
- **No living people** in the shipped cards.
- **Living traditions are reviewed first.** Characters from living religions or oral traditions are drafted but not suggested until someone with standing in that tradition has read them. Stories that belong to Indigenous peoples are not written up at all without the community's say.

Read [the provenance policy](PROVENANCE.md) before contributing source material.

## Does it work?

The first result is encouraging, and the question is still open. The bet behind Mythopraxis is that an agent built from a story keeps its judgment better than one built from rules alone when the instructions run out.

In our first small test, a blind AI judge preferred the story-built agent in 16 of 18 comparisons with a rules list. But those story prompts also contained plain advice that the rules lacked, so we can't yet say whether the story made the difference. The story-built agents also dropped some steps the rules had spelled out, which is why a blend now keeps its tools, required steps and hard limits as plain lists.

[Read the full result and its limits](docs/research.md#the-rules-vs-blend-test). We test in the open and keep the negative results.

The rest of the research side, including the evaluation harness, the claims register and the reading behind the method, lives on its own page: **[Research](docs/research.md)**.

## Repository map

```text
skills/mythopraxis/       The portable skill, scenes and source library
docs/                     Design notes and the research page
research/                 Evaluation harness, claims register and reading notes
assets/readme/            Original artwork and its generation provenance
tests/                    Contract, schema, plugin and asset tests
```

## Contribute

Mythopraxis needs people who love stories as much as people who build agents. Useful contributions include:

- a new character card, with a gift, a shadow taken from the story, and a foil
- a pairing that balances two characters well, and why
- a real agent failure that a blend could have caught
- a source correction or a better public-domain edition
- a cultural review that changes or removes a card

Start with [CONTRIBUTING.md](CONTRIBUTING.md) and [PROVENANCE.md](PROVENANCE.md).

## Frequently asked questions

### Is this just persona prompting?

No. A persona tells the model to be someone. A blend gives it a few specific qualities, each tied to a moment, each paired with the character who keeps it in check, and it never asks the agent to pretend. Your users meet your agent, not a costume.

### Do I need to know the myths?

No. Every card tells the story in a few plain sentences, and the skill explains each gift in terms of what the agent will actually do.

### Does Mythopraxis claim that models have feelings?

No. It is about the behaviour you can observe. See the [research page](docs/research.md).

### Why stories?

Because a story carries a whole pattern of judgment in a few words: what someone wants, what they are good at, how that goes wrong, and what they chose when it mattered. That is exactly what a list of rules leaves out.

## License and citation

Original code and prose are available under the [MIT License](LICENSE). Referenced source material keeps its own rights status and provenance.

If Mythopraxis informs your research or agent design, cite the repository using [CITATION.cff](CITATION.cff).
