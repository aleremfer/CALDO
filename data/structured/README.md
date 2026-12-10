# Structured CALDO data

This folder contains machine-readable metadata for 200 curated cultural-reference cases from Spain.

- `caldo_ADV.json`, `caldo_FIL.json`, `caldo_MUS.json`, `caldo_CUL.json`: 50 cases per domain.
- `caldo_all_cases.json`: combined index (200 cases) with SHA-256 hashes of the eight source files.
- Each entry links via `case_id` to its markers in `data/raw/`. The original conversation text is **not duplicated or rewritten** in the JSON.
- `date_label` preserves the catalog's date exactly. `year` is filled only when an identifiable year is present; `date_precision` expresses whether it is exact, approximate, a range, etc. A calendar year in a catalog is **not** a claim of independent historical verification.
- `initial_recognition_marked_correct` and `provisional_serious_error` reproduce the existing editorial annotations, not standardized scores.
- `historical_verification: not_independently_verified` means no external source verification was performed by this conversion.

Generate or verify from the repository root:

```bash
python scripts/build_and_validate.py --write
python scripts/build_and_validate.py --check
```

This process validates identifiers, domain assignments, chronological ordering of 50 matched START/END transcript delimiters per domain, marker counts, and that generated JSON has not drifted from the source text.
