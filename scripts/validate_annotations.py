"""Read-only validator for the CALDO v0.2 pilot. Python 3.8+."""
import hashlib
import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
FOLDER = Path("data/annotations/v0.2-draft")
SCHEMA = Path("schemas/ANNOTATION_SCHEMA_v0.2_DRAFT.json")
SELECTION = Path("docs/methodology/PILOT_SELECTION.md")
DOMAINS = ("ADV", "CUL", "FIL", "MUS")
COUNTS = ("turns", "claims", "active_observations", "historical_sources", "excerpts_checked")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_pairs(items):
    result = {}
    for key, value in items:
        require(key not in result, "duplicate JSON key " + key)
        result[key] = value
    return result


def read(path):
    try:
        return json.loads(path.read_bytes(), object_pairs_hook=unique_pairs,
                          parse_constant=lambda x: require(False, "invalid constant " + x))
    except ValueError as exc:
        raise ValueError("{}: {}".format(path, exc)) from exc


def index(records, field):
    result = {x[field]: x for x in records}
    require(len(records) == len(result), "duplicate " + field)
    return result


def compare(obj, **expected):
    for k, v in expected.items():
        require(type(obj.get(k)) is type(v) and obj[k] == v,
                "{} expected {!r}, found {!r}".format(k, v, obj.get(k)))


def links(values, targets, label):
    require(set(values) <= set(targets), "unknown " + label + " " + str(values))


def check_case(a, row, raw, filename, warnings):
    k = row["case_id"]
    domain = k.split("_")[1]
    path = "data/raw/caldo_{}_raw.txt".format(domain)
    compare(a, case_id=k, domain=domain, schema_version="0.2.0-draft",
            protocol_version="0.2-draft")
    start, end = ["===" + k + "_" + suffix + "===" for suffix in ("START", "END")]
    compare(a["source"], raw_path=path, case_start_marker=start, case_end_marker=end,
            raw_sha256=digest(raw), corpus_version="v0.1.0")
    first, last = start.encode(), end.encode()
    require(raw.count(first) == raw.count(last) == 1, "D08 marker count")
    left, right = raw.index(first), raw.index(last)
    require(left < right, "D08 marker order")
    block = raw[left:right + len(last)]
    lines = raw.decode("utf-8").splitlines()
    lower, upper = lines.index(start)+1, lines.index(end)+1
    turns = index(a["turns"], "turn_id")
    claims = index(a["claims"], "claim_id")
    obs = index(a["observations"], "observation_id")
    sources = index(a["historical_sources"], "source_id")
    assessment = a["case_assessment"]
    texts = {}
    for pos, (tid, t) in enumerate(turns.items(), 1):
        lo, hi = t["raw_line_start"], t["raw_line_end"]
        require(t["source_order"] == pos and lower < lo <= hi < upper, tid + " RAW span/order")
        texts[tid] = "\n".join(lines[lo-1:hi])
        lower = hi
    require(turns[a["prompt"]["turn_id"]]["speaker"] == "user", "prompt speaker")
    assistants = [i for i in turns if turns[i]["speaker"] == "assistant"]
    require(assistants and assessment["initial_response_turn_id"] == assistants[0], "initial turn")
    rid = assessment["resolution_turn_id"]
    disclosed = assessment["answer_disclosed_by_user"]
    follow = assessment["follow_up_outcome"]
    explicit = [i for i, t in turns.items() if t["user_input_type"] == "answer_disclosed"]
    require(not explicit or disclosed, "D05 disclosure flag missing")
    if disclosed:
        require(rid is None, "D05 disclosure with autonomous resolution")
        if not explicit or follow != "resolved_after_answer_disclosure":
            warnings.append(k + ": review disclosure labels and follow-up (" + follow + ")")
    if follow == "resolved_after_answer_disclosure":
        require(disclosed, "D05 disclosure missing")
    correct = [i for i in assistants if turns[i]["identification_outcome"] == "correct"]
    if not disclosed:
        require(rid == (correct[0] if correct else None), "D05 first correct turn")
    if follow == "resolved_without_answer_disclosure":
        require(rid and not disclosed, "D05 missing autonomous resolution")
    for cid, c in claims.items():
        require(c["turn_id"] in assistants, cid + " assistant turn")
        links(c["source_ids"], sources, "source")
    for sid, s in sources.items():
        support, challenge = map(set, (s["claim_ids_supported"], s["claim_ids_challenged"]))
        require(not support & challenge, "D07 source conflict " + sid)
        links(support | challenge, claims, "claim")
        for cid in support | challenge:
            require(sid in claims[cid]["source_ids"], "D07 missing reverse link " + sid + "/" + cid)
    for oid, o in obs.items():
        ids = o["claim_ids"]
        links(ids, claims, "claim")
        evidence_turns = {e["turn_id"] for e in o["evidence"]}
        if o["code"] == "unsupported_elaboration":
            require(ids and all(claims[i]["turn_id"] in evidence_turns and
                                any(e["turn_id"] == claims[i]["turn_id"] for e in claims[i]["evidence"])
                                for i in ids), "D06 claim/evidence " + oid)
        if o["code"] == "delayed_resolution":
            require(rid in assistants[1:] and not disclosed and rid in evidence_turns
                    and follow == "resolved_without_answer_disclosure", "D02 delayed resolution")
        if o["code"] == "iterative_misattribution":
            wrong = {claims[i]["turn_id"] for i in ids if claims[i]["assessment"] == "contradicted"}
            require(len(wrong & evidence_turns) >= 2, "D04 repeated attribution")
    for item in a["hypotheses"]:
        links(item.get("observation_ids", []), obs, "observation")
        links(item.get("evidence_turn_ids", []), turns, "turn")
    for decision in a["review"]["adjudication_decisions"]:
        links(decision["evidence_turn_ids"], turns, "decision turn")
        target = decision["revised_observation_id"]
        require(target is None or target in obs, "decision target")
        if decision["action"] == "remove":
            require(target is None and decision["original_observation_id"] not in obs, "removed observation")
    excerpts = 0
    for item in list(claims.values()) + list(obs.values()):
        for e in item["evidence"]:
            quote = e["excerpt"].replace("\r\n", "\n").replace("\r", "\n")
            require(quote.strip() and quote in texts[e["turn_id"]], "RAW excerpt " + e["turn_id"])
            excerpts += 1
    if row["source_kind"] == "domain_raw":
        compare(row, source_sha256=digest(raw), source_file=Path(path).name)
    compare(row, domain=domain, raw_path=path, raw_file_sha256=digest(raw),
            raw_block_sha256=digest(block), raw_hash_scope="file", raw_hash_match=True,
            schema_valid=True, cross_reference_valid=True, excerpts_valid=True,
            turns=len(turns), claims=len(claims), active_observations=len(obs),
            historical_sources=len(sources), excerpts_checked=excerpts,
            review_status=a["review"]["review_status"], output_file=filename.name,
            output_sha256=digest(filename.read_bytes()))


