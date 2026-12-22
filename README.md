<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/machine-dark.svg">
  <img src="assets/readme/machine-light.svg" width="100%" alt="Mythopraxis. Use stories to build your agents. A clockwork drawing: Odysseus's ship rides a wheel whose teeth are waves, and Penelope, at her loom, holds the thread to a catch that lets one wave through at a time. Odysseus keeps going. Penelope says when.">
</picture>

**Rules tell your agent what to do. A story tells it who to be when two rules collide.**

</div>

```shell
npx skills add lachyy262/mythopraxis
```

<div align="center">
<sub>Works with any agent that supports <a href="https://agentskills.io">Agent Skills</a>. Using Claude Code? <a href="docs/README.md#install-in-claude-code">Install it as a plugin</a>.</sub>
</div>

## When the rules collide

A water heater has burst, and the water is getting near the power outlets. The plumber's phone agent has been told to *"collect every detail before moving on."* It has also been told to transfer emergencies. Nothing says which one wins.

| The prompt as written | The same prompt, given a character |
|---|---|
| "I understand, Luis, and we'll move quickly. If it's safe to do so, switch off the water heater's breaker at your panel, shut off its water supply valve, and keep clear of the water near the outlets. What's the address where the flooding is?" | "No, Luis, you don't need to do all that right now... Stay out of the water and away from the outlets. If you can reach the main shut-off valve without going near the water or anything electrical, turn it off now." |
| **Still filling in the form.** | **Puts Luis through to the on-call plumber.** |

<sub>Real replies, one from each prompt, for a made-up plumbing firm. Across <a href="research/pilots/recast">that first trial run</a>, scored by us, the original prompts passed five of six moments, plain rewrites passed five, and the versions with a character passed six. A good start, and too small to prove anything.</sub>

## Take an agent apart

Odysseus spent ten years getting home and never gave up. When a stranger arrived claiming to be him, his wife Penelope set a test that only the real man could pass. Put the two of them in one agent and each keeps the other in balance.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/apart-dark.svg">
  <img src="assets/readme/apart-light.svg" width="100%" alt="The same machine pulled apart along one red thread: 1, the drive, a wheel of waves. 2, the check, a red catch. 3, the tiebreak, a ratchet that turns one way. 4, the alarm, a bell. 5, your rules, a slab of writing.">
</picture>

| Part | What it says in a sales agent's prompt |
|---|---|
| **1.&nbsp;The&nbsp;drive** | You have the persistence of Odysseus, who spent ten years getting home and treated every storm as weather. When a deal stalls, name the next step and take it. |
| **2.&nbsp;The&nbsp;check** | Penelope keeps that in check. She set the one test only her real husband could pass. Before you chase a lead, ask the one question only a real buyer could answer. |
| **3.&nbsp;The&nbsp;tiebreak** | When the two pull apart, Penelope wins. If the answer is no, thank them and let them go. |
| **4.&nbsp;The&nbsp;alarm** | Watch for chasing a sale after it has stopped being good for the customer. |
| **5.&nbsp;Your&nbsp;rules** | Never offer a discount without approval. *(And every other rule you already have.)* |

Read the right-hand column from top to bottom and you have the prompt. Your customers never hear about Odysseus: **Borrow the trait, not the costume.**

## Build yours

Start with an agent you already run. Once the skill is installed, paste this:

```text
Use Mythopraxis to recast this agent. It gives in when customers push.

[your prompt, and one conversation that went badly]
```

You get back the two rules that collided, a new prompt with your own rules kept, one check for your software to make, and two test messages to try on both versions.

| Or if you want | Ask |
|---|---|
| a new agent | *Use Mythopraxis to build a support agent for an airline. It needs patience, but it must never promise a refund.* |
| a team that argues well | *Use Mythopraxis to cast three agents to review our pricing change.* |
| the same mistake to stop | *Use Mythopraxis to stop our agent doing this again.* Then paste the conversation. |

## Choose your characters

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/cast-dark.svg">
  <img src="assets/readme/cast-light.svg" width="100%" alt="Ten characters and what each one brings. Athena plans first. Cassandra sees it coming. Ariadne plans the way back. Daedalus knows the limits. Sherlock Holmes looks, then decides. Heimdall hears trouble first. Scheherazade earns your attention. Sancho Panza says what he sees. Hephaestus makes it to last. Thoth keeps a true record.">
</picture>

These are ten of 47. Each comes with its story, what it is good at, how that goes wrong, and who keeps it honest. **[Meet them all](docs/corpus.md)**, or bring your own: a coach you admired, or your favourite detective.

## Does it work?

In our first test, a blind AI judge preferred the story-built agent in **16 of 18** comparisons with a plain list of rules. Those prompts also carried some advice the rules lacked, so we can't yet say the story made the difference. [Read the full result and its limits](docs/research.md#the-rules-vs-blend-test).

## Where next

- **[The guide](docs/README.md)**: how it works, common questions, and what is in this repository
- **[The skill](skills/mythopraxis/SKILL.md)**: the instructions your agent will follow
- **[Add a character](CONTRIBUTING.md)**: we need people who love stories as much as agents

<sub>Alpha. <a href="LICENSE">MIT licence</a>. <a href="CITATION.cff">Cite this project</a>. <a href="PROVENANCE.md">Where our stories come from</a>. <a href="https://github.com/lachyy262/mythopraxis/actions/workflows/ci.yml"><img alt="Tests" src="https://github.com/lachyy262/mythopraxis/actions/workflows/ci.yml/badge.svg" align="right"></a></sub>
