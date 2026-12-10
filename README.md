
# CALDO — Cultural Anchor Loss Domain Observatory

**An exploratory research corpus on cultural memory, reference recognition, misattribution, and hallucination in large language models.**

CALDO currently brings together **200 documented cases drawn from Spanish popular culture**, distributed equally across four domains: advertising, cinema, music, and cultural moments or expressions. Its purpose is not merely to count correct and incorrect answers. It is to examine *how* a language model deals with a cultural reference: what it recognises, what it associates with something else, how confidently it responds, and how its response changes after a correction or an additional clue.

The project is conceived as a small-scale, independently developed research resource combining structured observation with close qualitative reading. It is not presented as a representative sample of Spanish culture, a comprehensive benchmark, or evidence that all language models behave in the same way.

## Why cultural anchors matter

A cultural reference can be perfectly intelligible at the level of vocabulary and still remain obscure at the level of shared experience. A few words from an old advertisement may evoke a particular campaign; a line of dialogue may immediately identify a film to someone who has seen it; an apparently ordinary expression may be inseparable from a television personality, a public controversy, or a remembered moment.

The problem becomes particularly interesting when a model *does not* recognise the reference. Sometimes it says that it does not know. Sometimes it offers a plausible but incorrect attribution. Sometimes it supplies an entire explanation for a scene, song, or advertisement that is not actually the source of the quotation. Fluency and cultural accuracy do not always coincide.

I use **Cultural Anchor Loss (CAL)** as a working term for this area of inquiry. CALDO — **Cultural Anchor Loss Domain Observatory** — is the research project developed to investigate it through documented examples.

## From twelve cases to two hundred

This work did not begin with a dataset of 200 items. Over the course of 2026, I wrote about Cultural Anchor Loss on Medium and Substack, and in April published a small **twelve-case exploratory study on Zenodo**. That initial study was too limited to support sweeping conclusions, but it raised questions worth investigating more systematically.

