# CALDO — v0.2-draft pilot annotations (8 cases)

**Status:** LLM-assisted proposed revision, not independently adjudicated. Date: 2026-12-17.

This directory contains 8 per-case annotations derived from the unmodified `CASE_*_ANNOTATED_PROVISIONAL.json` inputs. These are new outputs, not replacements of any RAW or provisional annotation. The original source corpus remains v0.1.0.

- 61 turn records, 24 original descriptive observations.
- 9 proposed removals from the active observation arrays (7 `delayed_resolution`, 2 `unsupported_elaboration`).
- 15 proposed active observations; **they are not 15 verified errors**.
- Removed records are preserved as crosswalks in `review.adjudication_decisions`. Observation IDs are retained without renumbering.
- `iterative_misattribution` records `persistence` for MUS_002 and `replacement` for MUS_017.
- Some independently inspected sources are entered as evidence with explicit limitations. Remaining historical assertions are pending.
- All cases validate against `schemas/ANNOTATION_SCHEMA_v0.2_DRAFT.json`, with additional internal reference checks and SHA-256 matches against local four-domain RAW files.

**Important:** `review.review_status` remains `pending`, and all decisions are `proposed_llm_assisted`. Structural checks and self-review are not independent annotation.

See `VALIDATION_MANIFEST.json` for per-file SHA-256 values, source correspondence and counts. Evidence URLs should be archived and revisited before a stable release.
