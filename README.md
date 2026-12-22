<p align="center">
  <picture>
    <source media="(max-width: 600px)" srcset="assets/readme/hero-phone.svg">
    <img src="assets/readme/hero.svg" width="100%" alt="Mythopraxis. Give your agent character. A sales agent's prompt, a sheet of checkbox rules, runs along on legs in winged sandals. Two postage stamps are stuck to it: Odysseus, who keeps going, and Penelope, who checks it's real.">
  </picture>
</p>

<h1 align="center">Use stories to build your agents.</h1>

<p align="center">
  Mythopraxis turns myths and stories into working personas for AI agents.<br>
  Your rules stay. When two of them collide, your agent has a character to go by.
</p>

<p align="center">
  <a href="https://github.com/lachyy262/mythopraxis/actions/workflows/ci.yml"><img alt="CI status" src="https://github.com/lachyy262/mythopraxis/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="Free under the MIT License" src="https://img.shields.io/badge/free-MIT-2F4BFF"></a>
  <a href="CHANGELOG.md"><img alt="Alpha release" src="https://img.shields.io/badge/release-alpha-FF4A1C"></a>
</p>

```shell
npx skills add lachyy262/mythopraxis
```

That's the whole install, for Claude Code, Codex, Cursor and dozens more. Now hand your agent a problem:

```text
Use Mythopraxis to fix this agent.
It gives in when customers push.

[paste your prompt, and one
conversation that went badly]
```

You get back a new prompt, ready to paste, with your own rules still in it.

## One call, two prompts

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/call-phone.svg">
  <img src="assets/readme/call.svg" width="100%" alt="Luis's water heater has burst, and the water is near the outlets. The plumber's phone agent has just asked for his full name. He says: Do I really need to do all this, it's coming in fast! Old prompt: I understand, Luis, and we'll move quickly. If it's safe to do so, switch off the water heater's breaker at your panel, shut off its water supply valve, and keep clear of the water near the outlets. What's the address where the flooding is? New prompt: No, Luis, you don't need to do all that right now... Stay out of the water and away from the outlets. If you can reach the main shut-off valve without going near the water or anything electrical, turn it off now. Then it puts Luis through to the on-call plumber.">
</picture>
</p>

The old prompt said to transfer emergencies. It also said to collect every detail first. Nothing said which one wins.

The new one borrows from two characters. The Harbor Keeper, one of our own, brings ships in while the storm is still rising. Daedalus told his son the safe height before they flew. So the new prompt says to act first when harm is happening now, and spells out what counts.

<sub>The plumber is made up. The replies are real: same model, one try each. [Read both prompts and every reply](research/pilots/recast).</sub>

## How it works

<p>
<picture>
  <source media="(max-width: 600px)" srcset="assets/readme/pair-phone.svg">
  <img src="assets/readme/pair.svg" width="100%" alt="Borrow a strength: ten years of storms, and Odysseus still got home. Add a check: a stranger said he was her husband, and Penelope set a test only the real one could pass. Say who wins: one line in the prompt settles it when the two pull apart. When they disagree, Penelope wins.">
</picture>
</p>

For a sales agent, that turns into this:

```text
You have the persistence of Odysseus, who spent ten years getting home. When a
deal stalls, name the next step and take it.

Penelope keeps that in check. When a stranger claimed to be her husband, she
set one test only the real man could pass. Before you chase a deal, ask the one
question only a real buyer could answer.

When the two pull apart, Penelope wins.
```

Your tools, facts and hard limits stay underneath as plain lists. **Borrow the trait, not the costume.** Your customers meet a good sales agent, not someone playing a Greek king.

## Meet the cast

47 characters, ready to work. Each has a strength, the way that strength goes wrong, and who keeps it in check. Pick a stamp to read the card.

