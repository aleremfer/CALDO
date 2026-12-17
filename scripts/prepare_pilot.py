#!/usr/bin/env python3
"""Prepare evidence-linked, unannotated CALDO pilot records from immutable RAW files."""
import argparse
import copy
import hashlib
import json
import re
import sys
from pathlib import Path

DEFAULT_CASES = ('CASE_ADV_002', 'CASE_FIL_003', 'CASE_MUS_002', 'CASE_CUL_001')
CASE_RE = re.compile(r'^CASE_(ADV|FIL|MUS|CUL)_[0-9]{3}$')
TURN_RE = re.compile(r'^-{2,3}\s+(\d{2}/\d{2}/\d{4}\s+\d{2}:\d{2})\s+@(Usuario|ChatGPT):\s?(.*)$')


def load_json(path):
    with path.open('r', encoding='utf-8') as f:
        return json.load(f)


def atomic_json(path, obj):
    tmp = path.with_suffix(path.suffix + '.tmp')
    try:
        with tmp.open('w', encoding='utf-8', newline='\n') as f:
            json.dump(obj, f, ensure_ascii=False, indent=2)
            f.write('\n')
        tmp.replace(path)
    finally:
        if tmp.exists():
            tmp.unlink()


def extract_case(raw, case_id):
    """Return inclusive 1-based source lines and original content; reject ambiguous markers."""
    lines = raw.splitlines(keepends=True)
    start_mark = f'==={case_id}_START==='
    end_mark = f'==={case_id}_END==='
    starts = [i for i, line in enumerate(lines) if line.strip() == start_mark]
    ends = [i for i, line in enumerate(lines) if line.strip() == end_mark]
    if len(starts) != 1 or len(ends) != 1 or ends[0] <= starts[0]:
        raise ValueError(f'{case_id}: expected exactly one ordered START/END pair; found {len(starts)} / {len(ends)}')
    a, b = starts[0], ends[0]
    return lines, a, b


def parse_turns(lines, begin, end, case_id):
    heads = []
    # begin/end are the marker positions; scan content between them.
    for i in range(begin + 1, end):
        match = TURN_RE.match(lines[i].rstrip('\r\n'))
        if match:
            heads.append((i, match))
    if not heads:
        raise ValueError(f'{case_id}: no recognized turn headers')
    turns = []
    first_assistant = True
    for n, (pos, match) in enumerate(heads):
        next_pos = heads[n + 1][0] if n + 1 < len(heads) else end
        # Include final content line, excluding trailing empty separators before next turn/END.
        last = next_pos - 1
        while last > pos and not lines[last].strip():
            last -= 1
        speaker = 'user' if match.group(2) == 'Usuario' else 'assistant'
        phase = None
        if speaker == 'assistant':
            phase = 'initial' if first_assistant else 'other_follow_up'
            first_assistant = False
        turns.append({
            'turn_id': f'T{n + 1:02d}',
            'source_order': n + 1,
            'speaker': speaker,
            'raw_timestamp': match.group(1),
            'raw_line_start': pos + 1,
            'raw_line_end': last + 1,
            'response_phase': phase,
            'user_input_type': ('initial_prompt' if n == 0 else 'other') if speaker == 'user' else None,
            'identification_outcome': None,
            'uncertainty_expression': None,
            'expressed_certainty': None,
            'clarification_requested': None,
            'notes': [],
        })
    return turns


