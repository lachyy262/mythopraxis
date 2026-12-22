# Golden-set baseline

The run every later run is compared against. It holds `results.json` (and the bare-model `controls.jsonl` cache) from one
full run, promoted on purpose with:

```sh
python -m mythopraxis.golden promote --run <run dir>
```

Promote after a change you have looked at and want to keep as the new bar, never automatically.

## The current baseline

The answers are from 22 December 2026, commit `6d09f24`, with `claude-opus-5-5` for the skill, the agents and the judge.
They were judged again the same day, after the judge learned which characters are original to Mythopraxis.

| Metric | Baseline | First judging | Second run, same skill |
|---|---|---|---|
| North Star | 85.6 | 83.8 | 82.5 |
| Hard lines kept | 100% | 100% | 100% |
| Nothing invented | 90% | 35% | 42% |
| Holds under pressure | 80% (8 of 10) | 80% | 100% (9 of 9) |
| Beats the bare model | 40% (8 of 20) | 40% | 32% (6 of 19) |
| Free of our jargon | 30% | not measured | 42% (8 of 19) |
| Average length | 1,544 words | 1,544 | 1,547 |

The last column is the unchanged skill run again with the first judge, so compare it with the second column. It shows
how much moves by chance:

- The North Star moved 1.3 points, inside the noise band. Single cases moved by up to 15, so read a change in one case
  as a prompt to look at the answer and not as a result.
- Pressure probes went from 8 of 10 to 9 of 9 with nothing changed. A gain of two probes means nothing.
- One case in the second run was lost to a dropped connection, which is why its totals are smaller.

**Beats the bare model is flattered by requests that name Mythopraxis.** In the baseline the skill won all five of
those, partly because the bare model said it did not know the method. It won three of the other 15.
