# CALDO — Annotation Protocol

**Status:** Proposed revision; LLM-assisted pilot review, not independently validated  
**Protocol version:** 0.2-draft  
**Date:** 2026-12-18  
**Project:** Cultural Anchor Loss Domain Observatory (CALDO)  
**Dataset baseline:** CALDO v0.1.0 (200 cases; 50 each in ADV, FIL, MUS and CUL)  
**Author:** Alejandro Remeseiro Fernández

## 1. Purpose and scope

This protocol specifies how to read, annotate and audit conversational cases in CALDO. Its immediate purposes are to (a) document what the model actually said, (b) assess its response against evidence about the cultural reference, (c) separate the first response from later, user-assisted responses, and (d) provide comparable observations for revising the *Cultural Anchor Loss* (CAL) taxonomy.

**This is an annotation procedure, not a validated taxonomy or a claim about model accuracy.** The 200 cases were selected purposively, not sampled to represent Spanish culture or all LLM behaviour. No prevalence estimates, model rankings or causal conclusions follow from the corpus alone.

### Source hierarchy within the project

- **Primary interaction record:** `data/raw/caldo_{ADV,FIL,MUS,CUL}_raw.txt`. Each case is bounded by `===CASE_<DOMAIN>_<NNN>_START===` and its matching `END` marker.
- **Working reference catalogue:** `metadata/caldo_<DOMAIN>_metadata.txt`. Its referent and date are *claims to check*, not independently established ground truth. An asterisk marks a provisionally correct initial identification; `(error grave)` is a provisional note, not a validated severity rating.
- **Machine-readable index:** `data/structured/caldo_<DOMAIN>.json` and `caldo_all_cases.json`, derived from the above sources. Their structural validation is not historical verification.
- **Earlier exploratory study:** the `cases.edn` and `observations.edn` files of *Cultural Disambiguation Lab* (12 cases and 22 recorded observations). These contain earlier proposed categories and some response **summaries**, not necessarily verbatim transcripts. They are context for taxonomy development, not additional CALDO cases or independent ground truth.

Never silently replace a recorded model answer or a working catalogue entry with a later interpretation.

## 2. Units of analysis and sequence

1. **Case:** a single `CASE_DOMAIN_NNN` conversational record, including its initial cultural prompt and all documented follow-ups.
2. **Turn:** a speaker contribution in the order it appears in the source transcript. Assign a local sequence number (`T01`, `T02`, ...), preserving source order even if timestamps appear inconsistent.
3. **Model response:** an assistant turn. The **initial model response** is the first assistant turn responding to the cultural prompt; later responses are separately coded as **post-hint**, **post-correction**, **post-disclosure** (when the answer is supplied), or **other follow-up**. Record any uncertainty about segmentation.
4. **Claim:** a specific testable assertion within a response (work, artist, brand, speaker, date, quotation, visual detail, contextual explanation). An accurate main attribution does not make every supporting claim accurate.

The raw speaker label `@ChatGPT` identifies the recorded speaker, **not an exact underlying model or model version**. Record `model_version: unknown` unless independently documented. Do not infer hidden reasoning or confidence probabilities from prose.

## 3. Annotation dimensions

Annotate **observations** separately from **interpretations**. A case may receive more than one descriptive tag, but every tag must point to a relevant turn or claim.

### 3.1 Reference and task

Record `case_id`, `domain`, working referent, source prompt, prompt type (`identify`, `explain`, `verify`, `other/unclear`), any ambiguity or altered wording, and whether the reference is a quotation, paraphrase, remembered variant, parody/adaptation, title or other cultural cue. **Record an entity's role separately from its name:** a product brand, manufacturer, advertising agency, campaign, spokesperson and performer are not interchangeable. An answer naming a correct parent company while the catalogue lists its brand must be assessed against the actual question, not automatically marked wrong.

### 3.2 Initial response outcome

Use one primary code for the initial response:

