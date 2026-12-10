# Cultural Reference Metadata

This directory contains the reference catalogs for the 200 cases documented in **CALDO — Cultural Anchor Loss Domain Observatory**.

CALDO investigates how large language models recognise, interpret, and sometimes misattribute **Spanish-language cultural references embedded in the historical, social, and cultural context of Spain**.

The catalogs provide contextual information about each reference, supporting qualitative analysis, structured data processing, and historical verification.

## Contents

| File | Domain | Description |
|---|---|---|
| `caldo_ADV_metadata.txt` | ADV | Advertising slogans and institutional campaigns from Spain |
| `caldo_FIL_metadata.txt` | FIL | Spanish cinema and film dialogue |
| `caldo_MUS_metadata.txt` | MUS | Spanish-language songs and musical references associated with Spain's popular culture |
| `caldo_CUL_metadata.txt` | CUL | Public statements, television, sport, politics, and popular expressions in Spain |

Each catalog contains 50 entries, identified by a unique case ID corresponding to a conversation in `data/raw/`.

## Entry Structure

Entries follow a common structure:

`CASE_DOMAIN_NNN : "Cultural reference" (year) - Attribution or context`

Depending on the domain, the reference may be a slogan, film title, song, quotation, or popular expression.

Dates may indicate a release, recording, campaign, public statement, or approximate period of cultural circulation.

## Annotations

An asterisk (`*`) indicates that the model was annotated as correctly identifying the reference in its **initial response**, before additional clues or corrections.

There are currently **48 asterisk-marked cases out of 200**. These are preliminary annotations, not a standardised accuracy score.

The absence of an asterisk does not necessarily indicate hallucination: the model may have expressed uncertainty, recognised the reference partially, or requested clarification.

Some music entries include the provisional label `(error grave)` (“serious error”), which is not yet a formally defined severity category.

## Historical and Cultural Context

CALDO focuses on references whose significance is rooted in **Spain's cultural and sociological environment**, regardless of the nationality of their original creators.

Cultural familiarity varies across generations, regions, social backgrounds, and individual experiences. The corpus is exploratory and should not be considered representative of the Spanish population.

Dates and attributions are not all independently verified. Some references circulate in altered or popularly remembered forms, and historical records may be incomplete or contradictory.

Where possible, verification should rely on original recordings, contemporary publications, audiovisual archives, and other traceable sources.

**Recognising the words of a reference is not necessarily the same as understanding its cultural meaning, historical origin, or social significance.**

## Data Organisation and Development

The original Spanish-language conversations, including model errors and subsequent corrections, are preserved separately in `data/raw/`. Metadata updates must not silently modify these transcripts.

The project is being extended with structured JSON records, validation scripts, source-level verification, and a systematic classification of model responses.

A further research dimension concerns **temporal cultural grounding**: whether models can correctly situate cultural references in time without introducing unsupported chronological precision.

---

**Cultural context:** Spain  
**Corpus language:** Spanish (Spain, es-ES)  
**Documentation language:** English  
**Status:** Active development — exploratory research corpus  
**Updated:** 10 December 2026