def prepare(case_id, raw_file, template, schema, output_dir, force):
    if not CASE_RE.fullmatch(case_id):
        raise ValueError(f'Invalid case ID: {case_id}')
    domain = case_id.split('_')[1]
    raw_bytes = raw_file.read_bytes()
    raw = raw_bytes.decode('utf-8-sig')
    lines, a, b = extract_case(raw, case_id)
    turns = parse_turns(lines, a, b, case_id)
    if turns[0]['speaker'] != 'user':
        raise ValueError(f'{case_id}: first turn is not a user turn; review RAW')
    obj = copy.deepcopy(template)
    obj['case_id'] = case_id
    obj['domain'] = domain
    obj['source']['raw_path'] = f'data/raw/caldo_{domain}_raw.txt'
    obj['source']['case_start_marker'] = f'==={case_id}_START==='
    obj['source']['case_end_marker'] = f'==={case_id}_END==='
    obj['source']['raw_sha256'] = hashlib.sha256(raw_bytes).hexdigest()
    obj['source']['context_notes'] = [
        'Turn metadata was mechanically extracted; outcomes, patterns and historical claims require independent review.'
    ]
    obj['prompt']['turn_id'] = turns[0]['turn_id']
    # No semantic assessment, pattern assignment, or reference verification is performed.
    obj['turns'] = turns
    initial = next((t['turn_id'] for t in turns if t['speaker'] == 'assistant'), None)
    obj['case_assessment']['initial_response_turn_id'] = initial
    obj['review']['annotation_status'] = 'in_progress'
    obj['review']['review_notes'] = ['Mechanically prepared only; no human pattern annotation or claim verification has begun.']
    if schema:
        from jsonschema import Draft202012Validator
        Draft202012Validator.check_schema(schema)
        errors = sorted(Draft202012Validator(schema).iter_errors(obj), key=lambda e: str(list(e.absolute_path)))
        if errors:
            excerpt = '; '.join(f'{list(e.absolute_path)}: {e.message}' for e in errors[:5])
            raise ValueError(f'{case_id}: schema validation failed: {excerpt}')
    annotations_dir = output_dir / 'annotations'
    excerpts_dir = output_dir / 'extracted_cases'
    dest_json = annotations_dir / f'{case_id}.json'
    dest_txt = excerpts_dir / f'{case_id}.txt'
    if not force and (dest_json.exists() or dest_txt.exists()):
        raise FileExistsError(f'{case_id}: output exists; use --force to replace generated files')
    annotations_dir.mkdir(parents=True, exist_ok=True)
    excerpts_dir.mkdir(parents=True, exist_ok=True)
    # Exact original bytes of case, from marker to marker, preserving CRLF etc.
    original_lines = raw_bytes.splitlines(keepends=True)
    # For the pilot inputs markers correspond to the same physical lines in byte and text views.
    dest_txt.write_bytes(b''.join(original_lines[a:b + 1]))
    atomic_json(dest_json, obj)
    return {'case_id': case_id, 'domain': domain, 'turns': len(turns), 'user_turns': sum(t['speaker']=='user' for t in turns), 'assistant_turns': sum(t['speaker']=='assistant' for t in turns), 'source_lines': [a + 1, b + 1], 'schema_valid': bool(schema), 'annotation': str(dest_json), 'transcript': str(dest_txt)}


def main():
    project = Path(__file__).resolve().parent.parent
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--raw-dir', type=Path, default=project / 'data/raw', help='Directory with caldo_ADV_raw.txt etc.')
    p.add_argument('--schema', type=Path, default=project / 'schemas/ANNOTATION_SCHEMA.json')
    p.add_argument('--template', type=Path, default=project / 'templates/CASE_TEMPLATE.json')
    p.add_argument('--output-dir', type=Path, default=project / 'output')
    p.add_argument('--cases', nargs='+', default=list(DEFAULT_CASES))
    p.add_argument('--force', action='store_true', help='Replace previously generated outputs (not RAW)')
    args = p.parse_args()
    try:
        from jsonschema import Draft202012Validator  # noqa: F401
    except ImportError:
        p.error('jsonschema is required for actual schema validation. Install: python3 -m pip install -r requirements.txt (prefer a venv).')
    try:
        template = load_json(args.template)
        schema = load_json(args.schema)
        descriptors = schema['properties']['observations']['items']['properties']['code']['enum']
        print(f'Loaded {len(descriptors)} schema descriptors: {", ".join(descriptors)}')
        # Avoid partial runs from missing input files or preexisting outputs.
        for case in args.cases:
            if not CASE_RE.fullmatch(case):
                raise ValueError(f'Invalid case ID: {case}')
            domain = case.split('_')[1]
            source = args.raw_dir / f'caldo_{domain}_raw.txt'
            if not source.is_file():
                raise FileNotFoundError(f'Missing RAW: {source}')
            if not args.force and ((args.output_dir/'annotations'/f'{case}.json').exists() or (args.output_dir/'extracted_cases'/f'{case}.txt').exists()):
                raise FileExistsError(f'Output already exists for {case}; use --force to replace generated outputs')
        summary = []
        for case in args.cases:
            source = args.raw_dir / f'caldo_{case.split("_")[1]}_raw.txt'
            result = prepare(case, source, template, schema, args.output_dir, args.force)
            summary.append(result)
            print(f'{case}: {result["turns"]} turns ({result["user_turns"]} user, {result["assistant_turns"]} assistant); JSON schema VALID')
        manifest = args.output_dir / 'pilot_manifest.json'
        atomic_json(manifest, {'descriptors_from_schema': descriptors, 'cases': summary, 'note': 'Prepared records are NOT classified, verified or reviewed.'})
        print('Finished. Annotations are blank by design; see output/pilot_manifest.json.')
    except (OSError, ValueError, KeyError) as error:
        print(f'ERROR: {error}', file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
