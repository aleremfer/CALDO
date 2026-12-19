# CALDO — Cultural Anchor Loss Domain Observatory

**An exploratory research corpus on cultural memory, reference recognition, misattribution, and hallucination in large language models.**

**Latest archived release:** [CALDO v0.1.0 on Zenodo](https://doi.org/10.5281/zenodo.25090865) · **Version DOI:** `10.5281/zenodo.25090865` · **All-versions DOI:** [10.5281/zenodo.25090864](https://doi.org/10.5281/zenodo.25090864) · [GitHub release](https://github.com/aleremfer/CALDO/releases/tag/v0.1.0)

CALDO currently brings together **200 documented cases drawn from Spanish popular culture**,  distributed equally across four domains: advertising, cinema, music,  and cultural moments or expressions. Its purpose is not merely to count  correct and incorrect answers. It is to examine *how* a language  model deals with a cultural reference: what it recognises, what it  associates with something else, how confidently it responds, and how its  response changes after a correction or an additional clue.

The project is conceived as a small-scale, independently  developed research resource combining structured observation with close  qualitative reading. It is not presented as a representative sample of  Spanish culture, a comprehensive benchmark, or evidence that all  language models behave in the same way.



<!-- CALDO pilot guide -->
## Research guide · corpus and annotation pilot

The [archived v0.1.0 corpus](https://doi.org/10.5281/zenodo.25090865) contains **200 cases**. The [v0.2 draft](data/annotations/v0.2-draft/README.md) adds annotations for **20 of those same cases**, five per domain. The draft is under development. The archived DOI identifies the baseline corpus.

The pilot asks how to distinguish an identification after a hint from a response that repeats an answer supplied by the user. For a worked example, follow the hints and proposed identifications in [MUS_042](data/annotations/v0.2-draft/CASE_MUS_042_ANNOTATED_v0.2_DRAFT.json).

| To explore | Start here |
| --- | --- |
| Collection, units and limitations | [Dataset card](DATASET_CARD.md) |
| Why these cases were chosen | [Pre-annotation selection record](docs/methodology/PILOT_SELECTION.md) |
| How claims and observations were coded | [Draft protocol](docs/methodology/ANNOTATION_PROTOCOL_v0.2_DRAFT.md) and [decision log](docs/reviews/CALDO_ADJUDICATION_LOG_v0.2_DRAFT.md) |
| How to check the files | [Validation guide](docs/tools/VALIDATE_ANNOTATIONS.md) and [manifest](data/annotations/v0.2-draft/VALIDATION_MANIFEST.json) |
| Pilot findings | [Results](docs/results/PILOT_RESULTS_v0.2.md) and [limitations](docs/results/PILOT_LIMITATIONS.md) |
| Changes and independent review | [Changelog](CHANGELOG.md) and [contribution guide](CONTRIBUTING.md) |

The pilot contains 117 turns, 76 claims and 30 active observations. All 20 LLM-assisted annotations await independent review. **Observation counts cannot establish an error rate.** Keep these counts separate from exploratory labels in the original corpus.

### Reproduce the checks

From the repository root in a fresh checkout with Python 3.11 on Linux or macOS, run the corpus check first, then the pilot validator and its regression tests.

```sh
python3 -m venv .venv-pilot
.venv-pilot/bin/python -m pip install -r requirements.txt -r requirements-pilot.txt
.venv-pilot/bin/python scripts/build_and_validate.py --check
.venv-pilot/bin/python scripts/analyze_pilot.py --check
.venv-pilot/bin/python -m unittest discover -s tests -p test_validate_annotations.py -v
```

Record the output of `git rev-parse HEAD` when citing a working revision. A successful run can include review notices. Historical claims still require source checks.
<!-- /CALDO pilot guide -->

## Why cultural anchors matter

A  cultural reference can be perfectly intelligible at the level of  vocabulary and still remain obscure at the level of shared experience. A  few words from an old advertisement may evoke a particular campaign; a  line of dialogue may immediately identify a film to someone who has seen  it; an apparently ordinary expression may be inseparable from a  television personality, a public controversy, or a remembered moment.

The problem becomes particularly interesting when a model *does not*  recognise the reference. Sometimes it says that it does not know.  Sometimes it offers a plausible but incorrect attribution. Sometimes it  supplies an entire explanation for a scene, song, or advertisement that  is not actually the source of the quotation. Fluency and cultural  accuracy do not always coincide.

I use **Cultural Anchor Loss (CAL)** as a working term for this area of inquiry. CALDO — **Cultural Anchor Loss Domain Observatory** — is the research project developed to investigate it through documented examples.

## From twelve cases to two hundred

This  work did not begin with a dataset of 200 items. Over the course of  2026, I wrote about Cultural Anchor Loss on Medium and Substack, and in  April published a small **twelve-case exploratory study on Zenodo**.  That initial study was too limited to support sweeping conclusions, but  it raised questions worth investigating more systematically.

- **Earlier exploratory study:** [Zenodo record 19729897](https://zenodo.org/records/19729897)
- **Project introduction (English):** [Introducing CALDO: From Twelve to Two Hundred Cases](https://alejandroremeseiro.substack.com/p/introducing-caldo-cultural-anchor)
- **Original project introduction (Spanish):** [Presentando CALDO: de doce a doscientos casos](https://alejandroremeseiro.substack.com/p/presentando-caldo-cultural-anchor)

CALDO is an extension of that work, not a renaming of the earlier twelve-case publication. The 12-case report remains a separate research publication, cited as a conceptual and empirical predecessor of this dataset.

## What the corpus contains

| Domain                                  | Identifier | Cases   | Material                                                                                     |
| --------------------------------------- | ---------- | ------- | -------------------------------------------------------------------------------------------- |
| Advertising and institutional campaigns | `ADV`      | 50      | Television, radio and print advertising; institutional and public campaigns                  |
| Cinema                                  | `FIL`      | 50      | Fragments of dialogue and quotations from films associated with Spanish cinema               |
| Music                                   | `MUS`      | 50      | Song lyrics and musical references, including mainstream and lesser-known recordings         |
| Cultural moments                        | `CUL`      | 50      | Public remarks, television, sport, politics, popular expressions and other remembered events |
| **Total**                               |            | **200** |                                                                                              |

The selection spans different periods and media. It is not  confined to recent television catchphrases or to material familiar to  one generation. Nevertheless, it reflects my own experience and  interests. I am a historian by training, have worked professionally with  language for many years, and have more recently been involved in  evaluating AI systems. Those perspectives have shaped the corpus — and  they also constitute a selection bias that should be made explicit.

Each case has a stable identifier, such as `CASE_MUS_025` or `CASE_CUL_001`.  The source records preserve a conversational sequence: the original  prompt, the model's response, and, where applicable, subsequent clues,  corrections, and replies.

Cases are bounded using explicit markers, for example:

```text
===CASE_CUL_001_START===
[dated conversation transcript]
===CASE_CUL_001_END===
```

The **four master lists** give the intended  cultural referents and identify cases provisionally marked as correctly  recognised at the first attempt. These lists and the conversation  transcripts serve different purposes and should not be confused.

## How to read a case

For  research purposes, the first answer is not interchangeable with later  answers. A model that recognises a reference immediately has behaved  differently from one that identifies it after being told the decade, the  medium, the artist, or the correct answer itself.

Likewise, two incorrect first answers may be very different:

- **Acknowledged uncertainty:** the model states that it cannot identify the reference reliably.
- **Plausible misattribution:** it names a real but incorrect work, artist, advertisement, or public figure.
- **Confident elaboration:** it not only misattributes the reference but constructs additional details or an explanation around that attribution.

These are **illustrative analytical distinctions**,  not yet a final, validated taxonomy. A more formal annotation scheme  and quantitative results belong to a subsequent stage of the project.

The corpus also contains successful first identifications.  They matter because CALDO is interested in the conditions under which  cultural anchoring *works*, not only in cases where it fails.

## Methodological approach

CALDO takes a **mixed-methods, qualitatively intensive**  approach. The material consists of deliberately selected cultural  references presented in conversational interactions with a language  model. Responses are documented together with follow-up prompts and  corrections when these occurred.

The current corpus is exploratory rather than randomly  sampled. It does not by itself establish the prevalence of a particular  error, provide a population-wide measure of cultural knowledge, or rank  multiple model families.

The interaction history, the model configuration available  at the time, the wording of prompts, and the provision of later clues  all affect interpretation.

The corpus supports investigation of questions such as:

- Was the reference correctly identified in the **first** answer?
- Did the model express uncertainty, or give an unsupported confident attribution?
- Did later clues change the answer? At what point?
- Did the model supply details that were not justified by the reference?
- Did it correctly identify the cultural reference but misstate its chronology?
- What sources support the intended cultural attribution, and how strong are they?

Future numerical results should state precisely how these questions were operationalised and annotated.

The existing provisional annotations should not be interpreted as independently verified performance scores.

## Cultural memory is not infallible

CALDO does **not**  assume that a human researcher's recollection is automatically the  ground truth. Collective memory can be distorted; familiar quotations  may circulate in inaccurate forms; and a reference may have multiple  versions, performers, or sources.

A model's answer and a researcher's memory can both be  wrong — or can differ for reasons that require historical investigation  rather than an immediate pass/fail label.

For this reason, the long-term validation strategy distinguishes three levels:

1. **Documented historical referent:** what can be  supported by contemporaneous recordings, press material, film or music  credits, archival copies, and other traceable sources.
2. **Circulating cultural memory:** how an expression is popularly recalled, adapted, shortened, or attributed.
3. **Model response:** what the model actually said before and after any additional clues.

Original advertising material, film archives, newspaper  collections, libraries, catalogues, and resources such as the Internet  Archive can help resolve disputed cases. Where the evidence is  uncertain, that uncertainty should remain visible in the metadata rather  than being silently corrected away.

Chronological uncertainty also requires particular care.  The year of an original recording, the broadcasting date of a television  programme, the release of a film, and the later popularisation of a  quotation are not necessarily the same event.

## Repository structure

| Location | Contents |
| --- | --- |
| [data/raw](data/raw/) and [metadata](metadata/) | Transcripts and working catalogues |
| [data/structured](data/structured/) | Four domain indexes and the combined 200-case JSON |
| [data/annotations/v0.2-draft](data/annotations/v0.2-draft/) | 20 draft annotations, overview and validation manifest |
| [docs/methodology](docs/methodology/) and [docs/reviews](docs/reviews/) | Selection, protocols and proposed decisions |
| [docs/results](docs/results/) and [docs/tools](docs/tools/) | Descriptive tables, limits and reproduction instructions |
| [schemas](schemas/) and [templates](templates/) | Both schema generations and the original v0.1 template |
| [scripts](scripts/), [tests](tests/) and [workflows](.github/workflows/) | Reconstruction, validation, analysis and regression checks |

The four raw transcript files preserve the documented  conversational material. The metadata files provide case identifiers,  intended references, contextual information, and provisional  annotations.

The JSON files are machine-readable derivatives generated from the source material. The consolidated file, `caldo_all_cases.json`, brings together all 200 cases.

The Python validation script establishes a reproducible relationship between these components. The root-level `CITATION.cff` file supplies machine-readable citation metadata, including the DOI of the archived v0.1.0 dataset.

## Reproducibility and validation

CALDO  includes a Python script that reconstructs the structured JSON files  and checks their consistency with the original transcripts and metadata.

The script requires **Python 3.9 or later** and uses only the Python standard library.

From the repository root, run:

```bash
python3 scripts/build_and_validate.py --check
```

This command checks the existing structured files without rewriting them.

To reconstruct the five JSON files from their sources, run:

```bash
python3 scripts/build_and_validate.py --write
```

The resulting dataset contains:

- **200 documented cases**
- **50 cases per domain**
- **48 cases provisionally marked as correctly recognised in the initial response**
- **4 cases provisionally flagged as serious errors**

These figures describe the current corpus and its  annotations. The 48 recognition markers are not an independently  adjudicated accuracy score, and the four serious-error flags do not  represent a complete classification of all other cases.

### Automated validation

[Corpus CI](.github/workflows/validate.yml) checks the 200 cases. [Pilot CI](.github/workflows/validate-annotations.yml) validates annotations, reproduces the results and runs regression tests. Both run on pushes, pull requests and manual dispatch. The report check calls the pilot validator first. See the [validation guide](docs/tools/VALIDATE_ANNOTATIONS.md).

**Important:** structural validation confirms  that the generated datasets match the source material according to the  script's rules. It does not independently establish the historical  accuracy of references, the correctness of model responses, or the  scientific validity of provisional annotations.

## Data integrity and reuse

The conversational records are research evidence. **Incorrect model answers must not be retroactively “fixed.”**

Corrections to speaker labels, timestamps, case  delimiters, and transcription errors should be documented separately  from preserved source files. Machine-readable derivatives must remain  traceable to their corresponding transcripts.

Each structured record contains its case identifier,  domain, reference information, annotations, provenance, and a link to  the relevant transcript markers.

A distinction is maintained between the author's  documentation and annotations, the original conversational material, and  third-party cultural references quoted or discussed within the records.

The dataset is intended to support transparent inspection,  independent criticism, methodological refinement, and future  comparative research.

## Limits and future work

CALDO  is rooted in Spanish cultural references, but the questions are not  unique to Spain. A future study in Italy, France, Portugal, or another  cultural setting should select **its own local references** rather than translate the Spanish examples and assume that they carry the same significance.

The current corpus has several limitations. It is a  purposive selection rather than a representative sample; it reflects one  researcher's cultural knowledge and interests; and its provisional  annotations have not yet undergone independent historical or  inter-annotator verification.

The next research priorities include:

- **Historical verification:** identifying documentary and archival sources for individual references and resolving uncertain attributions or dates.
- **Formal error taxonomy:** distinguishing  non-recognition, misattribution, unsupported elaboration, temporal  errors, and other observable response patterns.
- **Annotation methodology:** establishing clear criteria and, where feasible, independent human review.
- **Controlled model comparisons:** evaluating different models using documented versions, consistent prompts, and transparent experimental conditions.
- **Temporal cultural grounding:** investigating whether models distinguish the origins, popularisation, and later reinterpretations of cultural references.
- **Cross-cultural extension:** examining related phenomena using independently selected references from other linguistic and cultural environments.

The longer-term objective is to develop CALDO into a  documented research framework for studying cultural grounding and the  preservation, distortion, or reconstruction of cultural memory in  language models.

## Releases, archival record, and citation

The first versioned public dataset release, **CALDO v0.1.0**, was published on **11 December 2026**. It is available both as a [tagged GitHub release](https://github.com/aleremfer/CALDO/releases/tag/v0.1.0) and as a [preserved Zenodo deposit](https://zenodo.org/records/25090865).

- **Version-specific DOI (v0.1.0):** [10.5281/zenodo.25090865](https://doi.org/10.5281/zenodo.25090865)
- **Concept DOI (all Zenodo versions):** [10.5281/zenodo.25090864](https://doi.org/10.5281/zenodo.25090864)
- **GitHub release:** [v0.1.0 — Initial Public Research Corpus](https://github.com/aleremfer/CALDO/releases/tag/v0.1.0)
- **Earlier exploratory report (12 cases, 24 April 2026):** [10.5281/zenodo.19729897](https://doi.org/10.5281/zenodo.19729897)

**Suggested citation for the archived version:**

> Remeseiro Fernández, A. (2026). *CALDO v0.1.0 — Cultural Anchor Loss Domain Observatory* (Version 0.1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25090865

Use the version-specific DOI when referring to the exact 200-case dataset evaluated or downloaded. The concept DOI resolves to the Zenodo record for the latest version in that version series. GitHub's **Cite this repository** feature reads `CITATION.cff` on the default branch. The GitHub repository may evolve after v0.1.0; the Zenodo archive preserves the deposited release snapshot.

This dataset is not a peer-reviewed article, and its structural validation should not be confused with independently verified historical ground truth or model-performance scores.

## License

The  CALDO research corpus, original case metadata, and documentation are ©  2026 Alejandro Remeseiro Fernández and are licensed under the [Creative Commons Attribution 4.0 International License (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).

Reuse and adaptation are permitted with appropriate attribution, a link to the license, and an indication of any changes made.

The full CC BY 4.0 legal text is provided in the repository's `LICENSE` file.

Third-party material, including quoted cultural works and  model-generated responses, remains subject to any applicable rights and  is not automatically covered by this license.

The Python validation script is part of the project's  technical tooling. A separate software-specific license may be added for  the code.

## Author

**Alejandro Remeseiro Fernández**

Independent researcher with a background in history, language services, linguistic quality assurance, and AI evaluation.

CALDO — Cultural Anchor Loss Domain Observatory, 2026.

**Repository:** [github.com/aleremfer/CALDO](https://github.com/aleremfer/CALDO)  
**Archived dataset:** [doi.org/10.5281/zenodo.25090865](https://doi.org/10.5281/zenodo.25090865)

Official website: [CALDO (English / Español)](https://aleremfer.github.io/CALDO/)
