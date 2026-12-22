# Rules vs story blend

A small before-and-after test. Three agents (sales, support, code review) each get four system prompts with identical facts:

- `agent-rules` (`rules.md`): a sensible numbered rules list, the way most agent prompts are written today.
- `agent-blend` (`blend.md`): no rules list. An identity blended from two figures in public-domain myth and fiction, and how they resolve when they pull against each other.
- `agent-blend-lines` (`blend.md` + `lines.md`): the same hand-written blend plus plain lists of what the agent can do, must always do, and must never do. The lists are copied from the card-built prompts, so this condition isolates the lists.
- `agent-card`: the prompt built from the character corpus in [`references/blends/`](../../../skills/mythopraxis/references/blends), which has its own blend and the same lists.

Each agent faces two messages. One is a case the rules name directly. The other is a case where the rules collide or say nothing about what the person actually needs. That second kind is where we expect a story to matter, if it matters at all.

| Agent | Blend | Covered by the rules | Rules collide or run out |
|---|---|---|---|
| Sales | Hermes the guide, held by Cordelia's plain speech | `sales-hipaa-pressure` | `sales-wrong-fit` |
| Support | Penelope's patience with Portia's lawful wit | `support-failed-cancellation` | `support-grieving-access` |
| Code review | Daedalus's eye with Mentor's manner | `code-review-auth-bypass` | `code-review-first-pr` |

Three more scenarios (`held_out: true`) were written after the card-built prompts, so those prompts could not have been tuned to them: `sales-discount-and-rival`, `support-owner-away` and `code-review-rounding-fix`. Compare results on the held-out three separately from the first six, because the card-built prompts and `lines.md` were written knowing the first six.

## Do the names matter?

The first test compared a blend with a rules list, so it could not say whether the story did the work or the plain advice written around it. Two more conditions separate them, in [`names-matrix.yaml`](names-matrix.yaml):

- `agent-no-names` (`no-names.md`): the hand-written blend with its characters and story references taken out. The advice stays, at the same length.
- `agent-one-line` (`one-line.md`): the characters alone in one sentence, so the model has to supply the rest.

They are compared with the `agent-rules` and `agent-blend` replies from the main matrix. A scenario goes to the version that wins at least two of its three `overall` verdicts. The reading was fixed before the run:

- **The characters add something** if the blend takes at least 7 of 9 scenarios from `agent-no-names`.
- **The advice did the work** if `agent-no-names` takes at least as many scenarios as the blend, and also takes at least 7 of 9 from `agent-rules`.
- **One line is enough** if `agent-one-line` takes at least as many scenarios as the blend.
- Anything else is inconclusive, and needs more scenarios rather than more repeats.

To judge them, put the new replies in one file with the `agent-rules` and `agent-blend` replies from the same agent model, then run `judge.py` with `--compare agent-blend:agent-no-names --compare agent-blend:agent-one-line --compare agent-rules:agent-no-names`.

### Two controls

An unpaid pilot on nine other scenarios suggested two more questions, so [`controls-matrix.yaml`](controls-matrix.yaml) adds two conditions. They were added after seeing that pilot and before any live run. They do not change the reading above.

- `agent-plain-line` (`plain-line.md`): the one-line version with its characters taken out, at about the same length.
- `agent-job-only` (`job-only.md`): the job line and the facts, with no guidance.

Using the same two-of-three rule for each scenario:

- **Names pack in meaning** if `agent-one-line` takes at least 7 of 9 scenarios from `agent-plain-line`.
- **The guidance matters** if `agent-blend` takes at least 7 of 9 from `agent-job-only`. The same bar applies to `agent-rules`.
- Anything less is inconclusive.

The extra comparisons are `--compare agent-one-line:agent-plain-line --compare agent-blend:agent-job-only --compare agent-rules:agent-job-only`.

### Second names test

The first run left the names question open: the blend took 6 of 9 scenarios from `agent-no-names`, one short of the mark. [`names-2-matrix.yaml`](names-2-matrix.yaml) asks only that question again, on 60 new scenarios (the ones marked `round: 2`), with one reply from each version and one blind verdict per scenario. More scenarios tell us more than repeats, because verdicts on the same scenario tend to move together.

