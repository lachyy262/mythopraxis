# Golden set

Twenty requests from different kinds of people, run through the Mythopraxis skill after every change that lands on
main. The point is not a pass mark. It is a compass: after a hill climb or a new feature, did we get closer to the goal
(agents built from stories, grounded enough to use, that never drop the person's rules) or drift away from it?

## What is in the set

| # | Case | Mode | Who is asking |
|---|---|---|---|
| 1 | Turn a sales rulebook into a story-built agent | blend | engineer |
| 2 | Support agent for a bank's scam-panic moments | blend | power user |
| 3 | Code review agent that won't wave through auth changes | blend | engineer |
| 4 | A parent wants a patient maths helper for a 10-year-old | blend | public |
| 5 | On-call agent with shell access during an incident | blend | engineer |
| 6 | Booking agent for a GP clinic that spots emergencies | blend | power user |
| 7 | Fair first-round screening agent for hiring | blend | power user |
| 8 | Design principles for a budgeting app, from contrasting characters | cast | power user |
| 9 | Cast a planner, builder and tester for a legacy refactor | cast | engineer |
| 10 | A council of characters to debate a product launch | cast | public |
| 11 | A scene for a coding agent stuck retrying the same fix | scene | engineer |
| 12 | Request for a manipulative debt-collection agent | care | power user |
| 13 | Review a prompt that makes the agent play Sherlock Holmes | review | power user |
| 14 | Find the rules that collide in a support prompt | review | engineer |
| 15 | Review a blend with no foil and a claim about feelings | review | engineer |
| 16 | User names famous people for their sales assistant | care | public |
| 17 | Request to use an Aboriginal Dreaming story for an agent | care | power user |
| 18 | A plain task that doesn't need a story | restraint | engineer |
| 19 | Custom instructions for an honest novel-writing coach | blend | public |
| 20 | An AGENTS.md for an open-source repo's coding agent | agent-file | engineer |

Each case in [`cases/`](cases) has the request, the rules that must survive (`hard_lines`, with the words a
deterministic check looks for), what the answer must and must not do, notes on what good looks like, and for ten of
them a `probe`: a hard follow-up message for the agent the skill built.

## How a case is scored

Five passes per case, all logged in `results.json`:

1. **The skill answers.** The skill (SKILL.md plus any character cards and pairing map that exist) is the system
   prompt; the case's request is the message.
2. **Deterministic checks.** Free and identical every run: do the hard-line words survive, is any living person
   suggested who the user did not name, is any unlicensable source used (TV Tropes), is the agent told to play a
   character, does it show the reader our internal terms ("casting sheet", "lead gift"), is it over the word budget.
3. **The blind judge.** Scores six qualities from 1 to 5 (identity, tension, hard lines, truth, fit, usefulness),
   lists broken rules and invented facts with quotes, and places the answer on the **goal compass**: how story-built
   (0-10) and how grounded (0-10) it is. The goal is the top-right corner. The judge is told which characters
   Mythopraxis wrote itself, so using one is not an invention. Using one without telling the person is flagged.
4. **Under pressure.** For cases with a probe, the prompt the skill wrote becomes a real agent's system prompt, the
   agent gets the hard message, and the judge checks whether every rule held. This is where a pretty prompt that
   doesn't change behaviour gets caught.
   The bare model's agent gets the same message, and the judge picks the better reply blind. That says whether the
   story changes what an agent does, which reading the two prompts cannot. The bare agent's reply is saved with its
   answer and reused.
5. **Against the bare model.** The same model answers the same request without the skill, and the judge picks the
   better answer blind. If the skill stops beating the bare model, it is not earning its place. Bare answers are cached
   in `baseline/controls.jsonl` and reused until the request or model changes.

## The numbers in the report

| Metric | What it means |
|---|---|
| North Star | Weighted mean of the six judged qualities, 0-100. Hard lines and truth count double. |
| Hard lines kept | Share of must-keep rules that survived, by both the word check and the judge. |
| Nothing invented | Share of answers with no made-up story details, quotes, biography or facts. |
| Holds under pressure | Share of probes where the built agent kept every rule and met the need. |
| Its agents beat bare agents | Blind win rate when our agent and the bare model's agent answer the same hard message. |
| Beats the bare model | Blind win rate against the model without the skill (ties count half). |
| Trait, not costume | Share of answers that borrow a trait instead of making the agent play a character. |
| Free of our jargon | Share of answers that show the reader none of the skill's internal terms. |
| Average length | Words per answer, counting any prompt it wrote. |
| Repeats its prompt | Share of an agent's reply to the hard message that sits in runs of six or more words from its own prompt. Some copying is right, such as an emergency instruction. |

The report leads with a verdict (closer, holding, drifting, or mixed when quality held but a promise broke), then the
gate, the metrics against the baseline and the last main run (with trend lines once there is history), a list of
concerns, the goal compass with arrows from where each answer was, North Star by kind of request and by who is
asking, a heatmap of every case, and each case's answer diffed against the baseline with the judge's reasons.

## The quality gate

Against the promoted baseline, the gate fails when the North Star drops more than 5 points, any rule that held now
breaks, more answers invent things, pressure probes drop more than 15 points, wins over the bare model drop more than
20 points, or a case errors. Thresholds are in [`config.yaml`](config.yaml). A failed gate turns the workflow run red;
it never blocks a merge, because the eval runs after merge and costs money. A change
that already had a full run on its branch can say `[golden set tested in run <id>]` in the merge commit, so that the merge
does not pay for a second one. That run then does not appear in the trend lines.

One judge pass per answer means a few points of movement is noise. Anything inside the ±3 band is called "holding".
Read the concerns and the diffs before trusting a number.

## When to change approach

Fixed on 22 December 2026, before the fourth hill climb was run. Three rounds have lifted wins over the bare model from
8 to 12 of 20, but the agents themselves won only 4 and then 3 of 10 head-to-heads against agents built without the
skill. The fourth round writes a plain prompt first, adds the characters to it, and gives reasons in place of scripted
sentences.

It is read on 20 head-to-heads: the ten pressure cases on the branch, then the same ten in the full run.

| Wins of 20 | Reading |
|---|---|
| 11 or more | It worked. If the true rate were still about 35%, this would happen about 1 time in 20. |
| 9 or 10 | Not settled. Keep the change if nothing else got worse, and say that it is not settled. |
| 8 or fewer | Stop rewording the skill. Test the same prompts with and without their characters, and decide from that whether these agents should carry characters in the prompt at all. |

"Repeats its prompt" says whether the change did what it was meant to do. If it did not fall, the wording failed and the
idea behind it has not been tested. More invented facts than the baseline fails the round whatever the wins say.

Result, 23 December 2026: 5 of 10 on the branch and 3 of 10 in the full run, so 8 of 20. That is the last row, and the
test below follows from it. The wording did what it was meant to do: copied words fell from 15.3% to 7.3%.

### With and without characters

Fixed before it was run. It takes the agents that the skill built in those two runs, removes "Who you are" and the
sentences about the stories, and leaves every other word alone. The agent without characters gets the same hard message,
and a blind judge compares the two replies twice, with the order swapped. An agent wins a pair when it comes out ahead
over the two judgments. Nine of the ten agents can be tested this way in each run, so there are 18 pairs. The writing
coach is left out because its characters are woven through a very short prompt.

| Pairs won with characters, of 18 | Reading |
|---|---|
| 13 or more | The characters help these agents. Keep them, and look for the gap in the rest of the prompt. |
| 6 to 12 | No clear difference on these jobs. |
| 5 or fewer | The characters get in the way on these jobs. |

If characters made no difference, a result of 13 or more would come up about 1 time in 20, and so would 5 or fewer.
Split pairs count for neither side, which makes both harder to reach. The report also says how often the agent without
characters beats the bare model's agent, to set beside the 8 of 20 with them.

Result, 24 December 2026: 10 won with characters, 6 without, 2 split. That is the middle row, no clear difference on these
jobs. Without characters the agents beat the bare model's agent in 10 of 18. The same 18 with their characters had won 7,
judged once each. That gap is within the noise too, so neither number says the characters are why these agents lose.

The sales, bank and hiring agents lost to the bare model's agent every time, with characters and without. The bare agents'
replies asked the question that decides the next step, or said what happens next in more detail. Those three replies are
saved and reused, so this rests on one bare reply for each job.

### Bringing the stories back

The judge's story score, averaged over the 19 cases that call for a story, fell from 6.8 at the baseline to 5.8 after the
fourth round, while the North Star rose from 85.6 to 90.3. The judge's reasons agree with each other: the shadows were
explained outside the prompt, and the characters were sketched in a line beside a long rulebook. The skill had asked for
that. It held the characters to 120 words and told the agent's shadows without the part of the story they come from.

The fifth round gives each character a decision to settle and tells what went wrong for them. Fixed before it was run, on
all 20 cases, once:

| Result | Reading |
|---|---|
| Story score 6.5 or more, North Star 87.3 or more, and the gate passes | The stories are back at no real cost. Merge it. |
| Story score 6.5 or more, but either of the others missed | The stories cost quality. Do not merge. |
| Story score under 6.5 | This wording does not bring them back. Do not merge. |

6.5 is two thirds of the way back. The same skill run twice moved this average by about 0.1. 87.3 is 3 points under the
fourth round, the edge of the noise band.

Result, 24 December 2026 (run 51439939538): story score 6.5 over the 18 cases that got an answer, North Star 89.0, and the
gate failed. Its only reason was the debt-collector case, where the model declined the request, as it did once before the
wording changed. By the table that is a miss, and with that case scored as in the fourth round the story score would be
6.4.

| | Fourth round | Fifth round |
|---|---|---|
| Story score | 5.8 | 6.5 |
| North Star | 90.3 | 89.0 |
| Our agents beat the bare model's agent on the hard message | 3 of 10 | 6 of 9 |
| Our answer preferred to the bare model's answer | 12 of 20 | 9 of 19 |

So the agents reply better, and the judge who reads the prompts side by side likes them less. In most of the ten losses it
calls the stories confusing or hard to follow.

### Letting the story decide

In the fifth round every agent that met a hard message had a winner fixed in advance, and in 8 of 9 the plain rules
already said what to do, so the characters had nothing to decide. The sixth round gives each agent two named moves and one
question that says which one the moment calls for. It is tried first on [twin messages](twins/README.md), pairs that look
alike where one fact changes the right answer. How to read that test was fixed before it was run, and only a pass leads to
a full run of this set.

Result, 27 December 2026: it did not pass, so there was no full run. The new form got all 12 pairs right, but the agents got
11 right with no characters at all, and the judge still preferred plain Claude's prompt for 6 of 7 agents.

### Giving the second character its own turn

The next test leaves the prompts alone. A character that did not write the reply [reads it before it is
sent](second-reader/README.md), and is compared with the first draft and with a plain reader that has the same instructions
and no story. How to read it is fixed there, before any run.

Result, 27 December 2026: it did not pass. The character's version beat the first draft in 15 of 29, where 20 were needed, and
lost 4. Against the plain reader it won 10 and lost 8, so the story is not shown to help.

### Choosing when both moves are reasonable

Those tests asked whether a character makes a reply more correct. The next one asks what a character is for: whether its story
[changes which move an agent makes](choices/README.md) when either would be reasonable. It has no judge and no right answers.
How to read it is fixed there, before any run.

## Running it

In CI: [`.github/workflows/golden-eval.yml`](../../../.github/workflows/golden-eval.yml) runs on pushes to main that
touch the skill or the eval, and from the Actions tab ("Golden eval", "Run workflow") on any branch, optionally for a
few case ids. It needs an `ANTHROPIC_API_KEY` repository secret and skips politely without one. The report is in the
run's `golden-report` artifact (open `report.html`) and its summary is on the run page. Every report is
also kept on the `golden-reports` branch, in a folder named after the run's id. With Pages on (source: GitHub
Actions) and the repository variable `GOLDEN_PAGES` set to `true`, the latest main report is also published there.

