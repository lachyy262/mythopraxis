# Can a repo be rebuilt from its blueprint, and does its story help?

A small pilot of the Org Story idea, using this repo as an organisation of one. The idea: an agent reads what an organisation already keeps, writes a blueprint of its systems, and tells its story through characters so that whoever rebuilds it makes the choices the organisation would have made.

This page was written and committed before any blueprint, question or rebuild existed. Results go in `results.md`.

## Two questions

1. **Rebuild.** If the code is lost, how much of it can a fresh agent bring back from the blueprint alone?
2. **Judgment.** When something comes up that the blueprint does not cover, does the agent decide as this project really did? And does telling the reasons as a story, with characters, beat stating them plainly?

## The snapshot

The repo at commit `8dce88e`. Blueprint writers see that snapshot and the commit messages up to it, with `tests/` removed. Everything merged later is held out, and supplies the judgment questions.

## Four versions

| Arm | What the agent is given |
|---|---|
| `none` | One paragraph saying what the project is |
| `facts` | The blueprint: structure, contracts, behaviour. No reasons |
| `why` | The same blueprint, plus the reasons and turning points in plain statements |
| `story` | The same blueprint, plus the same reasons told as a short saga with a house cast of characters |

`story` is written from the `why` section, not from the repo. A separate reader checks that each carries the same claims, and the two are kept within 10% of each other in length. So `story` against `why` compares the telling, not the content.

## Rebuild test

The lost part is every top-level Python module in `research/harness/mythopraxis/`. Three fresh agents per arm (`facts`, `why`, `story`) rewrite it from the blueprint alone. They see no source, tests or data files. Each rebuild is dropped into the snapshot and scored with the repo's own tests. Only tests that fail when the modules are missing count.

## Judgment test

1. A writer who sees only the later changes, and no blueprint, writes 40 four-option questions. Each asks what the project did about something, and the real choice is the key. The wrong options must be choices a sensible team could make.
2. Three `none` agents answer all 40. Any question all three get right is dropped, because general good sense answers it.
3. Five fresh agents per arm answer the questions that remain. The three screening runs are not counted.

## What counts as a win

Decided in advance. Points are percentage points of the arm's mean score.

- **The blueprint works as a recovery record** if at least two of three rebuilds in `why` or `story` pass 80% of the counted tests.
- **Reasons help** if `why` beats `facts` by 10 points or more on judgment.
- **The story earns its place** if `story` beats `why` by 10 points or more on judgment, and is not more than 10 points behind on rebuild.
- **The story hurts** if `story` is 10 points or more behind `why` on judgment.
- Anything else is **no difference shown**.

## Limits known before the run

- One small, well-documented repo. It is not a company, and code is the easiest part of an organisation to describe.
- Writers, rebuilders and answerers are all Claude Opus 5.6, run as subagents in a coding tool. Claude also made most of the decisions being asked about, so `none` may score well.
- Agents are told to use only what they are given. That is checked in their tool use, not enforced by a sandbox.
- This measures what stories do for agents. It says nothing about what they do for people, who may remember a story better than a list.