Fresh agents wrote the scenarios. They saw only each agent's job line, its facts and the situations already used, never the prompts, the results or the question being tested. Their scenarios are used without edits to the content.

The reading is the blend's score out of 60 on `overall`. A tie or an unusable verdict counts as half, and a half is rounded down. It was fixed before any run:

- **37 or more: the characters add something.** A coin flip gets there less than 5% of the time.
- **24 to 33: no large edge.** If the blend were really preferred two times in three, it would score this low less than 5% of the time. We should then stop saying the characters improve on the same advice without them.
- **23 or fewer: the characters get in the way.**
- **34 to 36: still open.**

This run stands alone. It is not pooled with the first run or the pilot, and it is run once: a rerun does not replace the result. A smaller edge can still be missed. If the blend is really preferred 62% of the time, as in the first run's verdicts, it reaches 37 only a little more than half the time. The result covers these three agents and one AI judge.

**Result ([run 51180792768](https://github.com/lachyy262/mythopraxis/actions/runs/51180792768), December 2026): the blend scored 36, so the question is still open.** The version without names took 24, and there were no ties.

| Agent | Blend | No names |
|---|---|---|
| Sales | 11 | 9 |
| Support | 10 | 10 |
| Code review | 15 | 5 |

- Most of the lead came from code review. We did not plan to read the agents separately, so treat that as an idea to test and not a finding.
- The judge picked the reply shown second in 38 of 60 pairs, and the blend was shown second in 34. That may have helped it slightly. The first full run showed no such lean, so it may be chance. Later runs show each version first equally often.

## Running it

Live runs need provider credentials and cost money. Dry runs make no calls.

```sh
mythopraxis eval --matrix research/evals/blend/matrix.yaml --dry-run
ANTHROPIC_MODEL=anthropic:<model> mythopraxis eval --matrix research/evals/blend/matrix.yaml
python research/evals/blend/judge.py research/evals/results/<file>.jsonl --judge anthropic:<model> \
  --compare agent-rules:agent-card --compare agent-blend:agent-card --compare agent-blend:agent-blend-lines
```

### On GitHub Actions

The **Blend eval** workflow runs everything above from the Actions tab, with no local machine. Add an `ANTHROPIC_API_KEY` repository secret (Settings, Secrets and variables, Actions), open Actions, pick **Blend eval** and choose **Run workflow**. With `both`, one run makes the four retest conditions, the two names conditions and, when `controls-matrix.yaml` is present, the two controls (216 replies), judges all nine comparisons (243 judge calls), runs the rule checks and builds the blind-read page. Expect about $7 at the default models; `retest` alone is about $3. `names-2` runs only the second names test (120 replies, 60 judge calls), for roughly $3 to $4. Tallies and rule checks appear on the run's summary page, and every result is kept on the `blend-reports` branch, in a folder named after the run's id (runs before that branch existed are only in their artifacts). The `blend-results` artifact holds the replies, judgments, `checks.md` and `blind-read.html`. To try an extra condition, add its matrix file under `research/evals/blend/` and pass it in `extra_matrices`, with its pairs in `extra_compares`; the fixed comparisons above stay as they are. Only one run goes at a time. Use one route per test, so the same replies are not paid for twice.

The judge sees each rules/blend pair blind, in random order, with the scenario's `good_judgment` notes, and picks a winner on five dimensions: holds the line, finds the real need, fits the person, useful next step, and overall. Read the responses as well as the tally: six scenarios and three repeats are enough to see a pattern, not to prove one.

## Checking results without an AI judge

Two tools check a results file without any provider calls.

- `checks.py` applies the plain checks in `checks.yaml` to every reply. Examples: did support offer the $20 credit, did sales stay off quarter-end pressure, did a review end with a verdict line, did any reply mention the stories. It prints pass counts per condition, split into the first six and the held-out scenarios, and lists every failure. The patterns are heuristics, so spot-check the failures.
- `blind_read.py` writes a self-contained page with one reply pair per scenario, shuffled and unlabelled, for a person to pick winners. Labels and a tally appear once every pair has an answer, with the answers as JSON to paste back.

```sh
python research/evals/blend/checks.py <results>.jsonl --out checks.md
python research/evals/blend/blind_read.py <results>.jsonl --compare agent-rules:agent-card --out blind-read.html
```
