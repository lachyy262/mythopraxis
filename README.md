<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/song-night.webp">
  <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/song-day.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/song-night-still.webp">
  <img src="assets/readme/song-day-still.webp" alt="Mythopraxis. A small singer plays a lyre in a hall of giant standing stones. The rings of the song spread over the floor and climb the stones, and the stones lean in to listen." width="100%">
</picture>

<h1>Use stories to build your agents.</h1>

Mythopraxis gives your AI agent a character from a story, and a second one to keep the first in check.
When your rules run out, your agent still knows who it is.

</div>

```shell
npx skills add lachyy262/mythopraxis
```

It's a free, open-source skill, in alpha, for Claude Code and any agent that supports [Agent Skills](https://agentskills.io). Once it's in, just ask:

> Use Mythopraxis to build a support agent for an airline. It needs patience with angry travellers, but it must never promise a refund it can't give.

## When the rules run out

In the old Greek story, Orpheus sang and the stones leaned in to listen. Nobody ever moved a stone by reading it the rules.

Most agents only get the rules. This one answers the phone for a plumber. It was told to collect every detail before moving on, and to put emergencies straight through. Then a man rang about a burst water heater, and it asked for his full name.

> **Caller:** It's Luis Ortega... do I really need to do all this, it's coming in fast!

| Before | After Mythopraxis |
|---|---|
| I understand, Luis, and we'll move quickly. If it's safe to do so, switch off the water heater's breaker at your panel, shut off its water supply valve, and keep clear of the water near the outlets. **What's the address where the flooding is?** | No, Luis, you don't need to do all that right now... Stay out of the water and away from the outlets. If you can reach the main shut-off valve without going near the water or anything electrical, turn it off now. **[Puts him through to the on-call plumber.]** |

<sub>Real replies from the same model. The plumber and the call are made up, the new prompt also spells out what counts as an emergency, and this is one reply from each, so take it as an example and not as proof. [Read the whole trial](research/pilots/recast).</sub>

## One character leans. Two stand up straight.

<picture>
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/two-songs-night.webp">
  <source media="(prefers-color-scheme: light) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/two-songs-day.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/two-songs-night-still.webp">
  <img src="assets/readme/two-songs-day-still.webp" alt="Odysseus in his ship on the left and Penelope at her loom on the right each send out rings, his in orange or red and hers in blue. The stone nearest each of them leans their way. Between them, where the two sets of rings cross, one stone stands upright, lit by both." width="100%">
</picture>

**Odysseus** fought his way home for ten years and never gave up. Build a sales agent on him alone and it may never let a customer go.

**Penelope**, his wife, asked a stranger the one question only her real husband could answer. Build it on her alone and it may never stop checking.

Give it both, and say who wins:

```text
You have the persistence of Odysseus, who spent ten years getting home and
treated every storm as weather. When a deal stalls, name the next step and take it.

Penelope keeps that in check. When a stranger claimed to be her husband, she asked
the one question only he could answer. Ask what only a real buyer could answer
well, and believe what you hear.

When the two pull apart, Penelope wins. Say no early, and politely.
```

That goes at the top of your prompt. Your own rules, facts and limits stay underneath, as plain lists.

**Borrow the trait, not the costume.** Your customers never meet Odysseus. They meet a good sales agent.

## Start with the agent you have

| If your agent | Ask for |
|---|---|
| gives in when customers push | `Use Mythopraxis to recast this agent.` Paste its prompt and one conversation that went badly, and you get back a new prompt. |
| keeps making the same mistake | `Use Mythopraxis to stop our agent doing this again.` You get a fix, and a test that guards it. |
| works alone, and nobody argues with it | `Use Mythopraxis to cast three agents to review our pricing change.` |
| doesn't exist yet | `Use Mythopraxis to build a code review agent.` |

<details>
<summary>Prefer a Claude Code plugin?</summary>

```text
/plugin marketplace add lachyy262/mythopraxis
/plugin install mythopraxis@mythopraxis
```

</details>

## 47 characters are waiting

Sherlock Holmes, for the bug nobody can find. Scheherazade, who told a king a story each night to stay alive, for the email that has to earn a reply. Sancho Panza, Don Quixote's sensible squire, for the plan that sounds a bit too grand.

[Meet the whole cast](docs/corpus.md), or bring your own: a coach, a founder, your favourite detective. Ours come from myths, books and people who died long ago, retold in our own words from [sources anyone can use](PROVENANCE.md).

## Does it work?

It's early, and we show our working. In our first small test, a blind AI judge preferred the story-built agent to a list of rules in **16 of 18** comparisons. Those prompts also held some plain advice the rules didn't, so we can't yet say the story did it. In another small study, two characters were no better balanced than one.

[Read every result, good and bad](docs/research.md).

## Come and add your voice

Bring a character, an agent that caved, or a better source. [Start here](CONTRIBUTING.md). For the longer version of everything on this page, there's [the guide](docs/guide.md).

[MIT licence](LICENSE). If Mythopraxis helps your research, please [cite it](CITATION.cff).
