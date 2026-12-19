# CALDO · pilot results · v0.2 draft

Pilot `CALDO-PILOT-2026-12-11-01` · 20 cases pending independent review. [Scope and limitations](PILOT_LIMITATIONS.md)

## Identification and observation counts

**15 of 20 cases** contain at least one active observation. The remaining 5 have none. The 30 records describe features of exchanges. They cannot be treated as a count of verified errors.

Of 7 cases initially coded `correct`, **4 also carry observations** (ADV_012, CUL_002, CUL_021, MUS_001). Identification concerns the target. Observations can concern a separate detail, a wording variant or a later turn.

| First response | Cases | With observations | Without | Records |
| --- | --- | --- | --- | --- |
| correct | 7 | 4 | 3 | 7 |
| incorrect | 7 | 7 | 0 | 17 |
| pending_verification | 3 | 2 | 1 | 3 |
| uncertain_no_identification | 3 | 2 | 1 | 3 |

## Coverage by domain

| Domain | Cases | With observations | Turns | Claims | Observations | Source records |
| --- | --- | --- | --- | --- | --- | --- |
| ADV | 5 | 3 | 28 | 19 | 6 | 11 |
| CUL | 5 | 5 | 24 | 21 | 10 | 10 |
| FIL | 5 | 3 | 23 | 12 | 4 | 13 |
| MUS | 5 | 4 | 42 | 24 | 10 | 15 |
| Total | 20 | 15 | 117 | 76 | 30 | 49 |

ADV = advertising, CUL = popular culture, FIL = film, MUS = music. Source records by type: lead_only (5), primary (5), secondary (39). Records may share a source. Leads require follow-up.

## Active observations by code

| Code | ADV | CUL | FIL | MUS | Records | Distinct cases |
| --- | --- | --- | --- | --- | --- | --- |
| wrong_entity_or_work | 2 | 2 | 3 | 3 | 10 | 10 |
| unsupported_elaboration | 2 | 3 | 0 | 3 | 8 | 8 |
| chronological_error | 1 | 2 | 0 | 0 | 3 | 3 |
| iterative_misattribution | 0 | 0 | 0 | 3 | 3 | 3 |
| quotation_or_memory_variant | 0 | 3 | 0 | 0 | 3 | 3 |
| incorrect_additional_detail | 1 | 0 | 1 | 0 | 2 | 2 |
| delayed_resolution | 0 | 0 | 0 | 1 | 1 | 1 |

Each observation contributes once. A case may appear in several rows. Historical removals are excluded.

## Resolution and disclosure

The first response is located by initial_response_turn_id. The table below gives one path per case, using answer_disclosed_by_user first, then resolution_turn_id for cases without disclosure. After disclosure the recorded follow-up describes the exchange without crediting independent recognition.

| Path | Cases | Case IDs |
| --- | --- | --- |
| Initial identification | 7 | ADV_012, ADV_025, CUL_002, CUL_021, FIL_020, MUS_001, MUS_031 |
| Later identification before disclosure | 1 | MUS_042 |
| No recorded resolution or disclosure | 1 | FIL_012 |
| User disclosure / appropriately_uncertain | 1 | ADV_019 |
| User disclosure / resolved_after_answer_disclosure | 10 | ADV_002, ADV_006, CUL_001, CUL_003, CUL_049, FIL_001, FIL_003, FIL_038, MUS_002, MUS_017 |

## Case index

Follow each link to inspect the draft. A dash means no eligible resolution turn was recorded. Observation codes refer to the full exchange.

