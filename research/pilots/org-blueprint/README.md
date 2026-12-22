# Can a repo be rebuilt from its blueprint, and does its story help?

A small pilot of the Org Story idea, using this repo as an organisation of one. The idea: an agent reads what an organisation already keeps, writes a blueprint of its systems, and tells its story through characters so that whoever rebuilds it makes the choices the organisation would have made.

This page was written and committed before any blueprint, question or rebuild existed. The results are in [results.md](results.md).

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

## Change made after screening: a second judgment test

Added after the six `facts` and `why` rebuilds were scored and the questions were screened, and before anything below existed.

The screening agents, told only one paragraph about the project, got 37 to 39 of the 40 judgment questions right. Four questions survived, which is too few to compare anything. Claude made most of these decisions, so Claude can guess them. The judgment test on this repo stops there, and only the rebuild test continues.

The second test uses an invented company whose history taught it some unusual lessons, so that general good sense often gives a different answer.

1. One writer invents the company: a plain operations blueprint, and a numbered list of reasons and turning points. At least half the reasons lead to choices most sensible outsiders would not make.
2. A second writer turns that list into a saga and house cast, pairing each house character with a figure from the Mythopraxis corpus, since building personas from an organisation's story and from mythology is the product idea. A third, who never sees the story, writes 30 situations the list does not mention, each with what this company would do and why. Both see only the plain list.
3. Three arms: `none` (operations blueprint only), `why` (plus the plain list), `story` (plus the saga and cast). Same length rule as before.
4. Answers are open, not multiple choice: "What do you do?" Agents are not told they are being tested on values. Three Opus 5.6 runs and three Haiku runs per arm. Haiku is there because Opus may get everything right.
5. Two Opus judges, with no arm or model shown, say whether each answer does what the company would do. An answer counts only if both say yes.

Read in advance:

- **The test works** if `why` beats `none` by 10 points or more. If not, it says nothing about stories.
- **The story earns its place** if `story` beats `why` by 10 points or more, averaged over the two models.
- **The story hurts** if it is 10 points or more behind.
- Anything else is **no difference shown**.