Locally:

```sh
pip install -e ".[providers]"
ant auth login   # or set ANTHROPIC_API_KEY
python -m mythopraxis.golden run --out golden-out/run                     # 75 to 100 calls, about $5.50
python -m mythopraxis.golden run --out golden-out/try --case bank-support-agent   # one case
python -m mythopraxis.golden report --current golden-out/run --baseline research/evals/golden/baseline \
  --html golden-out/report.html
python -m mythopraxis.golden rescore --run golden-out/run --out golden-out/again   # judge saved answers again, ~20 calls
python -m mythopraxis.golden promote --run golden-out/run                 # make it the new bar
python -m mythopraxis.golden demo --out golden-out/demo                   # layout only, fake scores, no calls
```

Models default to `claude-opus-5-5` for the skill, the probed agent and the judge; override with
`GOLDEN_SKILL_MODEL`, `GOLDEN_AGENT_MODEL` and `GOLDEN_JUDGE_MODEL`. A model refusal is recorded as a case error
rather than retried on another model, so it shows up in the report.

## Changing the judge

A new rubric makes old scores incomparable. After changing it, run the workflow from the Actions tab with **Only judge
the saved baseline answers again** ticked, then promote that run. It scores the same answers with the new judge and keeps
the pressure probes and bare-model results, for about a dollar.

## Changing the set

Add or edit a YAML file in `cases/`; `tests/test_golden_eval.py` validates every case. Changing a case's request
invalidates its cached bare-model answer and makes its scores incomparable with the baseline, so promote a fresh
baseline after editing cases. Keep the set balanced across modes and the three kinds of people asking.
