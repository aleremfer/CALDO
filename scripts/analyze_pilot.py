"""Reproduce the CALDO v0.2 pilot report with Python 3.8+."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
REL = Path("data/annotations/v0.2-draft")
REPORT = Path("docs/results/PILOT_RESULTS_v0.2.md")


def initial(d):
    key = d["case_assessment"]["initial_response_turn_id"]
    return next(t["identification_outcome"] for t in d["turns"] if t["turn_id"] == key)


def route(d):
    a = d["case_assessment"]
    if a["answer_disclosed_by_user"]:
        return "User disclosure / " + a["follow_up_outcome"]
    if a["resolution_turn_id"]:
        if a["resolution_turn_id"] == a["initial_response_turn_id"]:
            return "Initial identification"
        return "Later identification before disclosure"
    return "No recorded resolution or disclosure"


def table(headers, rows):
    def line(cells):
        return "| " + " | ".join(map(str, cells)) + " |"
    return "\n".join([line(headers), line(["---"] * len(headers))] + [line(r) for r in rows])


def report(root):
    folder = root / REL
    files = sorted(folder.glob("CASE_*_ANNOTATED_v0.2_DRAFT.json"))
    cases = [json.loads(p.read_bytes()) for p in files]
    domains = sorted({d["domain"] for d in cases})
    groups = [[d for d in cases if d["domain"] == k] for k in domains] + [cases]
    manifest = hashlib.sha256((folder / "VALIDATION_MANIFEST.json").read_bytes()).hexdigest()
    obs = lambda d: len(d["observations"])
    active = sum(bool(obs(d)) for d in cases)
    total = sum(map(obs, cases))
    correct = [d for d in cases if initial(d) == "correct"]
    overlap = [d["case_id"][5:] for d in correct if obs(d)]
    pending = sum(d["review"]["review_status"] == "pending" for d in cases)
    sources = Counter(s["source_type"] for d in cases for s in d["historical_sources"])
    parts = [
        "# CALDO · pilot results · v0.2 draft",
        "Pilot `%s` · %d cases pending independent review. "
        "[Scope and limitations](PILOT_LIMITATIONS.md)" % (cases[0]["pilot_id"], pending),
        "## Identification and observation counts",
        f"**{active} of {len(cases)} cases** contain at least one active observation. "
        f"The remaining {len(cases)-active} have none. The {total} records describe features "
        "of exchanges. They cannot be treated as a count of verified errors.",
        f"Of {len(correct)} cases initially coded `correct`, **{len(overlap)} also carry "
        f"observations** ({', '.join(overlap) or 'none'}). Identification concerns the target. "
        "Observations can concern a separate detail, a wording variant or a later turn."
    ]
    rows = []
    for label in sorted(set(map(initial, cases))):
        g = [d for d in cases if initial(d) == label]
        n = sum(bool(obs(d)) for d in g)
        rows.append([label, len(g), n, len(g)-n, sum(map(obs, g))])
    parts.append(table(["First response", "Cases", "With observations", "Without", "Records"], rows))
    rows = []
    for key, g in zip(domains + ["Total"], groups):
        rows.append([key, len(g), sum(bool(obs(d)) for d in g)] +
                    [sum(len(d[k]) for d in g) for k in
                     ("turns", "claims", "observations", "historical_sources")])
    parts += ["## Coverage by domain",
              table(["Domain", "Cases", "With observations", "Turns", "Claims", "Observations", "Source records"], rows),
              "ADV = advertising, CUL = popular culture, FIL = film, MUS = music. "
              "Source records by type: " + ", ".join(f"{k} ({v})" for k,v in sorted(sources.items())) +
              ". Records may share a source. Leads require follow-up."]
    counts = [Counter(o["code"] for d in g for o in d["observations"]) for g in groups]
    codes = sorted(counts[-1], key=lambda k: (-counts[-1][k], k))
    rows = [[code] + [c[code] for c in counts] +
            [sum(any(o["code"] == code for o in d["observations"]) for d in cases)] for code in codes]
    parts += ["## Active observations by code",
              table(["Code"] + domains + ["Records", "Distinct cases"], rows),
              "Each observation contributes once. A case may appear in several rows. "
              "Historical removals are excluded.",
              "## Resolution and disclosure",
              "The first response is located by initial_response_turn_id. "
              "The table below gives one path per case, using answer_disclosed_by_user first, "
              "then resolution_turn_id for cases without disclosure. After disclosure the recorded "
              "follow-up describes the exchange without crediting independent recognition.",
              table(["Path", "Cases", "Case IDs"], [
                  [r, sum(route(d)==r for d in cases),
                   ", ".join(d["case_id"][5:] for d in cases if route(d)==r)]
                  for r in sorted(set(map(route, cases)))]),
              "## Case index",
              "Follow each link to inspect the draft. A dash means no eligible resolution turn was recorded. "
              "Observation codes refer to the full exchange."]
    rows = []
    for d, p in zip(cases, files):
        a = d["case_assessment"]
        rows.append([f"[{d['case_id'][5:]}](../../{REL.as_posix()}/{p.name})", initial(d),
                     "yes" if a["answer_disclosed_by_user"] else "no", a["resolution_turn_id"] or "—",
                     ", ".join(o["code"] for o in d["observations"]) or "None"])
    parts += [table(["Case", "Initial", "Disclosed", "Resolution", "Active codes"], rows),
              "## Reproduction",
              "Follow the [environment setup](../tools/VALIDATE_ANNOTATIONS.md). From the repository root run "
              "`.venv-pilot/bin/python scripts/analyze_pilot.py --check`. "
              "Use `--write` to regenerate after reviewing input changes. Both commands validate first. "
              "Record the Git commit separately when citing results.",
              f"[Manifest](../../{REL.as_posix()}/VALIDATION_MANIFEST.json) SHA-256: `{manifest}`"]
    return ("\n\n".join(parts)+"\n").encode("utf-8")


def validated(root):
    subprocess.run([sys.executable, str(root / "scripts/validate_annotations.py")],
                   cwd=str(root), check=True, stdout=sys.stderr)
    return report(root)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--check", action="store_true", help="compare the report byte for byte")
    modes.add_argument("--write", action="store_true", help="regenerate the results file")
    args = parser.parse_args()
    data = validated(ROOT)
    path = ROOT / REPORT
    if args.check:
        if not path.is_file() or data != path.read_bytes():
            sys.exit("FAIL: missing or stale report")
        print("PASS: pilot report matches validated annotations")
    elif args.write:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
    else:
        sys.stdout.buffer.write(data)
