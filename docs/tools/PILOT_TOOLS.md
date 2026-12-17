# CALDO — experimental pilot utilities

**Status (2026-12-16):** experimental tooling for preparing and comparing a manually annotated subset of the CALDO corpus. These tools do **not** establish factual correctness, estimate population error rates, or validate the observational taxonomy.

## Files

- `scripts/prepare_pilot.py`: extracts case transcripts from four immutable RAW files, makes initially **unannotated** schema-valid case JSON records, and writes matching transcript excerpts.
- `scripts/compare_annotations.py`: validates and compares existing, provisionally annotated case JSONs. **No automatic labels are assigned**.
- `scripts/smoke_test_tools.py`: checks the two utilities in a disposable temporary copy when the required eight provisional annotations are available locally.
- `requirements.txt`: Python dependency `jsonschema>=4.18,<5` (the tested environment used a Python 3 interpreter with JSON Schema Draft 2020-12 support).

## Expected layout

From the repository root, provided the following already exist:

```text
scripts/prepare_pilot.py
scripts/compare_annotations.py
scripts/smoke_test_tools.py
schemas/ANNOTATION_SCHEMA.json
templates/CASE_TEMPLATE.json
data/raw/caldo_ADV_raw.txt
data/raw/caldo_FIL_raw.txt
data/raw/caldo_MUS_raw.txt
data/raw/caldo_CUL_raw.txt
```

The local, **unpublished provisional** annotations used in testing were stored at `annotations/CASE_*_ANNOTATED_PROVISIONAL.json`. This `annotations/` folder is not a requirement for `prepare_pilot.py`, but `compare_annotations.py` needs an explicit directory of annotated cases. Do **not** confuse the four blank records under `output/annotations/` with the eight manually annotated JSON files.

## Environment

Linux / macOS, from the **repository root** (not from `scripts/`):

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

## Preparing initial records (only on a clean output directory)

```bash
.venv/bin/python scripts/prepare_pilot.py
```

This prepares **four default cases**, not the entire 20-case pilot; use `--cases CASE_...` to select other case IDs. Results go to `output/annotations/`, `output/extracted_cases/` and `output/pilot_manifest.json`.

**CAUTION:** do not run `prepare_pilot.py --force` in a working directory containing annotations you want to keep. It replaces prepared generated files. The tool refuses overwrite without `--force`.

## Comparing independently prepared provisional annotations

With local annotated JSONs in `annotations/`:

```bash
.venv/bin/python scripts/compare_annotations.py --annotations-dir annotations
```

The tool writes five descriptive outputs under `output/comparison/`: `pattern_matrix.csv`, `case_summary.csv`, `review_flags.csv`, `comparison_report.md`, and `comparison_summary.json`.

The compare tool refuses to overwrite existing comparison reports unless `--force` is given. That flag affects **comparison reports only**; original transcripts, schema, and annotations remain unchanged.

**Scope of current pilot:** the tested private inputs produced 8 cases, 61 turns and 24 provisional observations. These are counts of exploratory annotations, **not** verified historical mistakes or representative incidence rates. Descriptors with zero observations are merely not annotated.

## Local smoke test (requires all eight provisional case files)

```bash
.venv/bin/python scripts/smoke_test_tools.py
```

The test automatically finds local annotated JSONs in `annotations/`, falling back to `output/annotations/`, and runs in a temporary directory. If no eight provisionally annotated case files are available, this test cannot run; it is **not** a public, self-contained corpus test. Use `--annotations-dir` for an alternate location. A successful test does not imply scientific validation.

## Data and release boundaries

- Do not silently add private/local annotations, generated `output/` reports, the virtual environment, or backup copies to the repository.
- Preserve any already tracked RAW corpus and documented checksums.
- The draft `TAXONOMY_REVIEW_v0.2_DRAFT.md` is **not part of this publication package**: its proposed changes have not been approved and are not implemented in the JSON Schema.
- The current `ANNOTATION_SCHEMA.json` and `ANNOTATION_PROTOCOL.md` remain unchanged; Zenodo v0.1.0 remains unchanged.
- Any later publication of annotated cases requires further source verification, human review and a clearly specified validation process.
