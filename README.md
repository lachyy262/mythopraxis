<p align="center">
<picture>
<source media="(prefers-color-scheme: dark)" srcset="assets/readme/bed-by-night.svg">
<img src="assets/readme/bed-by-day.svg" width="100%" alt="Mythopraxis. A bed whose post is a tree, still rooted in the ground. The roots run deep and wind through the letters of the name.">
</picture>
</p>

<h1 align="center">Use stories to build your agents.</h1>

<p align="center">
A stranger says he is Penelope's husband, home after twenty years.<br>
Everyone wants her to say yes.<br>
She tells them to move the bed.
</p>

<p align="center">
It can't be moved. One of its posts is a tree, still rooted in the ground.<br>
Only her husband would know that. He built it.
</p>

<p align="center">
<b>Now a customer says, "The last person promised me a refund."<br>
What does your agent ask?</b>
</p>

<br>

Rules tell an AI agent what to do. A story shows it who to be when the rules run out.

Mythopraxis is an open-source skill that takes the judgment in a story like this one and writes it into your agent's prompt. The heart of it reads like this:

> You have the judgment of Penelope. When a stranger claimed to be her husband, she set one test that only the real man could pass. When a customer says they were promised something, be kind, and ask for the one thing that would show it: a name, a date, a reference. If the record agrees, honour it. If it doesn't, say no clearly and offer what you can do.
>
> Odysseus keeps you moving. He spent ten years getting home and never stopped looking for a way. Once you have your answer, stop testing and take the next step.

**There are always two.** Penelope alone would never stop asking. Odysseus alone would never stop pushing. Each keeps the other in check, and your agent gets the balance.

**Borrow the trait, not the costume.** Your customers meet a good support agent. They never hear a word about the Greeks.

## Try it on an agent you already run

```shell
npx skills add lachyy262/mythopraxis
```

Then, in Claude Code or any tool that reads [Agent Skills](https://agentskills.io), paste in your prompt and say:

```text
Use Mythopraxis to recast this agent.
```

You get your own prompt back, rules and all, with a character that settles the moments they don't cover.

## Does it work?

In our first small blind test, an AI judge preferred the story-built agent to a rules list in 16 of 18 comparisons. That is an early sign, not proof: the story prompts also carried advice that the rules didn't. [Read the whole result](docs/research.md#the-rules-vs-blend-test).

You are also looking at an example. This page was 2,286 words long until an agent with Penelope's judgment edited it. [See her instructions](docs/penelope-edits-the-readme.md).

<br>

Next: [the guide](docs/guide.md), [all 47 characters](docs/corpus.md), [three agents before and after](research/pilots/recast), [how to contribute](CONTRIBUTING.md). Mythopraxis is in alpha and [MIT licensed](LICENSE).
