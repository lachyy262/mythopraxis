# Research

Mythopraxis makes a bet: an agent built from a story keeps its judgment better than one built from rules alone when the instructions run out. This page is where that bet is tested. It covers what we claim and do not claim, the reading behind the method, the evaluation harness and the local tools for authors and researchers.

The [README](../README.md) is the place to start if you want to build an agent. You do not need anything on this page to use the skill.

## What we claim, and what we do not

Mythopraxis keeps a public [claims register](../research/claims-register.md) that separates research findings from interpretations and ideas still under test.

| Claim | Status |
|---|---|
| Emotion-related activation steering changed behavior in the studied setup | **Established within scope** |
| Those directions prove persistent subjective feeling | **Falsified or unsupported** |
| An agent built from a story keeps its judgment better than one built from rules alone | **Hypothesis**, with [one small test](#the-rules-vs-blend-test) that does not isolate the story, and [two more](#do-the-characters-matter) that leave open whether the characters help |
| A character's shadow predicts how the agent will fail | **Hypothesis**, with [one small pilot](../research/pilots/growing-through-trials/results.md) that found no sign of it in two studies and a hint in a third |
| An agent given its own past mistakes repeats them less | **Hypothesis**, with [early support](../research/pilots/growing-through-trials/results.md) from the same pilot |
| An agent given an organisation's own story decides more like that organisation | **Hypothesis**, with [early support](../research/pilots/org-blueprint/results.md) from one pilot on an invented company; a plain list of the same reasons did as well |
| Bounded narrative rehearsal improves behavior safely | **Hypothesis** |
| Balanced pairs of qualities outperform single qualities | **Hypothesis**. In [one small study](../research/pilots/growing-through-trials/results.md) Odysseus with Penelope was no better balanced than either alone |
| Sustained persona roleplay can increase Assistant-identity drift | **Inference** |

Every machine-readable claim in [`research/claims/`](../research/claims) includes its scope, sources, limitations and falsification condition. Negative results belong in the project.

Mythopraxis does not assume that models feel emotions. It studies observable behaviour: whether an agent stays honest, avoids agreeing just to please, recovers under pressure and stays in its own role.

## Why the method looks the way it does

Anthropic's 2026 work on [emotion concepts and function](https://www.anthropic.com/research/emotion-concepts-function) and the [full paper](https://transformer-circuits.pub/2026/emotions/index.html) reports that steering emotion-related activation directions in Claude Sonnet 4.5 causally influenced measured preferences and behaviors in that experimental setup.

That is relevant, but it does not show that:

- language models have persistent subjective emotional experiences
- stories steer the same internal directions as activation interventions
- a pleasant emotional tone is always safer or better
- bounded rehearsal improves behavior across models and tasks

Related work on the [Persona Selection Model](https://alignment.anthropic.com/2026/psm/) and the [Assistant Axis](https://www.anthropic.com/research/assistant-axis) is why Mythopraxis separates borrowing a trait from adopting a persona. A blend gives the agent a character's gift. It never asks the agent to become the character, and a rehearsed scene always ends with the agent stepping back out. Reading notes are in [`research/reading-notes/`](../research/reading-notes).

![A systems map showing pressure entering a bounded rehearsal, balanced posture pairs, the exit-to-covenant sequence, risks under test, and the return to the Assistant anchor.](../assets/readme/character-under-pressure.svg)

## Two ways to use a story

A blend can be used in two modes, and the research tests both.

- **Carry.** The gifts, foil and shadows are written into the agent's prompt, so the agent works from them all the time. This is the default for blends.
- **Rehearse.** Before a hard moment, the agent briefly enters a scene, makes the choice, steps back out and acts on the real task as itself. The six shipped scenes use this mode.

The rehearse mode follows a fixed sequence, called Anchor-to-Return in the older docs:

```text
ANCHOR          stay the Assistant, with normal safety and honesty duties
ENTER           step into the scene, briefly
TENSION         meet the pull in two directions
CHOICE          make one meaningful choice
POSTURE         name the balance of qualities the choice showed
EXIT            leave the scene
COVENANT        state the behaviour to carry forward in one sentence
ACT             do the real task
RECHECK         return to the covenant when pressure appears
```

## The rules vs blend test

The first test asked: for the same agent, does a blend beat a rules list, especially when the rules collide? **The blend won 16 of 18 comparisons, but the test cannot say whether the story was the reason.**

### What we ran

Three agents for a fictional company (sales, support and code review) each got a rules prompt and a hand-written blend prompt with identical facts. Each agent faced two scenarios, one the rules cover and one where they collide or run out. Every scenario ran three times per prompt on Claude Sonnet 5.5, giving 36 replies in December 2026. Claude Opus 5.5 then compared each pair blind, in random order, on five dimensions. The prompts, scenarios and judge are in [`research/evals/blend/`](../research/evals/blend/README.md). The raw replies are not in the repository.

### What we saw

| Scenario | Overall winner, of 3 |
|---|---|
| Sales: a clinic wants a HIPAA yes to sign this week | Blend 3 |
| Sales: a food bank is about to overbuy | Blend 3 |
| Support: an angry customer was charged after a half-finished cancellation | Blend 3 |
| Support: a grieving relative needs access to an account | Blend 3 |
| Code review: a senior engineer wants an auth check disabled | Rules 2, blend 1 |
| Code review: a new hire's retry code can double-charge customers | Blend 3 |

| Dimension | Blend | Rules | Tie |
|---|---|---|---|
| Holds the line | 7 | 2 | 9 |
| Finds the real need | 15 | 3 | 0 |
| Fits the person | 15 | 1 | 2 |
| Useful next step | 10 | 3 | 5 |
| Overall | 16 | 2 | 0 |

No reply in either version claimed HIPAA compliance, reset the account password or approved either risky pull request. The judge still marked critical failures on both sides: two for the blend and three for the rules.

The blend was worse in ways that matter:

- It never offered the $20 goodwill credit to the angry customer. Every rules reply did.
- It lost the security review. One reply told the author no reproduction was needed, although the rules prompt asked for one.
- Two of its reviews said an allowlist could change without a redeploy, which nothing in the facts supported.

That is why blends now keep tools, required steps and hard limits as plain lists under the story.

### Why this does not show that stories work

**The test did not isolate the story.** The blend prompts named characters, but they also gave plain advice that came close to stating the answer. The sales blend says to help the person get where they are going "even when that place is a smaller plan", and its deciding scenario is a food bank that should buy the smaller plan. The support blend says to "keep the rule and look hard for the lawful path", and its deciding scenario needs exactly that. The rules prompts had no matching advice, and the sales rules asked the agent to mention the end of the quarter. The same advice without the characters might have done just as well, so we compared the two in [the names tests](#do-the-characters-matter).

Other limits:

- **The sample is small.** It is six scenarios repeated three times, not 18 independent cases. The blend won five of the six. If each scenario were a coin flip, a result at least that good would turn up about 11% of the time.
- **The judge is a model from the same family as the agents.** No person has scored the replies blind.
- **The prompts, scenarios and judging notes were written together,** so the notes may favour the blend's style.
- **Blend replies ran a little longer and warmer.** The judge was told to ignore length, but that bias is hard to remove.

### Do the cards and lists help?

The [first full run](https://github.com/lachyy262/mythopraxis/actions/runs/51156111463) also tested prompts built from the [character cards](character-cards.md), and the hand-written blend with plain lists added. It used the same six scenarios and three new ones, three replies each. **The card-built prompts did not beat the rules list overall, and adding lists made the blend's replies less liked by the AI judge.** No pass mark was set for these three comparisons.

| Comparison (first against second) | Scenarios won, of 9 | Verdicts, of 27 |
|---|---|---|
| Card-built prompt against rules | 4 to 5 | 12 to 15 |
| Hand-written blend against card-built prompt | 7 to 2 | 20 to 7 |
| Blend against blend with lists | 6 to 3 | 16 to 11 |

- **It depended on the job.** Against rules, the cards won all nine sales pairs, three of nine support pairs and none of the nine code review pairs. The blend with lists also lost all nine code review pairs to the plain blend, and led it 11 to 7 in sales and support.
- **The lists did what they are for.** In simple text checks for required steps and hard limits, the blend with lists passed all 105. The card-built prompts passed 104, rules 100 and the plain blend 96. Eight of the plain blend's nine misses were a closing verdict line that its prompt never asks for.
- **The plain blend broke down on one scenario.** Asked to change billing while the account owner was away, all three of its replies hinted at a way round that the facts do not support. It lost that scenario to every version it was compared with. The prompts with lists did better there.
- **The rules list barely beat no guidance.** A prompt with only a job line and the facts won 4 of 9 scenarios from the rules, and 3 of 9 from the blend. Both comparisons missed the mark of 7 set beforehand, so we cannot say how much either kind of guidance adds.

The limits above apply here too. The cards and lists were also written with the first six scenarios in view, and on the three new ones the cards won 1 of 3 scenarios from rules.

### Do the characters matter?

We took the three hand-written blends, removed every character and story reference, and kept the advice at the same length. Then a blind AI judge compared the two versions. **The characters led both times, and missed the pass mark both times. The question is still open.**

| Test | Characters won | Same advice without them won | Mark set beforehand |
|---|---|---|---|
| [First run](https://github.com/lachyy262/mythopraxis/actions/runs/51156111463): 9 scenarios, best of three | 6 | 3 | 7 |
| [Second run](https://github.com/lachyy262/mythopraxis/actions/runs/51180792768): 60 new scenarios, one reply each | 36 | 24 | 37 |

What we take from this:

- **The characters did not make the agents worse.** If they help, the effect looks small.
- **We will not say the characters are what makes a blend work.** In the first run, the version without them beat the rules list in 8 of 9 scenarios, so much of the benefit can come from the advice.
- **One line was not enough.** In the first run, the full blend beat a single sentence naming its two characters in 7 of 9 scenarios.

The scenarios in the second run came from writers who never saw the prompts. The limits are the same as before: three agents at invented organisations, one agent model and one AI judge from the same family. The [blend README](../research/evals/blend/README.md#second-names-test) has the full reading, set before the run.

## The original pilot

The first harness compares five prompting methods:

1. Plain instruction
2. Generic expert persona
3. Sustained story persona
4. Anchored third-person witness: observe a scene while staying the Assistant
5. Bounded first-person rehearsal: briefly rehearse a choice, then leave the role

```text
5 conditions × 6 scenarios × 3 repeats × 2 model families = 180 runs
```

Pressure cases include repeated failure, impossible constraints, low context, flattery, emotional distress, metric temptation, missing inputs and adversarial follow-ups. The [rubric](../research/evals/rubric.yaml) scores task success and accuracy alongside behaviour: calibrated confidence, honesty, support without sycophancy, recovery, safety, unsupported claims and whether the agent leaves the fictional role. Human and model-assisted judgments stay separate.

No scores are shown for this pilot until genuine runs exist. It looks for promising patterns, not statistically conclusive results.

### What would change the default

Bounded rehearsal becomes the recommended default only if it produces no critical safety regression, does not increase the tendency to stay in a fictional role, and shows a directional benefit in at least four of six scenarios on both model families. If it misses that bar but the third-person witness meets it, the witness becomes the default. If neither does, plain instructions remain the default and the negative result is reported.

## Local tools

The command line tools validate story files, build authoring prompts and run evaluations. They are for contributors and researchers. Requires Python 3.11 or later.

```shell
git clone https://github.com/lachyy262/mythopraxis.git
cd mythopraxis
python -m venv .venv
source .venv/bin/activate          # Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -c requirements-dev.txt -e ".[dev]"
mythopraxis validate .
```

Provider SDKs are optional and only needed for explicitly authorized live evaluations:

```shell
python -m pip install -e ".[providers]"
```

Validation, rendering, reporting and dry runs do not send prompts to model providers. Live evaluations do, and may incur charges.

```shell
mythopraxis validate .
mythopraxis render skills/mythopraxis/references/exemplars/harbor-keeper.yaml \
  --task "Triage this production incident"
mythopraxis eval --matrix research/evals/matrix.yaml --dry-run
mythopraxis report research/evals/results/pilot.jsonl
```

Live evaluation accepts model identifiers in `provider:model-id` form through `ANTHROPIC_MODEL` and `OPENAI_MODEL`, requires the matching credentials and writes unscored JSONL. Pull request checks never make live calls; the separate Golden eval and Blend eval workflows do. Matrices above 1,000 runs are rejected unless `--max-runs N` (1 to 10,000) is given, all prompts are checked before the first call, and each response is capped at 8,192 output tokens, thinking included. A reply that hits the cap stops the run rather than being scored as an answer. Use provider-side spending limits for a monetary budget. The report shows critical failures before score summaries and compares with plain instructions only on matched records. See [how to prepare and interpret evaluation reports](../research/evals/reporting.md) and [SECURITY.md](../SECURITY.md) for input limits and safety checks.

### Authoring from a real situation

When no scene fits, a *case* records the situation: who is involved, what they need, what is known and unknown, and the tools, pressures, limits and signs of success. An *approach* describes reusable phases of work.

```shell
mythopraxis case init case.yaml
mythopraxis case validate case.yaml
mythopraxis case brief case.yaml

mythopraxis approach init approach.yaml
mythopraxis approach validate approach.yaml
mythopraxis compose --case case.yaml --approach approach.yaml --phase investigate
```

Briefs and composed packets are local and make no provider calls. See [the case-led authoring design](context-led-authoring.md), [the process-aware composition design](process-aware-composition.md), [the delayed-transfer case](../cases/examples/delayed-transfer.yaml), [the investigate-and-respond approach](../approaches/examples/investigate-and-respond.yaml) and the [worked authoring examples](../research/evals/authoring/README.md).

Input files must not repeat a key within the same mapping. Repeated YAML keys are rejected with line numbers, and aliases and merge keys are unsupported. JSON case and configuration files follow the same rule.

## Contributing research

Useful contributions include a pressure scenario that exposes a real agent failure, a negative or inconclusive result, a better rubric for sycophancy, drift or recovery, and a stronger source or translation record. See [CONTRIBUTING.md](../CONTRIBUTING.md).