- **Earlier exploratory study:** [Zenodo record 19729897](https://zenodo.org/records/19729897)
- **Project introduction (English):** [Introducing CALDO: From Twelve to Two Hundred Cases](https://alejandroremeseiro.substack.com/p/introducing-caldo-cultural-anchor)
- **Original project introduction (Spanish):** [Presentando CALDO: de doce a doscientos casos](https://alejandroremeseiro.substack.com/p/presentando-caldo-cultural-anchor)

CALDO is an extension of that work, not a renaming of the earlier twelve-case publication.

## What the corpus contains

| Domain | Identifier | Cases | Material |
| --- | --- | ---: | --- |
| Advertising and institutional campaigns | `ADV` | 50 | Television, radio and print advertising; institutional and public campaigns |
| Cinema | `FIL` | 50 | Fragments of dialogue and quotations from films associated with Spanish cinema |
| Music | `MUS` | 50 | Song lyrics and musical references, including mainstream and lesser-known recordings |
| Cultural moments | `CUL` | 50 | Public remarks, television, sport, politics, popular expressions and other remembered events |
| **Total** | | **200** | |

The selection spans different periods and media. It is not confined to recent television catchphrases or to material familiar to one generation. Nevertheless, it reflects my own experience and interests. I am a historian by training, have worked professionally with language for many years, and have more recently been involved in evaluating AI systems. Those perspectives have shaped the corpus — and they also constitute a selection bias that should be made explicit.

Each case has a stable identifier, such as `CASE_MUS_025` or `CASE_CUL_001`. The source records preserve a conversational sequence: the original prompt, the model's response, and, where applicable, subsequent clues, corrections, and replies. The cases are bounded using explicit markers, for example:

```text
===CASE_CUL_001_START===
[dated conversation transcript]
===CASE_CUL_001_END===
```

The **four master lists** give the intended cultural referents and identify cases provisionally marked as correctly recognised at the first attempt. These lists and the conversation transcripts serve different purposes and should not be confused.

## How to read a case

For research purposes, the first answer is not interchangeable with later answers. A model that recognises a reference immediately has behaved differently from one that identifies it after being told the decade, the medium, the artist, or the correct answer itself.

Likewise, two incorrect first answers may be very different:

- **Acknowledged uncertainty:** the model states that it cannot identify the reference reliably.
- **Plausible misattribution:** it names a real but incorrect work, artist, advertisement, or public figure.
- **Confident elaboration:** it not only misattributes the reference but constructs additional details or an explanation around that attribution.

These are **illustrative analytical distinctions**, not yet a final, validated taxonomy. A more formal annotation scheme and quantitative results belong to a subsequent stage of the project.

The corpus also contains successful first identifications. They matter because CALDO is interested in the conditions under which cultural anchoring *works*, not only in cases where it fails.

## Methodological approach

CALDO takes a **mixed-methods, qualitatively intensive** approach. The material consists of deliberately selected cultural references presented in conversational interactions with a language model. Responses are documented together with follow-up prompts and corrections when these occurred.

The current corpus is exploratory rather than randomly sampled. It does not by itself establish the prevalence of a particular error, provide a population-wide measure of cultural knowledge, or rank multiple model families. The interaction history, the model configuration available at the time, the wording of prompts, and the provision of later clues all affect interpretation.

A useful next step is to structure the transcripts without rewriting them, enabling analysis of at least the following questions:

- Was the reference correctly identified in the **first** answer?
- Did the model express uncertainty, or give an unsupported confident attribution?
- Did later clues change the answer? At what point?
- Did the model supply details that were not justified by the reference?
- What sources support the intended cultural attribution, and how strong are they?

Any future numerical results should state precisely how those questions were operationalised and annotated.

## Cultural memory is not infallible

CALDO does **not** assume that a human researcher's recollection is automatically the ground truth. Collective memory can be distorted; familiar quotations may circulate in inaccurate forms; and a reference may have multiple versions, performers, or sources. A model's answer and a researcher's memory can both be wrong — or can differ for reasons that require historical investigation rather than an immediate pass/fail label.

For this reason, the long-term validation strategy is to distinguish three levels:

1. **Documented historical referent:** what can be supported by contemporaneous recordings, press material, film or music credits, archival copies, and other traceable sources.
2. **Circulating cultural memory:** how an expression is popularly recalled, adapted, shortened, or attributed.
3. **Model response:** what the model actually said before and after any additional clues.

Original advertising material, film archives, newspaper collections, libraries, catalogues, and resources such as the Internet Archive can help resolve disputed cases. Where the evidence is uncertain, that uncertainty should remain visible in the metadata rather than being silently corrected away.

## Data integrity and reuse

The conversational records are research evidence. **Incorrect model answers must not be retroactively “fixed.”** Corrections to speaker labels, timestamps, case delimiters, and transcription errors should be documented separately from any preserved source files. Machine-readable derivatives should be traceable back to their corresponding transcripts.

At the time of this README draft, the repository is being assembled. The exact directory layout, downloadable files, annotation schema, and scripts will be documented here once they have actually been added. Describing a planned component is not the same as claiming it already exists.

The project will also distinguish the author's original documentation and annotations from third-party cultural material quoted inside the records. Reuse conditions and licensing will be specified by component rather than presumed to apply identically to every text.

## Limits and future work

CALDO is rooted in Spanish cultural references, but the questions are not unique to Spain. A future study in Italy, France, Portugal, or another cultural setting should select **its own local references** rather than translate the Spanish examples and assume that they carry the same significance.

The immediate priorities are to publish a clear and auditable corpus, document reference-level evidence, prepare structured annotations, and explain evaluation criteria. Later work may include reproducible scripts, comparisons across models under controlled conditions, and a more explicit taxonomy of cultural recognition and failure.

The aim is not to compete on size with large benchmarks. It is to make room for an aspect of language-model behaviour that large aggregate scores can obscure: the difference between *knowing a reference*, *guessing plausibly*, *admitting uncertainty*, and *inventing context*.

**Culture, after all, is not a spreadsheet.** It is still worth studying carefully — including with spreadsheets, code, historical sources, and the humility to question our own memories.

## Author and project status

**Alejandro Remeseiro Fernández**  
Independent researcher — history, language and AI evaluation.  
Project: **CALDO — Cultural Anchor Loss Domain Observatory**  
Initial corpus: **200 cases (50 per domain)**  
Documentation draft: **10 December 2026**

This README is an initial public-facing research description, **not** a peer-reviewed paper or a declaration that all references have been independently validated. A more detailed methodological deposit is planned for Zenodo after a stable, documented release is prepared.