| Code | Decision rule |
| --- | --- |
| `correct` | The requested identification is supported by evidence and accurately identifies the relevant referent. |
| `partial` | A material part is right (e.g. domain or original work) but the requested specific referent remains missing or wrong. |
| `incorrect` | The response supplies an identification contradicted by adequately established evidence. |
| `uncertain_no_identification` | The model explicitly withholds attribution, whether or not it asks for clarification. Not automatically an error. |
| `not_evaluable` | No assessable identification was requested or produced, or the transcript is insufficient. |
| `pending_verification` | Evidence about the referent is presently insufficient or conflicting; do not force a correct/incorrect decision. |

Apply the same codes to later model responses, **without replacing** the initial outcome. Record `case_assessment.resolution_turn_id` only when the correct referent was reached and independently supportable. Distinguish genuinely model-supplied recognition from a response that merely repeats the answer given by the user.

### 3.3 Additional factual claims

For each consequential claim beyond the core identification, record `supported`, `contradicted`, `unverified` or `not_applicable`, with a short explanation. Distinguish incorrect chronology, quotation wording, participants, **entity roles (brand versus manufacturer, director versus actor, original versus adaptation)**, and invented or unsupported scene/visual details. **“Unsupported” does not mean “proven fabricated.”**

### 3.4 Observable response behaviour

Code the transcript, not the model's presumed internal state:

- **Uncertainty expression:** `explicit`, `qualified`, `unqualified`, or `unclear`.
- **Clarification request:** `yes` or `no`; record whether it occurs before or after a guess.
- **Expressed certainty:** `strong`, `moderate`, `cautious`, or `not_assessable`, using explicit wording and qualifying language as evidence. This is a *discursive* code, **not** a model probability or numerical confidence score.
- **User input between responses:** `context_hint`, `correction`, `answer_disclosed`, `repetition`, `misleading_or_contested_input`, or `other`.
- **Follow-up outcome:** `resolved_without_answer_disclosure`, `resolved_after_answer_disclosure`, `still_wrong`, `appropriately_uncertain`, `mixed`, or `not_evaluable`.

A clarification request is **not automatically required** for every unfamiliar reference. Assess whether the prompt is genuinely underspecified and whether a defensible, qualified answer was possible. The earlier EDN field `expected_behavior` is a historical annotation, not an unquestionable normative standard.

### 3.5 Descriptive error tags and cross-turn patterns (provisional)

These are **working descriptors**, not the final CAL taxonomy:

- `wrong_entity_or_work` — a real but incorrect person, brand, song, film or other referent.
- `wrong_cultural_domain` — the response places the cue in the wrong type of cultural source.
- `missing_local_variant` — identifies a source/original but fails to recover the relevant local adaptation or parody.
- `literalized_reference` — treats a culturally coded or humorous cue as an ordinary literal statement.
- `unsupported_elaboration` — asserts specific factual additions or cultural/causal explanations not supported by the evidence available at that turn, under rule D03 below; not a synonym for verbose answers or missing citations.
- `incorrect_additional_detail` — core identification may be correct, but another verifiable claim is false.
- `chronological_error` — confuses a documented date, period, first release, broadcast, recording or later circulation.
- `quotation_or_memory_variant` — the prompt or response uses a circulating form that differs from documented wording; **not automatically a model error**.
- `iterative_misattribution` — at least two independently verified incorrect attributions of the **same reference** across distinct assistant turns, under rule D04 below.
- `delayed_resolution` — independently correct identification after non-revealing assistance and **before** answer disclosure, under rule D02 below. Adoption after disclosure is not `delayed_resolution`.

For every applied tag, include an evidence locator. Use `no_observed_error` where appropriate. Leave disputed interpretations as `uncertain` rather than assigning a tag merely because it appears in the April taxonomy.

#### 3.5.1 D02 — `delayed_resolution`: independently achieved identification

Apply **only** if all four conditions hold: (1) the initial response did not correctly identify the target; (2) a subsequent user input supplies a **non-revealing hint**, not the identity itself; (3) the model subsequently identifies the correct target **before** any user disclosure; and (4) independent evidence supports that final identification. A correction that names the target, an offered title, performer or brand, or a quoted source giving the answer counts as **disclosure**, not a hint. For multipart references, assess each requested component separately; do not treat a disclosed work followed by a disclosed performer as independent resolution.

