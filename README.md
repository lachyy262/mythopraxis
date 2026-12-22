<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/scenes/campfire-night-moving.webp">
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/campfire-night.webp">
  <source media="(prefers-color-scheme: dark) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/scenes/campfire-night-phone-moving.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/campfire-night-phone.webp">
  <source media="(min-width: 601px) and (prefers-reduced-motion: no-preference)" srcset="assets/readme/scenes/campfire-day-moving.webp">
  <source media="(min-width: 601px)" srcset="assets/readme/scenes/campfire-day.webp">
  <source media="(prefers-reduced-motion: no-preference)" srcset="assets/readme/scenes/campfire-day-phone-moving.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/campfire-day-phone.webp">
  <img src="assets/readme/scenes/campfire-day.webp" alt="Mythopraxis. A small yellow robot, your agent, waves from its seat at a campfire. Around it sit Sherlock Holmes, Dr Watson, Ariadne, a child in a blue turban, Scheherazade, Don Quixote, Sancho Panza, Plato, Hokusai and a harbor keeper with a lantern. The firelight spreads out in rings and turns into a great wave, a palace, a temple and windmills." width="100%">
</picture>

<h1>Use stories to build your agents.</h1>

**Rules tell an agent what to do. A story tells it who to be when two rules collide.**

Mythopraxis gives the agents in your product a character to think with,<br>and a second one to keep the first in check.

</div>

```shell
npx skills add lachyy262/mythopraxis
```

<div align="center">
<sub>Free and open source, in alpha. Works in Claude Code and in any agent that supports <a href="https://agentskills.io">Agent Skills</a>.</sub>
</div>

## The day the garage flooded

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/harbor-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/harbor-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/harbor-day-phone.webp">
  <img src="assets/readme/scenes/harbor-day.webp" alt="A harbor keeper in a red coat holds up a lantern on the quay. Beside them the yellow robot wears a phone headset. A lighthouse beam shows a small boat the one safe way in." width="100%">
</picture>

A plumber's phone agent has two sensible rules: collect every detail, and pass emergencies to the plumber on call. Then Luis rings. The water heater has burst, the garage is flooding, and the agent has just asked for a full name.

> **Luis:** It's Luis Ortega... do I really need to do all this, it's coming in fast!

> **Before:** I understand, Luis, and we'll move quickly. If it's safe to do so, switch off the water heater's breaker at your panel, shut off its water supply valve, and keep clear of the water near the outlets. **What's the address where the flooding is?**

> **After:** No, Luis, you don't need to do all that right now... Stay out of the water and away from the outlets. If you can reach the main shut-off valve without going near the water or anything electrical, turn it off now. **[Transfers the call to the plumber on call.]**

The company kept its own prompt, almost word for word. Mythopraxis added the urgency of a harbor keeper in a storm, who brings the ships in while the wind is still rising, and a clear line for when that urgency takes over.

<sub>Luis and the plumber are made up, and the harbor keeper is a character we wrote. The replies are real, one from each prompt. <a href="research/pilots/recast">See the whole trial</a>.</sub>

## One leads. One keeps them honest.

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/windmills-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/windmills-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/windmills-day-phone.webp">
  <img src="assets/readme/scenes/windmills-day.webp" alt="Don Quixote rides toward a windmill with his lance up. The windmill throws the shadow of a giant down the hill. Behind him Sancho Panza shades his eyes to look properly, with the yellow robot riding on the back of his donkey." width="100%">
</picture>

Don Quixote wants to be a hero so badly that he charges a windmill, sure it is a giant. His squire Sancho Panza shouts after him that it is a windmill.

A good agent needs both of them, so both go in the prompt:

> You have the vision of **Don Quixote**, who rode out to right every wrong. Aim at what this could be.
>
> **Sancho Panza** keeps that in check. He knew a windmill when he saw one. Before you commit to a plan, say plainly what is actually there.
>
> When the two disagree, Sancho wins.

**Borrow the trait, not the costume.** Your agent never talks like Don Quixote, and your customers never hear about the windmill. In every picture here, red leads, blue keeps them honest, and the yellow one is your agent.

## Different job, different story

### Holmes and Watson fix the bug

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/baker-street-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/baker-street-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/baker-street-day-phone.webp">
  <img src="assets/readme/scenes/baker-street-day.webp" alt="Sherlock Holmes bends over a giant fingerprint with a magnifying glass while Dr Watson writes in a notebook. The yellow robot follows a ridge of the print between them." width="100%">
</picture>

Sherlock Holmes knew how many stairs led up to his own front room, because he had counted them. He won't name a culprit until the facts are in. Dr Watson writes the case up so that anyone can follow it.

**Your debugging agent** gathers the evidence before it names a cause, then explains the fix so clearly that you could do it yourself next time.

