# CALDO validation scripts

Run from the root of the full CALDO repository (Python 3.9+, no external packages):

```bash
python scripts/build_and_validate.py --write
python scripts/build_and_validate.py --check
```

`--write` reads four `metadata/caldo_*_metadata.txt` files plus four `data/raw/caldo_*_raw.txt` files and writes five JSON indexes into `data/structured/`. `--check` recomputes them in memory and fails if any stored JSON differs.

The scripts never change the raw transcripts or metadata source TXT files.

Validation is structural, **not historical fact checking or model re-evaluation**.