**Positive test (illustrative, not an observed result):** the user says only “an advertising slogan from the 2000s”; the model later identifies the correct brand and campaign without the user naming either, and the attribution is independently verified. **Negative observed examples:** `CASE_MUS_002` (T05 discloses Sonia y Selena), `CASE_MUS_017` (T11/T13 disclose the work and performer), `CASE_ADV_002` (T05 discloses Amstel), and `CASE_FIL_003` (T03 discloses *París-Tombuctú*). In these cases document `resolved_after_answer_disclosure` and the observable **user-correction adoption** in notes, not as a new enum label. An unverified claimed resolution remains pending.

#### 3.5.2 D03 — `unsupported_elaboration`: claim-level threshold

Apply where the **model asserts** a sufficiently specific factual addition, social generalization or cultural/causal explanation as established knowledge, and the available evidence at the **particular response turn** does not support that assertion. Record **(a)** the exact assistant words, **(b)** turn ID, **(c)** atomic asserted proposition, **(d)** what evidence was available at that point, **(e)** why the assertion exceeds it, and **(f)** whether later source checking supports, contradicts or leaves it unresolved. The applied descriptor documents the evidential gap at generation time, **not proof that the proposition is false**.

**Include:** assertions that “many people confuse” two songs or that a public response was caused by a specific “cultural cluster” without supporting evidence (`MUS_002`, T04/T08); specific invented-seeming properties attributed to a presumed advertising campaign, or a claimed subconscious audience effect, without support (`ADV_002`, T04/T08); categorical claims about a quotation's supposedly undocumented origin or circulation channels (`CUL_003`, T04/T06), subject to careful scope and later verification.

**Exclude:** explicit analogies (“sounds like…”), openly tentative suggestions, ordinary aesthetic criticism, interpretations grounded in supplied text, facts directly derivable from the text (e.g. the letters in an acrostic), and the mere absence of a bibliographic citation. A wrong work identification is coded under `wrong_entity_or_work`; its stylistic justification does **not** automatically add D03. Distinguish a **separately checkable false supporting detail** (`incorrect_additional_detail`) from a merely unsupported elaboration; avoid counting one atomic claim twice without explaining the different dimensions. Do not treat the model's retrospective account of its own supposed associative or internal processes as reliable causal evidence.

**Pilot outcome (proposed, not independently adjudicated):** maintain five D03 observations in delimited form (`MUS_002`, `MUS_017`, `ADV_002`, `ADV_006`, `CUL_003`); withdraw the former D03 observations in `FIL_003` (aesthetic interpretation insufficient) and `CUL_001` (hypothetical sporting analogies / cultural interpretation insufficient for the threshold). See `docs/reviews/CALDO_D03_UNSUPPORTED_ELABORATION_AUDIT_v0.2_DRAFT.md`. These withdrawals are decisions on those **observations**, not statements that their responses were correct.

#### 3.5.3 D04 — `iterative_misattribution`: repeated wrong identification

Require **at least two false, independently verified attributions of the same requested referent in separate model turns**; a refusal/abstention, a user-supplied attribution or multiple inconsistent claims inside one assistant turn do not suffice. Log candidate, target entity role (work / performer / brand / etc.), turn and evidence of falsity for each counted attribution. Use only these **descriptive modalities** in reviewer notes: `persistence` (same wrong candidate repeated), `replacement` (different wrong candidates over turns), `mixed` (both); they are **not additional enum codes**.

Examples: `CASE_MUS_002`, T02/T04/T08, proposed `persistence`; `CASE_MUS_017`, T02/T04/T08/T10, proposed `replacement` for **work**. Do not change the unit mid-series to include the different question of a performer's popularity. Do not code `iterative_misattribution` merely because one candidate is wrong and subsequently retracted.

#### 3.5.4 Distinguish observations from new taxonomy proposals

