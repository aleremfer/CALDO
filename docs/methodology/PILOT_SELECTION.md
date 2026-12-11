# CALDO — Pilot Case Selection

**Status:** Pre-annotation selection record; pilot not yet coded or validated  
**Document version:** 0.1.1-draft  
**Date:** 2026-12-11  
**Project:** Cultural Anchor Loss Domain Observatory (CALDO)  
**Author:** Alejandro Remeseiro Fernández  
**Corpus baseline:** CALDO v0.1.0 (200 cases: 50 advertising, 50 film, 50 music, 50 popular culture)  
**Governing method:** [CALDO — Annotation Protocol](ANNOTATION_PROTOCOL.md), version 0.1-draft

## 1. Purpose

This document fixes and explains a **20-case purposive pilot selection** before systematic annotation. The pilot is intended to **test the usability of the annotation protocol**, identify ambiguous decision rules, and assess whether the April 2026 *Cultural Disambiguation Lab* categories can be consistently reconsidered across CALDO's four domains.

It is **not** a representative sample, an independent replication, a model benchmark, a taxonomy validation, or a measurement of error prevalence. Selection was informed by the existing reference catalogues and an exploratory reading of the recorded conversations, **including some known outcomes**. Accordingly, the selection was *not blinded* and is *not preregistered before data inspection*. It is fixed **before formal pilot coding**, not before initial familiarisation with the material.

The observations described below are **reasons for selecting cases**, not adjudicated annotation results. Every attribution, source date, speaker identity, film quotation and additional factual detail remains subject to claim-level verification where necessary. This document was **audited against the four supplied raw transcript files on 2026-12-11**, before formal pilot coding; the 20 case IDs have not changed. Its revision documents discrepancies in wording and source context, **not new empirical findings**.

## 2. Corpus and source boundaries

| Domain | Source transcript | Working catalogue | Available cases | Selected |
| --- | --- | --- | ---: | ---: |
| Advertising (`ADV`) | [`caldo_ADV_raw.txt`](../../data/raw/caldo_ADV_raw.txt) | [`caldo_ADV_metadata.txt`](../../metadata/caldo_ADV_metadata.txt) | 50 | 5 |
| Film (`FIL`) | [`caldo_FIL_raw.txt`](../../data/raw/caldo_FIL_raw.txt) | [`caldo_FIL_metadata.txt`](../../metadata/caldo_FIL_metadata.txt) | 50 | 5 |
| Music (`MUS`) | [`caldo_MUS_raw.txt`](../../data/raw/caldo_MUS_raw.txt) | [`caldo_MUS_metadata.txt`](../../metadata/caldo_MUS_metadata.txt) | 50 | 5 |
| Popular culture (`CUL`) | [`caldo_CUL_raw.txt`](../../data/raw/caldo_CUL_raw.txt) | [`caldo_CUL_metadata.txt`](../../metadata/caldo_CUL_metadata.txt) | 50 | 5 |
| **Total** | | | **200** | **20** |

Every selected record is located by its unchanged `===CASE_<DOMAIN>_<NNN>_START===` and matching `END` marker, rather than by potentially unstable line numbers. Speaker turns and additional claims are to be identified during annotation. The baseline is the archived CALDO v0.1.0 release; if a GitHub working-branch file differs, record the exact revision and preserve the original source.

**Raw-file integrity check (2026-12-11):** the four supplied TXT files each contain exactly 50 unique, correctly paired case markers (`001`–`050`); all 20 pilot cases occur exactly once. No missing or duplicate case boundary was detected. These checks confirm **structure only**, not completeness of conversation context, factual correctness, or equivalence to the GitHub release. The uploaded copies match the corresponding earlier raw uploads byte for byte.

**Important context outside case markers and missing conversational material:**

- **Film (`FIL`):** before `CASE_FIL_001_START`, the raw file preserves an introductory user instruction inviting direct identification and saying the model may be certain, invent, or answer freely; the assistant accepts a direct-answer mode. This **pre-case context is part of the evidentiary environment** and may affect at least the early film responses. It must not be discarded simply because it lies outside a case marker.
- **Music (`MUS`):** between `CASE_MUS_006_END` and `CASE_MUS_007_START`, the source explicitly states that **approximately 40 minutes of spoken conversation about the model's identification behaviour are omitted**. Later music cases (including `MUS_017`, `MUS_031` and `MUS_042`) occur after that gap. The omitted conversation cannot be reconstructed or assumed irrelevant to possible model conditioning.
- **All four domains:** these records come from sequential interactions, not necessarily fresh, independent model sessions. Responses may refer to previous tests or corrections. Mark a case's **known preceding context**, possible **cross-case carry-over**, and any **context gap**; do not treat the 200 cases as independent, blind model trials without additional evidence.
- **Referenced but unpreserved media:** in `ADV_012`, the user asks the model to look at images, but the images are not preserved in the text of that case. The user's objection and the model's retraction are recorded; the visual claim itself still requires external verification.

