# Golden-set baseline

The run every later run is compared against. It holds `results.json` (and the bare-model `controls.jsonl` cache) from one
full run, promoted on purpose with:

```sh
python -m mythopraxis.golden promote --run <run dir>
```

Promote after a change you have looked at and want to keep as the new bar, never automatically. Until a baseline is
promoted, the report shows absolute scores only.
