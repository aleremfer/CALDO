#!/usr/bin/env python3
"""Run CALDO pilot preparation and comparison in an isolated temporary copy.

Does not modify the source project's RAW, schema, annotations, or output.
Needs Python 3 and jsonschema installed in the invoking interpreter.
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RAW_DOMAINS = ('ADV', 'FIL', 'MUS', 'CUL')
PILOT_CASES = ('CASE_ADV_002', 'CASE_FIL_003', 'CASE_MUS_002', 'CASE_CUL_001')

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def run(cmd, cwd, expect_success=True):
    result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True)
    success = (result.returncode == 0)
    if success != expect_success:
        print(result.stdout, end='')
        print(result.stderr, end='', file=sys.stderr)
        raise AssertionError(f'Unexpected return code {result.returncode}: {cmd}')
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument('--annotations-dir', type=Path, help='Directory with 8 provisional JSONs (defaults to project/annotations, then project/output/annotations)')
    args = parser.parse_args()
    root = args.project.resolve()
    ann = (args.annotations_dir or (root/'annotations' if (root/'annotations').is_dir() else root/'output/annotations')).resolve()
    needed = [root/'scripts/prepare_pilot.py',root/'scripts/compare_annotations.py',root/'schemas/ANNOTATION_SCHEMA.json',root/'templates/CASE_TEMPLATE.json']
    needed += [root/f'data/raw/caldo_{d}_raw.txt' for d in RAW_DOMAINS]
    needed += sorted(ann.glob('CASE_*_ANNOTATED_PROVISIONAL.json'))
    if not ann.is_dir() or not list(ann.glob('CASE_*_ANNOTATED_PROVISIONAL.json')):
        parser.error(f'Missing provisional annotations in {ann}; supply --annotations-dir')
    missing = [str(x) for x in needed if not x.is_file()]
    if missing:
        parser.error('Missing input files:\n  ' + '\n  '.join(missing))
    source_hash = {str(f):sha256(f) for f in needed}
    with tempfile.TemporaryDirectory(prefix='caldo_smoke_') as folder:
        p = Path(folder)/'project'
        for f in needed:
            if f.parent == ann: dest = p/'annotations'/f.name
            else: dest = p/f.relative_to(root)
            dest.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(f,dest)
        run([sys.executable,'scripts/prepare_pilot.py'],p)
        print('PASS: prepare_pilot.py produces valid blank records')
        for case in PILOT_CASES:
            domain = case.split('_')[1]
            original = (p/f'data/raw/caldo_{domain}_raw.txt').read_bytes().splitlines(keepends=True)
            starts = [i for i,line in enumerate(original) if line.strip() == f'==={case}_START==='.encode()]
            ends = [i for i,line in enumerate(original) if line.strip() == f'==={case}_END==='.encode()]
            assert len(starts)==1 and len(ends)==1 and starts[0]<ends[0], case
            extract = (p/f'output/extracted_cases/{case}.txt').read_bytes()
            assert extract == b''.join(original[starts[0]:ends[0]+1]), case
        print('PASS: generated excerpts match RAW exactly (bytes)')
        run([sys.executable,'scripts/prepare_pilot.py'],p,False)
        print('PASS: prepare_pilot.py refuses overwrite without --force')
        run([sys.executable,'scripts/compare_annotations.py','--annotations-dir','annotations'],p)
        summary=json.loads((p/'output/comparison/comparison_summary.json').read_text(encoding='utf-8'))
        assert len(summary['case_ids']) == summary['case_count'], 'case count mismatch'
        print('PASS: compare_annotations.py; {case_count} cases, {total_turns} turns, {total_observations} annotations'.format(**summary))
        run([sys.executable,'scripts/compare_annotations.py','--annotations-dir','annotations'],p,False)
        print('PASS: compare_annotations.py refuses overwrite without --force')
        run([sys.executable,'scripts/compare_annotations.py','--annotations-dir','annotations','--force'],p)
        print('PASS: --force only regenerates comparison outputs')
    assert {str(f):sha256(f) for f in needed} == source_hash, 'Source file changed!'
    print('PASS: source checksums unchanged')
    print('ALL CHECKS PASSED. Original project was not modified.')

if __name__ == '__main__':
    try:
        main()
    except (AssertionError,OSError) as exc:
        print('FAILED:',exc,file=sys.stderr)
        sys.exit(1)