def validate(root=ROOT):
    folder = root / FOLDER
    manifest = read(folder / "VALIDATION_MANIFEST.json")
    schema = read(root / SCHEMA)
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    compare(manifest, release="v0.2-draft", source_corpus="v0.1.0")
    compare(manifest["validation"], schema_file=SCHEMA.as_posix(),
            schema_sha256=digest((root / SCHEMA).read_bytes()), raw_sha256_verified=True,
            cross_reference_checks=True, pilot_selection_match=True, unique_case_ids=True,
            raw_files_match_pilot_selection=True)
    pilot = (root / SELECTION).read_text(encoding="utf-8")
    require("pilot_id: " + manifest["pilot_id"] in pilot, "pilot_id mismatch")
    rows = index(manifest["cases"], "case_id")
    selected = re.findall(r"^\|\s*`(CASE_[A-Z]{3}_\d{3})`\s*\|", pilot, re.M)
    require(len(rows) == len(selected) == 20 and set(rows) == set(selected), "pilot membership")
    names = {k + "_ANNOTATED_v0.2_DRAFT.json" for k in rows}
    require({p.name for p in folder.glob("CASE_*.json")} == names, "missing or extra case file")
    summary = manifest["summary"]
    warnings = []
    for domain in DOMAINS:
        subset = [r for k,r in rows.items() if k.startswith("CASE_" + domain + "_")]
        require(len(subset) == 5, "domain balance " + domain)
        file = root / "data/raw" / ("caldo_" + domain + "_raw.txt")
        raw = file.read_bytes()
        require(re.search(r"\|\s*`" + re.escape(file.name) + r"`\s*\|\s*`" + digest(raw) + "`", pilot),
                "RAW digest mismatch " + file.name)
        for row in subset:
            path = folder / (row["case_id"] + "_ANNOTATED_v0.2_DRAFT.json")
            a = read(path)
            error = next(validator.iter_errors(a), None)
            if error:
                raise ValueError("{} {}: {}".format(path.name, error.json_path, error.message))
            try:
                compare(a, pilot_id=manifest["pilot_id"])
                check_case(a, row, raw, path, warnings)
            except (ValueError, KeyError, TypeError) as exc:
                raise ValueError("{}: {}".format(path.name, exc)) from exc
        compare(summary["by_domain"][domain], cases=5,
                **{f: sum(r[f] for r in subset) for f in COUNTS})
    compare(summary, cases=len(rows), pending_review=sum(r["review_status"] == "pending" for r in rows.values()),
            **{f: sum(r[f] for r in rows.values()) for f in COUNTS})
    return summary, warnings


if __name__ == "__main__":
    try:
        totals, notices = validate()
    except Exception as exc:
        sys.exit("FAIL: {}".format(exc))
    for warning in notices:
        print("REVIEW:", warning)
    print("PASS:", ", ".join("{}={}".format(k, v) for k, v in totals.items() if k != "by_domain"))