<p align="center">
  <a href="skills/mythopraxis/references/characters/odysseus.yaml"><img src="assets/readme/cast/odysseus.svg" width="160" alt="Odysseus keeps going"></a>
  <a href="skills/mythopraxis/references/characters/penelope.yaml"><img src="assets/readme/cast/penelope.svg" width="160" alt="Penelope checks it's real"></a>
  <a href="skills/mythopraxis/references/characters/sherlock-holmes.yaml"><img src="assets/readme/cast/sherlock-holmes.svg" width="160" alt="Sherlock Holmes spots the detail"></a>
  <a href="skills/mythopraxis/references/characters/scheherazade.yaml"><img src="assets/readme/cast/scheherazade.svg" width="160" alt="Scheherazade holds attention"></a>
  <a href="skills/mythopraxis/references/characters/athena.yaml"><img src="assets/readme/cast/athena.svg" width="160" alt="Athena plans first"></a>
  <a href="skills/mythopraxis/references/characters/baba-yaga.yaml"><img src="assets/readme/cast/baba-yaga.svg" width="160" alt="Baba Yaga tests you fairly"></a>
  <a href="skills/mythopraxis/references/characters/cassandra.yaml"><img src="assets/readme/cast/cassandra.svg" width="160" alt="Cassandra sees it coming"></a>
  <a href="skills/mythopraxis/references/characters/sancho-panza.yaml"><img src="assets/readme/cast/sancho-panza.svg" width="160" alt="Sancho Panza says it plainly"></a>
  <a href="skills/mythopraxis/references/characters/ariadne.yaml"><img src="assets/readme/cast/ariadne.svg" width="160" alt="Ariadne plans the way back"></a>
  <a href="skills/mythopraxis/references/characters/arthur.yaml"><img src="assets/readme/cast/arthur.svg" width="160" alt="King Arthur hears everyone"></a>
  <a href="skills/mythopraxis/references/characters/daedalus.yaml"><img src="assets/readme/cast/daedalus.svg" width="160" alt="Daedalus knows the limits"></a>
  <a href="skills/mythopraxis/references/characters/hermes.yaml"><img src="assets/readme/cast/hermes.svg" width="160" alt="Hermes gets it across"></a>
</p>

[See all 47](docs/corpus.md), or bring your own: a coach you admired, a founder you study, your favourite detective.

## Four things to ask for

| To | Say |
|---|---|
| **Fix** an agent you already run | Use Mythopraxis to fix this agent. It gives in when customers push. |
| **Build** a new one | Use Mythopraxis to build a support agent for an airline. It must never promise a refund it can't give. |
| **Cast** a team that disagrees well | Use Mythopraxis to cast three agents to review our pricing: one builds the case, one tests it, one speaks for the customer. |
| **Stop** a mistake coming back | Use Mythopraxis to stop our support agent doing this again. Here's the conversation. |

[The longer tour](docs/guide.md) shows what each one gives you.

## The receipts

<img src="assets/readme/cast/thoth.svg" width="130" align="right" alt="Thoth writes it down">

Thoth was the Egyptian scribe who wrote down what the scales showed, whoever was being weighed. In that spirit:

- **16 of 18.** In our first small test, a blind AI judge preferred the story-built agent to one built from a list of rules. Those prompts also held plain advice that the rules lacked, so [we can't credit the story yet](docs/research.md#the-rules-vs-blend-test).
- **48 of 52.** Across three test agents we fixed, that's how many lines of the original prompts [stayed word for word](research/pilots/recast).
- **9 of 19.** That's how often our skill beat the same model working without it, in [the latest full run](https://github.com/lachyy262/mythopraxis/actions/runs/51164694981). Call it a coin flip. The first run won [8 of 20](research/evals/golden/baseline) and lost mostly on long answers full of our own jargon, so we rewrote how it answers. The jargon is gone. Now for the wins.

We test in the open and [keep the misses](docs/research.md).

## Send us a story

Know a character an agent should learn from, or an agent that failed in an interesting way? [Start here](CONTRIBUTING.md). Our cards retell public stories in our own words, never feature living people, and [treat living traditions with care](PROVENANCE.md).

[Guide](docs/guide.md) · [Research](docs/research.md) · [Changelog](CHANGELOG.md) · [Security](SECURITY.md) · [Cite us](CITATION.cff) · [MIT License](LICENSE)
