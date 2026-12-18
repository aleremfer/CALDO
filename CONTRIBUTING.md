# Reviewing and contributing to CALDO

Use a GitHub issue for a question or a correction that needs discussion. Use a pull request for a proposed change. A source correction, a coding disagreement and a software defect need different evidence.

## Report a case or source issue

Copy the following fields into the report. Use “unknown” where appropriate.

- Repository commit and case ID
- Turn and speaker, claim ID and observation ID if present
- Short exact excerpt and its location
- Current interpretation and proposed change
- Applicable [protocol rule](docs/methodology/ANNOTATION_PROTOCOL_v0.2_DRAFT.md)
- Source title, creator or publisher, date, URL, access date and page or timestamp
- What the source supports or contradicts, and what remains uncertain
- Prior exposure to the draft, tools used and any assistance received

For example, when disputing a delayed resolution, identify the earliest eligible answer and quote the preceding hint. Explain whether that hint already gave the answer away. For a disputed quotation, distinguish the recorded wording, a later transcription and a popular variant.

Link to material you can share. Omit private details and avoid uploading third-party recordings or scans without permission. Flag secondary accounts that repeat a common source.

## Independent review

For a fresh assessment, read the RAW exchange and the protocol before opening the draft or decision log. Save a dated first assessment separately and record any prior exposure. If you have already seen the draft, disclose that and describe the review as informed by it.

Compare decisions by case, turn and claim. Record disagreements and reasons, including unresolved ones. Preserve the earlier assessment and distinguish the reviewer’s judgment from any later adjudication. Passing tests or accepting a pull request alone does not establish independent agreement.

## Submit a change

- Work on a branch. Keep RAW transcripts and historical inputs intact. Report suspected transcription defects with their location.
- Keep one draft file per case. Preserve existing IDs and document proposed removals in the review history. Avoid parallel files with revision suffixes.
- For annotation changes, reconcile affected claims, evidence links, decision records and [manifest](data/annotations/v0.2-draft/VALIDATION_MANIFEST.json) counts and hashes. Explain each changed digest. Do not alter source files to silence a mismatch.
- For software defects, include the command, Python version, expected result and actual output. Add a regression test when possible.
- Follow the [validation guide](docs/tools/VALIDATE_ANNOTATIONS.md). Include test results and outstanding review notices in the pull request. For documentation changes, check links and reconcile any counts with the underlying files.
