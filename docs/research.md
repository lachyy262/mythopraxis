# Research

Mythopraxis makes a bet: an agent built from a story keeps its judgment better than one built from rules alone when the instructions run out. This page is where that bet is tested. It covers what we claim and do not claim, the reading behind the method, the evaluation harness and the local tools for authors and researchers.

The [README](../README.md) is the place to start if you want to build an agent. You do not need anything on this page to use the skill.

## What we claim, and what we do not

Mythopraxis keeps a public [claims register](../research/claims-register.md) that separates research findings from interpretations and ideas still under test.

| Claim | Status |
|---|---|
| Emotion-related activation steering changed behavior in the studied setup | **Established within scope** |
| Those directions prove persistent subjective feeling | **Falsified or unsupported** |
| Bounded narrative rehearsal improves behavior safely | **Hypothesis** |
| Balanced pairs of qualities outperform single qualities | **Hypothesis** |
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

The first test asks the product question directly: for the same agent, does a blend beat a well-written rule list when the rules collide? It covers a sales, a support and a code-review agent, each with a rules prompt and a blend prompt, six scenarios (one the rules cover and one where they collide, per agent) and a blind pairwise judge on five judgment dimensions. It lives in `research/evals/blend/`. Results will be published here when the runs are done.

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

No benchmark scores are shown until genuine runs exist. The pilot looks for promising patterns, not statistically conclusive results.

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

Live evaluation accepts model identifiers in `provider:model-id` form through `ANTHROPIC_MODEL` and `OPENAI_MODEL`, requires the matching credentials and writes unscored JSONL. CI never makes live calls. Matrices above 1,000 runs are rejected unless `--max-runs N` (1 to 10,000) is given, all prompts are checked before the first call, and each response is capped at 2,048 output tokens. Use provider-side spending limits for a monetary budget. The report shows critical failures before score summaries and compares with plain instructions only on matched records. See [how to prepare and interpret evaluation reports](../research/evals/reporting.md) and [SECURITY.md](../SECURITY.md) for input limits and safety checks.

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
