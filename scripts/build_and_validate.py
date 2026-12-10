#!/usr/bin/env python3
"""Build and validate CALDO structured metadata against immutable raw transcripts.

Usage from repository root:
    python scripts/build_and_validate.py --write
    python scripts/build_and_validate.py --check
Only the data/structured/*.json files are written; raw files are never modified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

DOMAINS = ('ADV', 'FIL', 'MUS', 'CUL')
CATALOG_RE = re.compile(r'^-\s*(CASE_(ADV|FIL|MUS|CUL)_\d{3})\s*:\s*"(.*?)"\s*\(([^)]*)\)\s*-\s*(.+?)\s*$')
MARKER_RE = re.compile(r'^===CASE_(ADV|FIL|MUS|CUL)_(\d{3})_(START|END)===\s*$', re.MULTILINE)


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def temporal_info(text: str) -> dict:
    """Preserve original date text; make no unsupported chronological inference."""
    value = text.strip()
    if re.fullmatch(r'\d{4}', value):
        return {'year': int(value), 'date_precision': 'year'}
    if re.fullmatch(r'circa\.?\s+\d{4}', value, re.I):
        return {'year': int(re.search(r'\d{4}', value).group()), 'date_precision': 'approximate'}
    if re.fullmatch(r'\d{4}-\d{4}', value):
        return {'year': None, 'date_precision': 'range'}
    if re.fullmatch(r'\d{4}/\d{4}', value):
        return {'year': None, 'date_precision': 'alternatives'}
    if re.match(r'^desde \d{4}', value, re.I):
        return {'year': None, 'date_precision': 'since'}
    if re.match(r'^años \d{2}', value, re.I):
        return {'year': None, 'date_precision': 'decade'}
    if re.match(r'^\d{4},', value):
        return {'year': int(value[:4]), 'date_precision': 'year_with_note'}
    return {'year': None, 'date_precision': 'unspecified'}


def parse_catalog(path: Path, domain: str) -> list[dict]:
    cases = []
    for line_no, line in enumerate(path.read_text(encoding='utf-8-sig').splitlines(), 1):
        if not line.lstrip().startswith('- CASE_'):
            continue
        match = CATALOG_RE.fullmatch(line)
        if not match:
            raise ValueError(f'{path}:{line_no}: entry does not follow catalog syntax: {line}')
        case_id, actual_domain, reference, date_text, suffix = match.groups()
        if actual_domain != domain:
            raise ValueError(f'{path}:{line_no}: expected {domain}, found {actual_domain}')
        correct = suffix.endswith(' *')
        if correct:
            suffix = suffix[:-2].rstrip()
        severe = suffix.endswith(' (error grave)')
        if severe:
            suffix = suffix[:-len(' (error grave)')].rstrip()
        if not suffix:
            raise ValueError(f'{path}:{line_no}: missing attribution/context')
        case_num = int(case_id[-3:])
        temporal = temporal_info(date_text)
        cases.append({
            'case_id': case_id,
            'domain': domain,
            'case_number': case_num,
            'reference': reference,
            'date_label': date_text,
            **temporal,
            'attribution_or_context': suffix,
            'annotations': {
                'initial_recognition_marked_correct': correct,
                'provisional_serious_error': severe,
            },
            'transcript': {
                'path': f'data/raw/caldo_{domain}_raw.txt',
                'start_marker': f'===CASE_{domain}_{case_num:03d}_START===',
                'end_marker': f'===CASE_{domain}_{case_num:03d}_END===',
            },
            'provenance': {
                'metadata_path': f'metadata/caldo_{domain}_metadata.txt',
                'metadata_line': line_no,
            },
            'historical_verification': 'not_independently_verified',
        })
    expected = [f'CASE_{domain}_{i:03d}' for i in range(1, 51)]
    actual = [c['case_id'] for c in cases]
    if actual != expected:
        missing = sorted(set(expected)-set(actual))
        extra = sorted(set(actual)-set(expected))
        raise ValueError(f'{path}: wrong order/missing IDs, missing={missing}, extra={extra}')
    return cases


def validate_raw(path: Path, domain: str) -> dict:
    content = path.read_text(encoding='utf-8-sig')
    raw_markers = [(m.group(1), int(m.group(2)), m.group(3), m.start()) for m in MARKER_RE.finditer(content)]
    expected = [(domain, i, edge) for i in range(1, 51) for edge in ('START', 'END')]
    observed = [(d, n, e) for d, n, e, _ in raw_markers]
    if observed != expected:
        raise ValueError(f'{path}: markers do not match all 50 cases in START/END order')
    # Detect markers that look like case boundaries but do not match the canonical pattern.
    for line_no, line in enumerate(content.splitlines(), 1):
        if line.startswith('===CASE_') and not re.fullmatch(r'===CASE_[A-Z]{3}_\d{3}_(START|END)===\s*', line):
            raise ValueError(f'{path}:{line_no}: malformed boundary marker')
    return {'file': f'data/raw/{path.name}', 'sha256': digest(path), 'case_count': 50}


def json_text(data: object) -> str:
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def run(root: Path, mode: str) -> None:
    all_cases = []
    raw_sources = []
    metadata_sources = []
    output_dir = root / 'data' / 'structured'
    outputs = {}
    for domain in DOMAINS:
        metadata_path = root / 'metadata' / f'caldo_{domain}_metadata.txt'
        raw_path = root / 'data' / 'raw' / f'caldo_{domain}_raw.txt'
        if not metadata_path.is_file() or not raw_path.is_file():
            raise FileNotFoundError(f'Missing metadata or raw source for {domain}: {metadata_path}, {raw_path}')
        cases = parse_catalog(metadata_path, domain)
        raw_sources.append(validate_raw(raw_path, domain))
        metadata_sources.append({'file': f'metadata/{metadata_path.name}', 'sha256': digest(metadata_path), 'case_count': 50})
        all_cases.extend(cases)
        outputs[output_dir / f'caldo_{domain}.json'] = json_text({
            'dataset': 'CALDO', 'domain': domain, 'case_count': 50, 'cases': cases,
        })
    if len(all_cases) != 200 or len(set(c['case_id'] for c in all_cases)) != 200:
        raise ValueError('Missing or duplicate IDs in global set')
    totals = {
        'case_count': len(all_cases),
        'per_domain': {d: 50 for d in DOMAINS},
        'initial_recognition_marked_correct': sum(c['annotations']['initial_recognition_marked_correct'] for c in all_cases),
        'provisional_serious_error': sum(c['annotations']['provisional_serious_error'] for c in all_cases),
    }
    if totals['initial_recognition_marked_correct'] != 48 or totals['provisional_serious_error'] != 4:
        raise ValueError(f'Unexpected marker counts: {totals}')
    outputs[output_dir / 'caldo_all_cases.json'] = json_text({
        'dataset': 'CALDO',
        'scope': 'Spanish-language cultural references in Spain',
        'status': 'exploratory; historical attribution and chronology not fully verified',
        'totals': totals,
        'source_files': {'metadata': metadata_sources, 'raw': raw_sources},
        'cases': all_cases,
    })
    if mode == 'write':
        output_dir.mkdir(parents=True, exist_ok=True)
        for path, content in outputs.items():
            path.write_text(content, encoding='utf-8')
            print('WROTE', path.relative_to(root))
    else:
        for path, content in outputs.items():
            if not path.is_file():
                raise ValueError(f'Missing generated file: {path.relative_to(root)}. Run --write first.')
            if path.read_text(encoding='utf-8') != content:
                raise ValueError(f'Structured JSON differs from sources: {path.relative_to(root)}. Re-run --write.')
            print('OK', path.relative_to(root))
    print('VALIDATED:', json.dumps(totals, ensure_ascii=False))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--write', action='store_true', help='Generate JSON and validate source files')
    modes.add_argument('--check', action='store_true', help='Validate sources and compare with existing generated JSON')
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='Repository root')
    args = parser.parse_args()
    try:
        run(args.root.resolve(), 'write' if args.write else 'check')
    except (OSError, ValueError, UnicodeError) as exc:
        print('ERROR:', exc, file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    main()
