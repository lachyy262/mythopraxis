# Results, December 2026

**Given an organisation's own story, agents went from acting like it 49% of the time to 97%.** The story, with its cast of characters and mythic counterparts, carried the organisation's judgment as completely as a plain list of the same reasons. Neither came out ahead: both were close to the top of the scale.

**A blueprint was enough to bring lost code back.** Nine fresh agents rebuilt 15 lost modules from a written record alone, and every rebuild passed at least 137 of the 145 tests that depend on them.

The design and win rules are in [README.md](README.md). They were committed before the runs they apply to, including one change made part way through.

## Acting like the company

Merrindah Cold Supply is an invented grocery distributor with an unusual history. Agents faced 30 situations its history does not mention. "Match" means two judges both said the agent did what the company would do. They agreed on 539 of 540 answers.

| What the agent carried | Opus 5.6 | Haiku | Both |
|---|---|---|---|
| Operations blueprint only | 59% (53 of 90) | 40% (36 of 90) | 49% (89 of 180) |
| Blueprint and a plain list of reasons | 100% (90 of 90) | 96% (86 of 90) | 98% (176 of 180) |
| Blueprint and the saga with its mythic cast | 100% (90 of 90) | 94% (85 of 90) | 97% (175 of 180) |

Against the rules set in advance:

- **The test works: met.** The list beat no reasons by 48 points.
- **The story earns its place, or hurts: neither.** The gap was half a point. The result is **no difference shown**.

With the story, agents did better than with no reasons on 21 of the 30 situations and worse on none.

This test could not have shown the story ahead of the list, because the list left almost no room above it. A harder one is needed: longer conversations, pressure to give way, or a brief too long to hold in full.

## Rebuilding the code

| Blueprint | Tests passed, of 145 |
|---|---|
| Facts only | 139, 139, 137 |
| Facts and plain reasons | 140, 137, 137 |
| Facts and story | 142, 142, 140 |

**The blueprint works as a recovery record: met.** The bar was 80%, and every rebuild passed at least 94%.

The story rebuilds scored slightly higher. That gap is a few tests across three runs each, and no rule was set for reading it, so it is not a finding.

Most failures repeat across rebuilds and come from wording the blueprint paraphrased, or limits it left out. Better blueprints would fix them. [`repo/rebuild-scores.json`](repo/rebuild-scores.json) lists each one.

The blueprint is not a short summary. It is 31 KB against 76 KB of code, and holds exact signatures and error messages.

## The first judgment test failed

Forty questions on what this project later decided were meant to test judgment. Agents who knew only one paragraph about the project got 38, 37 and 39 right. Claude made most of those decisions, so Claude could guess them. The four questions left were too few to use, and the invented company replaced them.

It is still a useful warning. An organisation's story matters where it departs from general good sense. Where it does not, the agent already knows.

## Limits

- The company is invented, and its reasons, story, situations and expected choices were all written by Claude. A real organisation's reasons are messier and people disagree about them.
- The situations were written from the same list of reasons that one arm was given.
- Agents, writers and judges are all Claude. No person has checked the verdicts.
- The company's saga is longer than its list, 1,179 words against 1,001. That breaks our own 10% rule for the reasons, though the whole briefs are within it.
- An independent reader found every claim present in both stories. It also found small additions: a line in the repo's saga about asking which rule protects whom, and some softened wording.
- The three persona prompts in [`company/personas/`](company/personas) are examples. They were not tested; agents were given the full saga.
- Agents ran as subagents in a coding tool, not as clean API calls. "Haiku" is whichever version that tool supplied.
- One small, well-tested repo, with blueprints written while the code still existed.

## Check it

`python company/tally.py` recomputes the company table from the saved answers and verdicts. It calls no model.