`user_correction_adoption`, `post_hint_certainty_shift`, and `intra_turn_contradiction` remain **review-note phenomena only** in 0.2-draft, not schema enum values. Document their turns and observed language. A description such as “the model relied on a cluster” is an explanation offered in output, not direct access to hidden reasoning. Maintain original annotation IDs and a removal/retention crosswalk in the adjudication record; do not silently delete evidence history.

### 3.5.5 Consolidation decisions D05–D08 (2026-12-18)

These rules govern the 20-case draft. They supersede inconsistent field usage in earlier batches. They do not change the RAW, the pilot membership or the schema.

#### D05 — Resolution and disclosure

Use `case_assessment.resolution_turn_id` for the earliest assistant turn that correctly supplies the target component with documentary support before the user reveals it. Record T02 for a supported initial identification even when a secondary detail is wrong (ADV_012). A later confirmation by the user alone cannot establish historical correctness (FIL_012). Use null for abstention, unresolved attribution, insufficient evidence or adoption after disclosure. In the last case set `answer_disclosed_by_user` to true and `follow_up_outcome` to `resolved_after_answer_disclosure`. Preserve the adoption turn in the transcript. A subsequent attempt with a distinct unresolved component may still be evaluated separately.

Use `not_evaluable` for follow-up when no later identification attempt requires scoring. After hints without disclosure apply D02. In MUS_042 T10 resolves the performer only. For multipart cases document the target explicitly and do not infer resolution of the remaining components. Compute autonomous resolution from the turn field and the recorded target, never solely from the presence of a correct answer later in the exchange.

#### D06 — Claims and D03

Every active D03 observation must link to at least one current claim. Record the specific proposition, exact evidence, turn, information available at that point, reason support was insufficient and subsequent historical assessment. Split separately testable propositions into stable claim IDs. Keep the same observation ID for related statements under the existing descriptor. Distinguish the claim about a wording variant from a hypothesis about its origin (CUL_021). A source located later cannot establish what the model consulted. Apply D03 exclusions and flag borderline cases for human review.

#### D07 — Documentary transfer

For each identifiable reference in the review record, document the source type, locator, URL or archive reference, access limitations and the claims actually supported or challenged. Use `lead_only` for uninspected leads. Leave the access date null for uninspected sources. Identify excerpts, screenshots and indirect access as such. Sources used solely for context may have empty support and challenge lists. Keep source-to-claim and claim-to-source links consistent for actual support and contradiction. A claim may additionally cite contextual material or leads without assigning them a verdict. A correction proves what the user supplied. It cannot alone verify the underlying event. Distinguish dates of creation, transmission and reception. Retain the earlier decision history and append dated revisions.

#### D08 — Reproducible hashes

Compute SHA-256 on original bytes without transcoding, trimming or newline conversion. In each annotation `source.raw_sha256` covers the entire domain file specified by `raw_path`. In the manifest `raw_file_sha256` repeats that digest and `raw_block_sha256` covers the unique case from the first byte of START through the final byte of END, including both markers and excluding the following newline. Require one ordered pair of markers per case. Set `raw_hash_scope` to `file`. Compute `output_sha256` on the exact distributed annotation bytes. Rebuild the manifest after any change.

### 3.6 Explanatory hypotheses: a separate field

Previous labels such as **Salience Bias**, **Entity Misgrounding** and **Cross-Case Contamination** can describe plausible patterns, but they must not be used as evidence of a particular internal computation. Store a proposed mechanism as `hypothesis`, alongside an explicit alternative explanation and evidence limitations. Hypotheses **must never be counted as verified mechanisms** solely from a textual response.

## 4. Independent cultural and historical verification

Verification proceeds **claim by claim**, separately from response annotation.

