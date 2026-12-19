# CALDO dataset card

**Cultural Anchor Loss Domain Observatory** · Alejandro Remeseiro Fernández · 18 December 2026

CALDO records Spanish-language exchanges in which a user asks a language model to identify references from Spanish popular culture. It preserves the sequence of guesses, hints, corrections and qualifications. Researchers can use it to study how a response changes as the user supplies information.

## Scope and sampling

| Domain | Corpus cases | Pilot cases | Turns | Claims | Active observations |
| --- | ---: | ---: | ---: | ---: | ---: |
| Advertising (ADV) | 50 | 5 | 28 | 19 | 6 |
| Popular culture (CUL) | 50 | 5 | 24 | 21 | 10 |
| Film (FIL) | 50 | 5 | 23 | 12 | 4 |
| Music (MUS) | 50 | 5 | 42 | 24 | 10 |
| **Total** | **200** | **20** | **117** | **76** | **30** |

The last three columns count records in the pilot only. Both selections were purposive. The researcher fixed pilot membership before formal coding, after reading material and seeing some outcomes. The [selection record](docs/methodology/PILOT_SELECTION.md) documents that earlier stage. Its descriptions explain inclusion and may differ from later coding.

The pilot tests whether the rules work across different kinds of exchanges. Equal domain sizes do not make the cases representative. Avoid estimating prevalence, ranking models or inferring causes from these counts.

## From transcript to observation

1. Locate a case by ID in the [structured corpus](data/structured/) and its domain file in [RAW](data/raw/). For example, search for `===CASE_MUS_042_START===` and its matching end marker in [the music transcript](data/raw/caldo_MUS_raw.txt). Read preceding context when relevant.
2. Open [the corresponding annotation](data/annotations/v0.2-draft/CASE_MUS_042_ANNOTATED_v0.2_DRAFT.json). A turn records a speaker contribution. One turn can contain several separately assessable claims.
3. Follow the proposed performer names and the hints up to T10. The eventual artist identification and the earlier repeated misattribution describe different features of the same exchange. Record what the user had revealed before crediting an identification.
4. Check the linked evidence for each claim. Use the [working catalogues](metadata/) as starting points. A transcript establishes what someone said. Verifying a quotation, date or attribution requires separate evidence.

## Annotation and review status

Pilot `CALDO-PILOT-2026-12-11-01` uses the [v0.2 draft protocol](docs/methodology/ANNOTATION_PROTOCOL_v0.2_DRAFT.md) and [schema](schemas/ANNOTATION_SCHEMA_v0.2_DRAFT.json). The [decision log](docs/reviews/CALDO_ADJUDICATION_LOG_v0.2_DRAFT.md) records proposed revisions. All 20 drafts received LLM assistance and remain pending independent review. No inter-annotator agreement estimate follows from this process.

Fifteen cases have active observations. Five have none. An observation can describe a wording variant or a later resolution. An empty array offers no guarantee that every detail is correct. The 49 source records include leads and may refer to overlapping material. Count them separately from independently verified claims.

## Context and missing material

- The film transcript opens with instructions allowing speculation before the first case marker. Those instructions may influence early responses.
- The music transcript records a gap of roughly 40 minutes of spoken discussion between MUS_006 and MUS_007. Its effect on later answers is unknown.
- ADV_012 refers to images absent from the case text. The recorded retraction alone cannot establish what those images show.
- Sessions may carry information across cases. Treating every case as an independent trial would require evidence of a reset. Model explanations cannot establish internal reasoning.

See the [pilot results](docs/results/PILOT_RESULTS_v0.2.md) and [limitations](docs/results/PILOT_LIMITATIONS.md).

## Reuse and citation

The [validation guide](docs/tools/VALIDATE_ANNOTATIONS.md) explains how to check structure, references, excerpts and file integrity. These checks cannot reproduce the original generation or establish cultural accuracy. Preserve case IDs, record the commit and specify whether an analysis uses original labels or draft observations.

Cite Alejandro Remeseiro Fernández, *Cultural Anchor Loss Domain Observatory (CALDO)*, v0.1.0, Zenodo, [doi:10.5281/zenodo.25090865](https://doi.org/10.5281/zenodo.25090865). For the pilot, also cite the repository revision and draft protocol. See [citation metadata](CITATION.cff) and [license](LICENSE) (CC BY 4.0). Check permissions separately for third-party media and linked sources. Avoid redistributing unnecessary personal information.