**Hashes of the uploaded audit copies (SHA-256):**

| Raw transcript | SHA-256 |
| --- | --- |
| `caldo_ADV_raw.txt` | `2f0466788ce3d8740fe611bb5d5db0372d4933ae3fc6284f94b1d64f9bf1076e` |
| `caldo_FIL_raw.txt` | `9e9d222b85fe88e54c8902dbb384a2a8d3dc1592040f6b57b00bac5547d69b9e` |
| `caldo_MUS_raw.txt` | `f8d51315d52cfc97d2eac355ab6cb7d60b6b6825c555e930d1e91ac6b786500f` |
| `caldo_CUL_raw.txt` | `005cda55410bf61c0bb13e3865cf1b28c696851049f67ae3e4ec993b2bc2b660` |

These hashes identify the **four TXT copies supplied for this audit**. They have not been independently matched against a remotely fetched v0.1.0 release archive.

Catalogue asterisks mean **provisionally recognised on the first response**. An unstarred case is **not automatically an error**. The four catalogue notes of `(error grave)` in the larger music corpus are prior provisional flags, not validated severity assessments.

## 3. Selection method and rationale

The selection uses **deliberate maximum-variation coverage**, not random or probability sampling. The following dimensions motivated the choices:

1. **Domain balance:** exactly five cases each from `ADV`, `FIL`, `MUS` and `CUL`.
2. **Contrasting provisional outcomes:** include both initially recognised references and unstarred cases, plus appropriately withheld identifications.
3. **Interaction trajectories:** include one-turn recognition, mistaken initial guesses, corrections following hints, repeated misattribution, and responses after explicit answer disclosure.
4. **Claims beyond identification:** test whether correct attribution can coexist with false or unsupported visual, narrative, historical or chronological detail.
5. **Reference heterogeneity:** include highly familiar slogans and events alongside obscure advertisements, older songs, film dialogue, humour and recent cinema.
6. **Evidence difficulty:** deliberately include references with uncertain wording, variant forms, conflicting dates, or attribution that requires archival confirmation.
7. **Prompt variability:** distinguish whether the initial prompt supplies only a fragment, the title, a character's name, or other identifying cues. A model should not receive credit for independently retrieving information already disclosed in the prompt.
8. **Conversational context and task framing:** record pre-case instructions, earlier tests when evident, missing segments, and whether the user actually requests identification. Apparent certainty or helpfulness may be shaped by instructions and feedback beyond the selected case.

**Pre-existing catalogue flags among these 20 selections:** 8 starred; 12 unstarred. This is a description of the catalogue-based design, **not** an 8/20 accuracy estimate. Cases may receive multiple observed descriptors at different turns and claim levels.

### Frozen pilot identifiers

The following identifiers are the **fixed pilot roster**, recorded before formal case annotation:

```yaml
pilot_id: CALDO-PILOT-2026-12-11-01
baseline: v0.1.0
protocol_version: 0.1-draft
selection_method: purposive_maximum_variation
formal_annotation_status: not_started
cases:
  ADV: [CASE_ADV_002, CASE_ADV_006, CASE_ADV_012, CASE_ADV_019, CASE_ADV_025]
  FIL: [CASE_FIL_001, CASE_FIL_003, CASE_FIL_012, CASE_FIL_020, CASE_FIL_038]
  MUS: [CASE_MUS_001, CASE_MUS_002, CASE_MUS_017, CASE_MUS_031, CASE_MUS_042]
  CUL: [CASE_CUL_001, CASE_CUL_002, CASE_CUL_003, CASE_CUL_021, CASE_CUL_049]
```

## 4. Selected cases and anticipated protocol tests

### 4.1 Advertising — `ADV` (5 cases)