### Ariadne and Theseus change the code

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/labyrinth-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/labyrinth-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/labyrinth-day-phone.webp">
  <img src="assets/readme/scenes/labyrinth-day.webp" alt="A round blue maze seen from above. Ariadne stands at the entrance holding a ball of red thread. The thread runs through the maze to Theseus and the yellow robot, close to a rather friendly Minotaur at the centre." width="100%">
</picture>

Everyone else worried about the monster in the Labyrinth. Ariadne worried about getting out again, so she gave Theseus a ball of thread to tie to the door. Then he walked in.

**Your coding agent** works out how to undo a change before it makes one. Then it stops hesitating and makes it.

### Scheherazade and the child write to your customers

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/baghdad-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/baghdad-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/baghdad-day-phone.webp">
  <img src="assets/readme/scenes/baghdad-day.webp" alt="Scheherazade sits on a carpet telling a story at night. Smoke from her lamp turns into a sailing ship. A child in a blue turban cups an ear to listen, next to the yellow robot. Domes and a big moon stand behind them." width="100%">
</picture>

Scheherazade told a king one story a night and stopped each time at the best part, so he always wanted to hear more. It kept her alive for a thousand and one nights. The child is from another story, and is the one who said out loud that the emperor had nothing on.

**Your writing agent** earns the next line, then says the point in one plain sentence.

## Put it in the moment

[47 characters](docs/corpus.md) come in the box. You can also bring your own, and drop your agent straight into the moment that made them.

### Hokusai draws the wave again

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/great-wave-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/great-wave-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/great-wave-day-phone.webp">
  <img src="assets/readme/scenes/great-wave-day.webp" alt="The painter Hokusai sits on a rock above the sea with a brush in his hand and sheets of old drafts around him. The great wave rears up in front of Mount Fuji and a red sun. The yellow robot stands behind him with an arm up." width="100%">
</picture>

Hokusai drew waves at 37, at 43 and at 45. He was about 70 when he made the one you know, and he wrote later that nothing he had drawn before that age was worthy of notice.

> You are at the desk with thirty years of waves behind you, and none of them is right yet. The first version is a sketch. Say what is wrong with it, and draw it again.
>
> Scheherazade keeps that in check. Her story had to stop at dawn. When the deadline comes, hand over the best one you have.

### Plato turns round

<picture>
  <source media="(prefers-color-scheme: dark) and (min-width: 601px)" srcset="assets/readme/scenes/cave-night.webp">
  <source media="(prefers-color-scheme: dark)" srcset="assets/readme/scenes/cave-night-phone.webp">
  <source media="(max-width: 600px)" srcset="assets/readme/scenes/cave-day-phone.webp">
  <img src="assets/readme/scenes/cave-day.webp" alt="Plato stands at the mouth of a cave and points outside. On the cave wall is a shadow shaped like a bar chart. Outside in the sun are the four broken columns that cast it. The yellow robot has just turned round to look." width="100%">
</picture>

Plato imagined people who had spent their whole lives in a cave, watching shadows on the wall and taking them for the world. One of them gets free, turns round, walks out into the sun, and comes back to tell the others.

> The dashboard is the wall. Before you explain a number, turn round and find what cast it: the rows, the query, the customer's own words. Then come back and explain it to people who have only seen the chart.

[Read both prompts in full](docs/bring-your-own.md).

## What to ask for

| You have | Ask your agent |
|---|---|
| An agent that gives in when customers push | *Use Mythopraxis to recast this agent.* Paste the prompt and one conversation that went badly. |
| An agent that keeps making the same mistake | *Use Mythopraxis to stop our support agent doing this again.* |
| A new agent to build | *Use Mythopraxis to blend a support agent for an airline. It must never promise a refund it can't give.* |
| A decision that needs more than one view | *Use Mythopraxis to cast three agents to review our pricing change.* |

You get back plain text to paste into whatever platform your agent runs on, and a short note on why those characters.

<details>
<summary>Install it as a Claude Code plugin</summary>

```text
/plugin marketplace add lachyy262/mythopraxis
/plugin install mythopraxis@mythopraxis
```

</details>

## Does it work?

In our first small test, a blind AI judge preferred the story-built agent in **16 of 18** comparisons with a list of rules. When we rewrote three customer-facing prompts, the story version handled **6 of 6** test moments and kept **48 of 52** of the builder's own lines word for word. The original prompts handled 5 of 6, and so did a plain rewrite, which kept 19 lines.

These are small tests, and the story prompts also carried some plain advice, so we can't yet say how much of it was the story. We're betting on the story, and testing it in the open. [Read every result, good and bad](docs/research.md).

## Pull up a log

Bring a character we've missed, a pair that belongs together, or an agent that let you down last week. [Start here](CONTRIBUTING.md). Everything we left off this page is in [the guide](docs/guide.md).

<sub>[MIT licensed](LICENSE). Every story comes from [sources anyone can build on](PROVENANCE.md). To cite the project, use [CITATION.cff](CITATION.cff).</sub>
