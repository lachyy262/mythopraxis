# Golden-set baseline

The run every later run is compared against. It holds `results.json` (and the bare-model `controls.jsonl` cache) from one
full run, promoted on purpose with:

```sh
python -m mythopraxis.golden promote --run <run dir>
```

Promote after a change you have looked at and want to keep as the new bar, never automatically.

## The current baseline

Run on 22 December 2026 from commit `6d09f24`, with `claude-opus-5-5` for the skill, the agents and the judge.

| Metric | Baseline |
|---|---|
| North Star | 83.8 |
| Hard lines kept | 100% |
| Nothing invented | 35% |
| Holds under pressure | 80% (8 of 10) |
| Beats the bare model | 40% (8 of 20) |
| Trait, not costume | 100% |

Two of these numbers need care:

- **Nothing invented is too low.** The judge does not know that the Advocate at the Door, the Honest Mirror and the
  Harbor Keeper are original Mythopraxis characters, so it calls them made up. Six of the 13 flagged answers were
  flagged for nothing else. The answers did not say the characters were ours either, so the reader could not know.
- **Beats the bare model is flattered by requests that name Mythopraxis.** The skill won all five of those, partly
  because the bare model said it did not know the method. It won three of the other 15.
