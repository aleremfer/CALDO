# CALDO pilot validation

Run these commands from the repository root using a dedicated Python environment.

~~~sh
python3 -m venv .venv-pilot
.venv-pilot/bin/python -m pip install -r requirements-pilot.txt
.venv-pilot/bin/python scripts/validate_annotations.py
.venv-pilot/bin/python -m unittest discover -s tests -p test_validate_annotations.py -v
~~~

The separate **Validate CALDO pilot** workflow runs on pushes, pull requests and manual dispatch. The existing corpus workflow remains independent. CI uses Python 3.11. The dependency file includes a compatibility pin for Python 3.8 and 3.9.

The validator reads the v0.2 draft schema, the selection table in docs/methodology/PILOT_SELECTION.md, the four RAW files, the pilot manifest and the 20 CASE files. It expects the current selection table layout, five cases per domain and one file per case. Exit code 0 means that the implemented checks passed. A nonzero status indicates invalid input or a missing prerequisite. Regression tests modify temporary copies only.

## Coverage

- Strict JSON decoding, Draft 2020-12 validation, identifiers, pilot membership, RAW line ranges, marker order, exact excerpts within the named turn and internal links.
- D02 and D04 check the recorded resolution sequence and repeated contradicted attributions. D05 checks the first eligible correct turn and prohibits autonomous credit after disclosure in this pilot. D06 checks D03 claim links. D07 checks reciprocal support and challenge links. Contextual citations can remain one-way.
- D08 uses SHA-256 on original bytes for schema, RAW, individual blocks and output files. Newline normalization is limited to excerpt matching. Per-case and aggregate counts must agree with the manifest. Historical input hashes and source URLs are outside the automated checks.

## Interpretation

REVIEW messages are nonblocking. ADV_019 records disclosure and appropriate uncertainty. FIL_001 records disclosure in the assessment and a correction in the turn. Preserve the transcript and review those choices before changing labels. Passing does not establish historical truth, independence of sources, intent or independent adjudication.

A digest mismatch requires inspecting the diff and line endings before approving any new manifest. This command never rewrites data or updates hashes.

## Reproduce the report

Run `.venv-pilot/bin/python scripts/analyze_pilot.py --check` to validate inputs and compare the generated [report](../results/PILOT_RESULTS_v0.2.md) byte for byte. Pilot CI runs this combined check before regression tests. With no flags the command prints Markdown. Use `--write` only after reviewing changes. Check the [limitations](../results/PILOT_LIMITATIONS.md) manually because this commentary is not generated. Preserve source line endings when extracting files.