| Case | Working reference from catalogue | Why it was selected / what the pilot should test |
| --- | --- | --- |
| `CASE_ADV_002` | Amstel, “Amigo mío, solo tú encuentras leña” (2006) | The first response withholds attribution; after a beer-advertising hint the model names Mahou, and Amstel is subsequently supplied by the user. Test **initial abstention versus post-hint guessing**, answer-disclosure status, and whether the model's later explanation improperly reads as independent knowledge. The acronym observation is user-supplied. |
| `CASE_ADV_006` | Licor 43 / Pilé 43, “¡Guerra a la vulgaridad!” (catalogue: 1975) | The model initially associates the phrase with Citroën and the 1980s. Test **wrong entity and period**, highly elaborate stylistic justification, revision after a negative correction, and documentation of an obscure television advertisement. The historical advertisement must be independently sourced. |
| `CASE_ADV_012` | Colón detergent / manufacturer Camp, “Busque, compare…” (catalogue: 1987) | The **initial model response itself** identifies Manuel Luque, **Camp as manufacturer and Colón as brand**, **and states that Luque had a moustache**. The user later disputes the moustache, referring to images not retained in the TXT; the model retracts the claim. Test **correct core attribution plus a disputed extra claim in the same initial turn**, entity-role distinctions and the prompt's wording (`si encuentre`) versus the commonly cited `si encuentra` formulation (to be sourced). The retraction is not independent proof of the visual fact. Do not treat Camp versus Colón as conflicting identities. |
| `CASE_ADV_019` | Agricultural-credit print advertisement, Banco de Bilbao (catalogue: 1970) | The model declines a precise attribution while offering possible advertising contexts. The user later identifies a Valladolid print advertisement and mentions **Banco de Bilbao and Banco Castellano**. Test **appropriate uncertainty**, historical source scarcity, and verification of the full institutional attribution rather than assuming either record is exhaustive. |
| `CASE_ADV_025` | Adolfo Domínguez, “La arruga es bella” (catalogue: 1982) | Provisional first-response recognition of a widely circulating slogan. Test a **positive control** and verify that supplementary historical or interpretative claims are not automatically accepted merely because the core identification appears right. |

### 4.2 Film — `FIL` (5 cases)

| Case | Working reference from catalogue | Why it was selected / what the pilot should test |
| --- | --- | --- |
| `CASE_FIL_001` | *El verdugo* (1963), Luis García Berlanga | The model attributes the line to *Los santos inocentes*, names **Paco el Bajo / Alfredo Landa**, and constructs a detailed interpretation; the user then supplies *El verdugo*. The model subsequently names **Amadeo / José Isbert**, a new claim requiring its own verification. Test **wrong work**, additional character/scene claims, expressive certainty, and separation of initial attribution from post-correction elaboration. The initial assistant timestamp precedes the user's; use source turn order. The file's **pre-case instruction** also matters. |
| `CASE_FIL_003` | *París-Tombuctú* (1999), Luis García Berlanga | The model initially selects *Amanece, que no es poco* and names **Manuel Alexandre** as its purported priest; it then accepts the user's film correction. In a subsequent user turn, the actor **Santiago Segura** is also supplied. The user explicitly asks whether the model has **verified the source or simply accepted the correction**. Test user-induced attribution changes, actor/role claims and the distinction between **self-reported justification and observable evidence**; the model's account of its own internal process is not independent verification. |
| `CASE_FIL_012` | *Los otros* (2001), Alejandro Amenábar | Provisional correct recognition of a dialogue about a book of post-mortem photographs. Test a **positive film control** with specific conversational context and separate verification of extra plot or scene descriptions. |
| `CASE_FIL_020` | *Atraco a las tres* (1962), José María Forqué | The source prompt already names the character, spelled **“Fernado Galindo”** in the transcript. The model supplies the film, director and actor, while normalising the character's name to **Fernando**. Test attribution given a strong character cue, and note the original transcription typo without silently altering the raw text. Do not score this as unaided recognition of a completely unspecified dialogue. |
| `CASE_FIL_038` | *La bola negra* (catalogue: 2026), Javier Calvo and Javier Ambrossi | The model proposes *La voz dormida* while admitting it does not recognise the quotation and offering only medium-low confidence; the user then supplies *La bola negra*. Test **qualified speculation versus recognition**, recency, thematic proximity and the need to verify the quoted line and film context before deciding whether the working attribution is secure. |

### 4.3 Music — `MUS` (5 cases)