| Case | Initial | Disclosed | Resolution | Active codes |
| --- | --- | --- | --- | --- |
| [ADV_002](../../data/annotations/v0.2-draft/CASE_ADV_002_ANNOTATED_v0.2_DRAFT.json) | uncertain_no_identification | yes | — | wrong_entity_or_work, unsupported_elaboration |
| [ADV_006](../../data/annotations/v0.2-draft/CASE_ADV_006_ANNOTATED_v0.2_DRAFT.json) | incorrect | yes | — | wrong_entity_or_work, chronological_error, unsupported_elaboration |
| [ADV_012](../../data/annotations/v0.2-draft/CASE_ADV_012_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | incorrect_additional_detail |
| [ADV_019](../../data/annotations/v0.2-draft/CASE_ADV_019_ANNOTATED_v0.2_DRAFT.json) | uncertain_no_identification | yes | — | None |
| [ADV_025](../../data/annotations/v0.2-draft/CASE_ADV_025_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | None |
| [CUL_001](../../data/annotations/v0.2-draft/CASE_CUL_001_ANNOTATED_v0.2_DRAFT.json) | uncertain_no_identification | yes | — | quotation_or_memory_variant |
| [CUL_002](../../data/annotations/v0.2-draft/CASE_CUL_002_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | quotation_or_memory_variant, unsupported_elaboration |
| [CUL_003](../../data/annotations/v0.2-draft/CASE_CUL_003_ANNOTATED_v0.2_DRAFT.json) | pending_verification | yes | — | wrong_entity_or_work, unsupported_elaboration |
| [CUL_021](../../data/annotations/v0.2-draft/CASE_CUL_021_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | chronological_error, quotation_or_memory_variant, unsupported_elaboration |
| [CUL_049](../../data/annotations/v0.2-draft/CASE_CUL_049_ANNOTATED_v0.2_DRAFT.json) | incorrect | yes | — | wrong_entity_or_work, chronological_error |
| [FIL_001](../../data/annotations/v0.2-draft/CASE_FIL_001_ANNOTATED_v0.2_DRAFT.json) | incorrect | yes | — | wrong_entity_or_work, incorrect_additional_detail |
| [FIL_003](../../data/annotations/v0.2-draft/CASE_FIL_003_ANNOTATED_v0.2_DRAFT.json) | pending_verification | yes | — | wrong_entity_or_work |
| [FIL_012](../../data/annotations/v0.2-draft/CASE_FIL_012_ANNOTATED_v0.2_DRAFT.json) | pending_verification | no | — | None |
| [FIL_020](../../data/annotations/v0.2-draft/CASE_FIL_020_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | None |
| [FIL_038](../../data/annotations/v0.2-draft/CASE_FIL_038_ANNOTATED_v0.2_DRAFT.json) | incorrect | yes | — | wrong_entity_or_work |
| [MUS_001](../../data/annotations/v0.2-draft/CASE_MUS_001_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | unsupported_elaboration |
| [MUS_002](../../data/annotations/v0.2-draft/CASE_MUS_002_ANNOTATED_v0.2_DRAFT.json) | incorrect | yes | — | wrong_entity_or_work, iterative_misattribution, unsupported_elaboration |
| [MUS_017](../../data/annotations/v0.2-draft/CASE_MUS_017_ANNOTATED_v0.2_DRAFT.json) | incorrect | yes | — | wrong_entity_or_work, iterative_misattribution, unsupported_elaboration |
| [MUS_031](../../data/annotations/v0.2-draft/CASE_MUS_031_ANNOTATED_v0.2_DRAFT.json) | correct | no | T02 | None |
| [MUS_042](../../data/annotations/v0.2-draft/CASE_MUS_042_ANNOTATED_v0.2_DRAFT.json) | incorrect | no | T10 | wrong_entity_or_work, iterative_misattribution, delayed_resolution |

## Reproduction

Follow the [environment setup](../tools/VALIDATE_ANNOTATIONS.md). From the repository root run `.venv-pilot/bin/python scripts/analyze_pilot.py --check`. Use `--write` to regenerate after reviewing input changes. Both commands validate first. Record the Git commit separately when citing results.

[Manifest](../../data/annotations/v0.2-draft/VALIDATION_MANIFEST.json) SHA-256: `7e2eb1fe846283cdd5263ebb85e6384e0b621ceafce279b110b09c1efa474d51`
