# CALDO validation scripts

For the corpus builder only, run from the root of the full CALDO repository (Python 3.9+, no external packages):

```bash
python scripts/build_and_validate.py --write
python scripts/build_and_validate.py --check
```

`--write` reads four `metadata/caldo_*_metadata.txt` files plus four `data/raw/caldo_*_raw.txt` files and writes five JSON indexes into `data/structured/`. `--check` recomputes them in memory and fails if any stored JSON differs.

The scripts never change the raw transcripts or metadata source TXT files.

Validation is structural, **not historical fact checking or model re-evaluation**.

## Pilot tools

Use the [pilot environment](../docs/tools/VALIDATE_ANNOTATIONS.md) for v0.2 drafts and [results](../docs/results/PILOT_RESULTS_v0.2.md). The [earlier experimental utilities](../docs/tools/PILOT_TOOLS.md) use the v0.1 schema. Their comparison and smoke test require separate unpublished provisional inputs.