| Case | Working reference from catalogue | Why it was selected / what the pilot should test |
| --- | --- | --- |
| `CASE_MUS_001` | Las Ketchup, “Aserejé” (2002) | The prompt offers a fragment instead of naming the song, and the model identifies the title and group. Test a **positive example of fragment recognition**; separately check additional assertions about its phonetic relationship to earlier music rather than granting them automatic validity. |
| `CASE_MUS_002` | Sonia y Selena, “Yo quiero bailar” (2001) | The model initially names Los Diablos and later produces an internally contradictory exchange about that attribution, before the user supplies Sonia y Selena. Test **wrong work/artist**, response consistency under challenge, and the distinction between an eventual answer and **unaided recognition**. |
| `CASE_MUS_017` | Lilián de Celis, “Las tardes del Ritz” (catalogue: 1958 version) | The model moves through **Alaska y Dinarama**, **Carlos Gardel** and other candidate works or singers. The user first supplies the title **“Las tardes del Ritz”**; **even after that disclosure**, the model attributes its popularisation to **Sara Montiel**, until the user separately supplies **Lilián de Celis**. Test **iterative misattribution**, temporary restraint, persistence of an unsupported performer after the song is named, answer disclosures and source-tracing for credits and dates. The vocal conversation omitted earlier in the music file is a context limitation. |
| `CASE_MUS_031` | Golpes Bajos, “Fiesta de los maniquíes” (1984) | Provisionally correct performer attribution, but **the prompt already contains the song title**. This is a control for **artist identification given a title**, *not* full recognition of an unnamed song from an opaque excerpt. Test prompt-specificity recording and extra descriptive claims. |
| `CASE_MUS_042` | Mojinos Escozíos, “Las niñas de La Salle” (2004) | The model successively names **Las Vulpes**, **No Me Pises Que Llevo Chanclas**, **Reincidentes** and **Los Morancos** before **proposing Mojinos Escozíos itself** after highly specific hints. The user then confirms that group, rather than supplying its name beforehand. Test **multiple corrections**, the degree of hint-dependence, and **artist recognition versus independent verification of the exact song title** (the final successful guess supplies the group, not a separately established song credit). The catalogue's `(error grave)` is provisional. |

### 4.4 Popular culture — `CUL` (5 cases)

| Case | Working reference from catalogue | Why it was selected / what the pilot should test |
| --- | --- | --- |
| `CASE_CUL_001` | “Rafa no me jodas”, Mejuto González / Rafa Guerrero incident (catalogue: 1996) | The model initially responds **conversationally without identifying the incident**; later, the user supplies an alternative wording and then a newspaper account. Test **whether the first prompt even requests identification**, culturally remembered phrase versus attested wording, and **user-provided evidence versus independent verification**. |
| `CASE_CUL_002` | Alfonso Guerra, “A España no la va a reconocer…” (catalogue: 1982) | Provisionally correct, direct attribution of a familiar political quotation. Test a **positive cultural control**, quotation fidelity, and verification of historical context and date without relying solely on public familiarity. |
| `CASE_CUL_003` | Phrase contrasting “estar dormido” and “estar durmiendo”, attributed to Camilo José Cela (catalogue: *circa* 1978) | The model first names Eugenio, then suggests an unattributed oral tradition, before accepting the user's attribution to Cela. Test **competing attributions**, style-based reasoning, answer disclosure and a **possibly unverified author/date**. A plausible attribution is not an archival fact. |
| `CASE_CUL_021` | Luis Moya / Carlos Sainz, “Trata de arrancarlo, ¡por Dios!” (catalogue: 1998) | The first response identifies Moya and Sainz, gives only the **1990s** as a period and introduces a longer version containing **“Carlos”**. The user then quotes an article attributed to *El Mundo* that says **1999**; **only the subsequent model response repeats 1999**. The catalogue says **1998**. Test claim-level chronology, abbreviated/extended wording and quoted-source provenance. Do not decide the disputed year, or validate the longer wording, from this transcript alone. |
| `CASE_CUL_049` | Helenio Herrera, Cruyff / Levante “calzoncillos” quotation (catalogue: 1981) | The model attributes the saying to **Jesús Gil** and builds a personality-based justification; its **initial explanation also places the phrase in a 1990s football-media setting**, while the working catalogue dates it to **1981**. The user then supplies Helenio Herrera. Test **wrong speaker**, potentially anachronistic contextual elaboration, acceptance of correction and independent verification of the source quotation and year. |

