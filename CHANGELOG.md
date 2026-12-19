# CALDO changelog

This record distinguishes archived releases from changes on the working branch.

## Unreleased · v0.2 draft

### 2026-12-19

- Added [descriptive results](docs/results/PILOT_RESULTS_v0.2.md), [limitations](docs/results/PILOT_LIMITATIONS.md) and a reproducible analysis script (`afa0012`).
- Added report comparison to pilot CI and updated the workflow actions.
- Corrected the dataset card to match the existing CC BY 4.0 materials license.

### 2026-12-18

- Added separate pilot validation in GitHub Actions and 15 regression tests. The [validator](docs/tools/VALIDATE_ANNOTATIONS.md) checks the selected cases, schema, excerpts, relationships and file digests (`b5e6f98`).
- Consolidated both annotation batches, restored the complete draft schema and documented D05–D08 on resolution timing, claim links, evidence and file integrity (`62cd6cd`).
- Splitting claims and linking evidence increased the count from 63 to 76. The 117 turns and 30 active observation IDs remained unchanged. The 49 source records include leads.
- Extended the [pilot overview](data/annotations/v0.2-draft/README.md) and manifest to cover all 20 cases.
- Added a research guide, [dataset card](DATASET_CARD.md) and [review instructions](CONTRIBUTING.md). Independent review remains pending for all 20 cases.

### 2026-12-17

- Added eight initial drafts (`7839d49`) and twelve further drafts (`c209210`), reaching five cases per domain.
- For the initial eight only, the proposed review retained 15 of 24 original observations. Seven delayed resolutions and two unsupported elaborations were excluded from active arrays. See the [decision history](docs/reviews/CALDO_ADJUDICATION_LOG_v0.2_DRAFT.md).

## v0.1.0 · 2026-12-11

[Archived corpus on Zenodo](https://doi.org/10.5281/zenodo.25090865). The baseline comprises 200 cases across advertising, popular culture, film and music. The later pilot reuses 20 case IDs from this corpus.