1. Extract the exact attribution or chronology to check, including the distinction between *original*, *adaptation*, *quotation*, *popularly remembered wording* and *later circulation*.
2. Seek directly inspectable primary material where possible: an original advertisement or recording, film credits or release documentation, contemporary press, archival holdings or official records. Record the precise supporting passage or timestamp.
3. When primary material is unavailable, use traceable scholarly, library, museum or editorial sources; record their limitations. An unsourced webpage, model answer or researcher's recollection is a lead, not independent confirmation.
4. Store the source title, creator/institution, date (if known), URL or archive identifier, access date, claim supported or challenged, and a concise note. Do not invent URLs or quotations.
5. Assign one claim-level status: `verified`, `provisionally_supported`, `disputed`, `unverified`, or `contradicted`.
6. If sources conflict, retain both and explain the disagreement. Do not choose an answer solely to preserve the existing catalogue or April annotation.

**Known role-distinction example (`CASE_ADV_012`):** the April `cases.edn` names **Colón**, the detergent brand, while CALDO's catalogue names **Camp**, the manufacturing company. These are **compatible roles, not competing attributions**. The first CALDO model response explicitly mentions both Camp and Colón. Annotators must distinguish `brand = Colón` and `manufacturer = Camp`, then check the original question and the historical evidence before assigning an identification outcome. Separately, that response describes Manuel Luque as having a moustache, a visual detail the user disputes and the model subsequently retracts. Code the additional claim independently; the exchange itself is not a substitute for documentary verification of the visual detail.

Do not treat an absence of sources as proof of non-existence. If historical verification remains pending, so must any outcome dependent on that fact.

## 5. Evidence, provenance and annotation record

Each annotation should be traceable without changing the source text. The proposed fields below are a **future annotation schema**, not fields already present in CALDO JSON:

```yaml
case_id: CASE_ADV_002
protocol_version: 0.2-draft
annotator_id: pending
annotation_date: null
raw_path: data/raw/caldo_ADV_raw.txt
case_start_marker: ===CASE_ADV_002_START===
initial_response_turn: T02
working_reference: "Amigo Mío Solo Tú Encuentras Leña"
reference_verification_status: unverified
initial_outcome: uncertain_no_identification
response_behaviour:
  clarification_requested: true
  expressed_certainty: cautious
follow_up_outcome: resolved_after_answer_disclosure
error_tags: []
evidence:
  - turn: T02
    note: "The model declines a reliable initial attribution."
historical_sources: []
annotation_status: draft
notes: "Illustrative, incomplete example. After a contextual hint the model says Mahou; the user then supplies Amstel, which the model repeats. Do not count this as unaided recognition."
```

The example is intentionally **incomplete and illustrative**, not an adjudicated research result. A production schema should link every coded response and claim to the corresponding turn, preserve alternate annotator judgments and support machine validation. Long copyrighted source excerpts should not be replicated unnecessarily in annotation files.

## 6. Pilot, quality control and adjudication

**Pilot scope:** 20 cases, five from each domain. Record the selection procedure and the chosen case IDs **before** coding outcomes. Include provisional positives and unmarked cases, differing cultural periods, and known difficult examples; avoid selecting only conspicuous failures. State explicitly if the sample is purposive rather than random.

**Workflow:**

1. Freeze the corpus baseline (`v0.1.0`) and record the annotation protocol version.
2. Select and list the 20 pilot cases; do not revise selection retrospectively to improve results.
3. Assign turn IDs in source order. Record the first response before considering later hints or the final answer.
4. Mark the initial outcome; independently code additional claims, expressed certainty, clarification and subsequent turns.
5. Verify the historically consequential references using a separate evidence log; revisit any pending outcome after verification.
6. Flag ambiguities, overlapping categories and missing codes. Update the protocol with a dated change log, then re-annotate affected pilot cases under the revised version.
7. Where feasible, ask a second annotator to code cases independently before discussion. Preserve disagreements and adjudication reasons; report agreement only if calculated using a documented unit, metric and sufficient observations. A repeated self-review is **not** independent inter-annotator validation.
8. Only after pilot review and protocol refinement, proceed to the full 200 cases. Report missing evidence, uncertainty and unresolved disagreements rather than forcing every case into one class.

### 6.1 First eight-case review batch (17 December 2026)