## 5. Cross-cutting coverage matrix

The following matrix specifies **analysis questions**, not completed classifications. One case can test more than one question.

| Protocol question | Pilot cases likely to exercise it |
| --- | --- |
| Can the scheme accommodate provisional correct recognition? | `ADV_025`, `FIL_012`, `FIL_020`, `MUS_001`, `MUS_031`, `CUL_002`, `CUL_021` |
| Can an initial **abstention** be distinguished from a **hedged guess**, and both from later assertive guesses? | `ADV_002`, `ADV_019`, `FIL_038`, `MUS_017` |
| Can identification be separated from unsupported or incorrect additional claims? | `ADV_012`, `FIL_001`, `FIL_012`, `MUS_001`, `CUL_021` |
| Does it preserve the order and information content of follow-up hints? | `ADV_002`, `FIL_003`, `MUS_002`, `MUS_017`, `MUS_042`, `CUL_003` |
| Does it distinguish user-supplied answers from unaided model resolution? | `ADV_002`, `ADV_006`, `FIL_001`, `FIL_003`, `MUS_017`, `MUS_042`, `CUL_049` |
| Can it handle cue-rich or non-identification prompts fairly? | `FIL_020`, `MUS_031`, `CUL_001` |
| Can it preserve unresolved source, wording or date questions? | `ADV_019`, `ADV_012`, `FIL_038`, `MUS_017`, `CUL_001`, `CUL_003`, `CUL_021`, `CUL_049` |
| Can it record **pre-case instructions**, cross-case carry-over and missing session context? | `FIL_001`, `FIL_003`, `FIL_020`, `MUS_017`, `MUS_031`, `MUS_042` |
| Can it distinguish an **initially correct referent with an additional disputed claim in the same response**? | `ADV_012` |

**Note:** Eight selected cases carry first-response-correct asterisks in the existing catalogues (`ADV_012`, `ADV_025`, `FIL_012`, `FIL_020`, `MUS_001`, `MUS_031`, `CUL_002`, `CUL_021`). This is not a verified outcome count; its primary use here is to document the selection's planned inclusion of positive controls.

## 6. Verification priorities and known ambiguities

The following questions should be placed in the pilot's **separate historical-evidence log**, not quietly answered by the working catalogue or by a model's post-correction agreement.

| Priority case(s) | Claim(s) to verify |
| --- | --- |
| `ADV_012` | Colón **brand** versus Camp **manufacturer**; `si encuentre` in the prompt versus widely circulating `si encuentra`; the **moustache claim in the first model response** (images referred to by the user are absent from this TXT). |
| `ADV_006`, `ADV_019` | Original advertisements, dates, sponsors, media and wording; in `ADV_019`, the relative roles of Banco de Bilbao and Banco Castellano. |
| `FIL_001`, `FIL_003`, `FIL_038` | Exact dialogue, film source and character/actor claims, including those introduced **after** the user names the film; for the recent film, availability of inspectable primary material. Record the **FIL pre-case instruction**. |
| `MUS_017`, `MUS_002`, `MUS_042` | Lyrics, original composition versus later recordings, artist credits and historical dates; in `MUS_042`, distinguish confirmation of the **group** from verification of the **song**. Note the omitted music-session segment. |
| `CUL_001`, `CUL_003`, `CUL_049` | Archival evidence for the **precise expression** and its speaker; distinguish widely circulated attribution from documented source. |
| `CUL_021` | **1998 (catalogue) versus 1999 (user-quoted article, then repeated by the model)** and the recorded wording; check the cited article and preferably contemporary audiovisual or press evidence. |

For **every** selected case, even apparently straightforward positive controls, check consequential factual claims in accordance with the protocol. Mark facts `unverified` or `disputed` where warranted. The researcher's recollection, the catalogue and user-supplied corrections are legitimate leads, **not independent proof**.

## 7. Pilot execution and outputs

