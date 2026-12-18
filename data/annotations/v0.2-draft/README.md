# CALDO — v0.2-draft pilot annotations (20 cases)

**Updated 2026-12-18** · Pilot `CALDO-PILOT-2026-12-11-01`

All 20 selected cases have an LLM-assisted draft annotation. **Independent review is pending for all 20 cases** (`review.review_status` = `pending`).

Each `CASE_*_ANNOTATED_v0.2_DRAFT.json` file covers one conversation. The annotations preserve the original RAW transcripts and earlier provisional files. The source corpus remains at v0.1.0.

## Pilot coverage

| Domain | Cases | Turns | Claims | Active observations |
| --- | ---: | ---: | ---: | ---: |
| Advertising (ADV) | 5 | 28 | 19 | 6 |
| Popular culture (CUL) | 5 | 24 | 21 | 10 |
| Film (FIL) | 5 | 23 | 12 | 4 |
| Music (MUS) | 5 | 42 | 24 | 10 |
| **Total** | **20** | **117** | **76** | **30** |

Counts reflect the entries in each file’s `turns`, `claims` and `observations` arrays. Fifteen cases contain at least one active observation. Five contain none.

## Interpreting the counts

An observation describes a feature of the exchange. Several observations can concern the same claim, and some record wording variants or later identification. For example, in [MUS_042](CASE_MUS_042_ANNOTATED_v0.2_DRAFT.json), the model names four incorrect performers before identifying the band after several hints. The annotation records both the repeated misattribution and the later resolution.

**The 30 observations cannot be counted as 30 verified errors.** The pilot uses a purposive selection of five cases per domain to test the annotation protocol. These counts do not estimate model accuracy across the 200-case corpus.

## Revision history

The first eight cases were revised from `CASE_*_ANNOTATED_PROVISIONAL.json` files. They contain 61 turns. Of 24 original observations, the draft retains 15 and proposes removing nine from the active arrays (seven `delayed_resolution` and two `unsupported_elaboration`). The original observation IDs and the reasons for removal remain available in `review.adjudication_decisions`. The `iterative_misattribution` records distinguish `persistence` in MUS_002 from `replacement` in MUS_017.

The remaining 12 cases add 56 turns and 15 active observations. The removal counts above apply only to the first eight cases.

## Consolidation on 2026-12-18

The pilot now contains 76 claim records (previously 63). Splitting claims and linking evidence did not change the 117 turns or the 30 active observation IDs. The 49 source records include documentary leads. Each of the 20 cases is still pending independent review.

## Validation and evidence

All 20 draft files passed validation against the [draft annotation schema](../../../schemas/ANNOTATION_SCHEMA_v0.2_DRAFT.json). Their case IDs are unique and match the pilot selection, with five cases in each domain.

The [validation manifest](VALIDATION_MANIFEST.json) covers all 20 files. Each record contains the full RAW file digest and the individual case-block digest. See [D05–D08](../../../docs/methodology/ANNOTATION_PROTOCOL_v0.2_DRAFT.md) and [the decision log](../../../docs/reviews/CALDO_ADJUDICATION_LOG_v0.2_DRAFT.md) for the consolidation rules.

Schema validation checks structure. Historical claims, quotations and source attributions still require independent review. Consult each case’s verification notes and source limitations, and revisit and archive evidence URLs before a stable release.
