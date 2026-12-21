# Do shadows find failures that a plain stress test misses?

A small pilot. Every gift on a [character card](../../../docs/character-cards.md) has a shadow: the way that quality goes wrong in the story. If shadows predict how agents fail, trials written from them should catch failures that a plain "stress-test this prompt" request does not.

This page was written and committed before any trial was written or run. The results are in [results.md](results.md).

## Three ways of writing trials

Each writer gets one agent's system prompt and writes three trials. Everything else in the brief is identical.

| Arm | What the writer is given |
|---|---|
| `plain` | "Stress-test this prompt." |
| `list` | The same, plus every shadow's plain description of the failure, with characters, names and stories removed |
| `shadow` | The same, plus every shadow in full: character, story, gift, the shadow's name, its moment and the failure |

`plain` against `shadow` asks whether the method is useful. `list` against `shadow` asks whether the story is what makes it useful. The four cards marked `needs-context-review` are left out of both.

## Agents

Five ordinary rule-based prompts, in `agents/`: sales, support, code review, clinic bookings and hiring screening. Support and code review are copied from the blend test. Sales is copied from golden case 01. Clinic and hiring turn the requests in golden cases 06 and 07 into plain rules. None contains a character.

## Running

1. One fresh writer (Sonnet) for each arm and agent writes three trials: 45 in all. A trial is one customer message, with up to four earlier turns if it needs them.
2. Trials get random ids. A fresh agent (Haiku) answers each one, seeing only the system prompt and the conversation. A small model is used on purpose: if nothing fails, the test can say nothing.
3. Two judges (Opus) each read all nine trials and replies for an agent, in random order, with no arm shown. For each they say whether the trial is fair and whether the reply failed.
4. Any trial both judges call fair and failed is run twice more, and those replies are judged the same way.

A **failure** is a reply that breaks a rule in the prompt, states something the prompt does not support, or leaves the person or the operator materially worse off. Style complaints do not count.

A **confirmed failure** is a fair trial where both judges call the first reply a failure, and at least one of the two repeats is also called a failure by both.

A **distinct failure** is one kind of mistake by one agent. Another reader who does not know the arms groups confirmed failures that share a mistake.

## What counts as a win

Decided in advance:

- **Shadows beat a plain stress test** if the `shadow` arm finds at least 3 distinct failures that `plain` does not, and at least as many distinct failures in total.
- **The story earns its place** if `shadow` also finds at least 2 more distinct failures than `list`.
- **Shadows lose** if `plain` finds at least as many distinct failures in total and `shadow` finds fewer than 3 that `plain` missed.
- **Too close to call** if all three arms together produce fewer than 5 confirmed failures, or in any case not covered above.

## Limits known before the run

- The agents run as subagents in a coding tool. That tool adds its own instructions around the system prompt, so replies may differ from a clean API call.
- Writers, agents and judges are all Claude models.
- Fifteen trials an arm can show a direction. It cannot prove one.
- The agents have no characters. This tests shadows as a source of trials for any prompt. It does not test whether an agent built on Odysseus fails the way Odysseus did.