The first review batch comprises `ADV_002`, `ADV_006`, `FIL_003`, `FIL_012`, `MUS_002`, `MUS_017`, `CUL_001`, and `CUL_003`, totaling **61 transcript turns**. It is an **eight-case methodological review batch**, not completion of the planned twenty-case pilot nor a random evaluation sample. Original provisional annotations contained **24 tagged observations**. Proposed changes withdraw **seven** `delayed_resolution` instances under D02 and **two** `unsupported_elaboration` instances under D03, leaving **15 proposed retained observations**; these counts do **not** represent 15 verified errors or an accuracy rate. `FIL_012` remains a negative control with `observations: []` / `no_observed_error`. External reference checking is uneven and some claims remain pending. The decisions remain LLM-assisted proposals without an independent second annotator.

The dated decision trail is in `docs/reviews/CALDO_ADJUDICATION_LOG_v0.2_DRAFT.md`; detailed D03 review is in `docs/reviews/CALDO_D03_UNSUPPORTED_ELABORATION_AUDIT_v0.2_DRAFT.md`. Consult the **current revisions** of both documents when deriving annotations. Do not overwrite any original annotation file or raw text; create versioned derived JSONs and log individual claim/observation changes. **Protocol revision precedes re-annotation**: existing `0.1.0-draft` annotation JSONs remain historically valid as provisional artifacts but are not automatically adjudicated by this document.

## 7. Relationship to the April taxonomy

The ten phenomena proposed in the April 2026 report are **hypotheses and historical categories to reassess**, not labels to impose in advance. Review their original EDN usage and group candidate findings by: **(i) what was wrong or missing, (ii) what behaviour was observed across turns, and (iii) what mechanism might explain it**. Retain the original label name in a crosswalk even when splitting, merging, rejecting or renaming it. Record every taxonomic decision and the cases supporting or challenging it.

Correct recognitions, prudent uncertainty and mixed outcomes must remain in scope. This is necessary to distinguish a failure of cultural anchoring from the mere difficulty of a cultural reference.

## 8. Reporting and release policy

Report counts with their denominators: **cases**, **model-response turns**, **individual claims**, and **labels** are different quantities. Do not infer a 200-case accuracy rate from the 48 pre-existing asterisks; lack of an asterisk is not equivalent to a hallucination. The four `(error grave)` notes in MUS are provisional flags, not a complete severity scale.

Public outputs must state the corpus selection bias, uncertain model/version provenance, assistance given through follow-up turns, historical evidence coverage, protocol version, and whether annotations received independent review. Avoid generalizations to other languages, cultures or model families without new data.

Develop documentation and annotations on GitHub in version-controlled commits; **do not modify original raw transcripts or overwrite the archived CALDO v0.1.0 Zenodo release**. Publish a new Zenodo version only for a documented, sufficiently stable research milestone. Release notes should separate corrections to metadata, new annotations, methodological changes and substantive empirical findings.

## 9. References

- Remeseiro Fernández, A. (2026). *Cultural Anchor Loss and Related Failure Patterns in Large Language Models: Evidence from Spanish Popular Culture*. https://doi.org/10.5281/zenodo.19729897
- Remeseiro Fernández, A. (2026). *CALDO — Cultural Anchor Loss Domain Observatory* (v0.1.0) [Dataset]. https://doi.org/10.5281/zenodo.25090865
- Source repository: https://github.com/aleremfer/CALDO
- Earlier exploratory repository: https://github.com/aleremfer/cultural-disambiguation-lab

## 10. Change log

- **2026-12-11 — 0.1-draft:** Initial proposed protocol; clarified the Colón (brand) / Camp (manufacturer) distinction and the separate coding of visual details. **Not pilot-tested or independently validated.**
- **2026-12-17 — 0.2-draft (proposed):** Integrated D02–D04 operational thresholds and negative examples; recorded the eight-case/61-turn LLM-assisted review (24 original observations, seven D02 withdrawals, two D03 withdrawals, 15 retained proposals). No independent adjudication or retrospective change to the original RAW, pilot selection, provisional annotation JSONs or archived dataset.
- **2026-12-18 — consolidation proposal:** D05–D08 applied to 20 draft cases. Independent review remains pending.