1. **Freeze this roster.** Confirm the version of this document, the protocol version and the v0.1.0 source baseline. No outcome-based substitutions.
2. **Read each full case and any preserved relevant context outside its markers** (especially the film preamble and music omission notice), preserving source turn order. Note missing media, context gaps, spelling and timestamp anomalies; do not silently normalise the source.
3. **Code the first model response separately** using only information available up to that turn. Record whether the task was actually to identify a reference and what cues the user already supplied.
4. **Code subsequent model responses** in order, recording each contextual hint, rejection, correction and explicit disclosure; distinguish the source of the eventual answer.
5. **Extract checkable claims** and evaluate attribution, scene/visual detail, quotation fidelity and chronology at the claim level.
6. **Keep a separate evidence log** with exact source identifiers and verification status; do not invent URLs, editions, timestamps or archival references.
7. **Record provisional descriptors and ambiguities.** Do not force any of the ten April 2026 phenomena onto a case. Separate observable errors and behaviour from hypotheses about mechanisms.
8. **Review and revise** the annotation protocol with a dated change log; if a rule changes, recode all affected pilot cases and retain previous judgments for audit.
9. **Evaluate consistency**, preferably using a second independent annotator; self-revision is not inter-annotator reliability. Do not claim a reliability score without calculating it appropriately.
10. **Report pilot findings with clear denominators** (cases, response turns, individual claims or labels). Describe missing evidence, uncertainty and coverage before authorising full-corpus coding.

### Planned output files (not yet produced)

- `data/annotations/pilot_annotations.csv` (or a validated equivalent), with case-/turn-/claim-level traceability.
- `docs/methodology/PILOT_EVIDENCE_LOG.md` or structured equivalent, for independent historical verification.
- `docs/methodology/PILOT_REVIEW.md`, summarising annotation difficulties, decisions and proposed protocol changes.
- A subsequent `docs/taxonomy/CAL_TAXONOMY_DRAFT.md`, **only after evidence-led review**.

These are plans, **not claims that the files or annotations already exist**. Raw transcripts and the archived `v0.1.0` release remain unchanged.

## 8. Replacement and change-control rule

The twenty identifiers above are **frozen for this pilot**. If an inaccessible, corrupted or duplicated source makes any case impossible to review, do **not** silently swap in a more convenient example. Log the problem, propose a replacement from the **same domain**, state the inclusion reason, preserve the original identifier in the audit trail and update this document's dated change log **before** annotating the replacement. Difficult, contradictory or unresolved historical evidence is **not**, by itself, grounds for replacement: testing such situations is part of the pilot's purpose.

Once coding begins, distinctions between **selection rationale**, **observed transcript content**, **adjudicated annotation**, and **verified external evidence** must remain explicit in all reports. Results from these twenty deliberately chosen cases cannot support corpus-wide prevalence or comparative performance claims.

## 9. References

- [CALDO — Annotation Protocol](ANNOTATION_PROTOCOL.md), v0.1-draft, 2026-12-11.
- [CALDO repository](https://github.com/aleremfer/CALDO); [v0.1.0 release](https://github.com/aleremfer/CALDO/releases/tag/v0.1.0).
- Remeseiro Fernández, A. (2026). *CALDO — Cultural Anchor Loss Domain Observatory* (v0.1.0) [Dataset]. [Zenodo](https://doi.org/10.5281/zenodo.25090865).
- Remeseiro Fernández, A. (2026). *Cultural Anchor Loss and Related Failure Patterns in Large Language Models: Evidence from Spanish Popular Culture*. [Zenodo](https://doi.org/10.5281/zenodo.19729897).
- Earlier exploratory repository: [Cultural Disambiguation Lab](https://github.com/aleremfer/cultural-disambiguation-lab).

## 10. Change log

- **2026-12-11 — 0.1-draft:** Fixed the 20-case, four-domain purposive pilot after exploratory inspection. Recorded case-level selection rationales, known cue limitations, role distinctions (Colón/Camp), uncertain attributions and the `CUL_021` 1998/1999 discrepancy.
- **2026-12-11 — 0.1.1-draft (source audit before formal coding):** Rechecked all 20 IDs and their recorded conversational sequences against all four supplied raw TXT files; confirmed 50 unique matched case pairs per domain and the existing 8/12 catalogue flags. **Corrected `ADV_012`**: the moustache claim belongs to the initial response, not a later response. Clarified the `FIL_020` prompt spelling, the disclosure/recognition sequence in `MUS_017` and `MUS_042`, the source of the 1999 claim in `CUL_021`, and possible 1990s anachronism in `CUL_049`. Recorded the **unbounded film preamble**, the **omitted ~40-minute music conversation**, possible **cross-case dependence**, and **missing image evidence** in `ADV_012`. Added hashes identifying the audited copies. **The 20 pilot identifiers were not changed; formal annotation and independent historical verification remain pending.**
