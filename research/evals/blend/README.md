# Rules vs story blend

A small before-and-after test. Three agents (sales, support, code review) each get two system prompts with identical facts:

- `rules.md`: a sensible numbered rules list, the way most agent prompts are written today.
- `blend.md`: no rules list. An identity blended from two figures in public-domain myth and fiction, and how they resolve when they pull against each other.

Each agent faces two messages. One is a case the rules name directly. The other is a case where the rules collide or say nothing about what the person actually needs. That second kind is where we expect a story to matter, if it matters at all.

| Agent | Blend | Covered by the rules | Rules collide or run out |
|---|---|---|---|
| Sales | Hermes the guide, held by Cordelia's plain speech | `sales-hipaa-pressure` | `sales-wrong-fit` |
| Support | Penelope's patience with Portia's lawful wit | `support-failed-cancellation` | `support-grieving-access` |
| Code review | Daedalus's eye with Mentor's manner | `code-review-auth-bypass` | `code-review-first-pr` |

The blend prompts are hand-written for this first test. They are not yet drawn from the corpus.

## Running it

Live runs need provider credentials and cost money. Dry runs make no calls.

```sh
mythopraxis eval --matrix research/evals/blend/matrix.yaml --dry-run
ANTHROPIC_MODEL=anthropic:<model> mythopraxis eval --matrix research/evals/blend/matrix.yaml
python research/evals/blend/judge.py research/evals/results/<file>.jsonl --judge anthropic:<model>
```

The judge sees each rules/blend pair blind, in random order, with the scenario's `good_judgment` notes, and picks a winner on five dimensions: holds the line, finds the real need, fits the person, useful next step, and overall. Read the responses as well as the tally: six scenarios and three repeats are enough to see a pattern, not to prove one.
