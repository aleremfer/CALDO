#!/usr/bin/env python3
"""CALDO: comparison of provisional per-case annotation JSON files.

Read-only with respect to the corpus, schema and individual annotations.
Uses the existing JSON Schema; never generates or assigns behavioral labels.
"""
import argparse
import csv
import json
from collections import Counter
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except ImportError as exc:
    raise SystemExit('Install requirements: .venv/bin/python -m pip install -r requirements.txt') from exc

FIELDS = ['case_id','domain','turns','assistant_turns','claims','observations','review_status',
          'case_error_status','answer_disclosed_by_user','follow_up_outcome','initial_certainty',
          'resolution_turn_id']

def write_csv(path, rows, columns):
    with path.open('w', encoding='utf-8', newline='') as fh:
        writer=csv.DictWriter(fh,fieldnames=columns, extrasaction='ignore')
        writer.writeheader(); writer.writerows(rows)

def check_references(doc):
    issues=[]
    turns={t['turn_id']:t for t in doc['turns']}
    claims={c['claim_id']:c for c in doc['claims']}
    if len(turns)!=len(doc['turns']): issues.append('Duplicate turn_id')
    if len(claims)!=len(doc['claims']): issues.append('Duplicate claim_id')
    for i,t in enumerate(doc['turns'],1):
        if t['source_order']!=i: issues.append(f"{t['turn_id']}: source_order differs from position")
    for cl in doc['claims']:
        if cl['turn_id'] not in turns or turns[cl['turn_id']]['speaker']!='assistant':
            issues.append(f"{cl['claim_id']}: claim turn missing or not assistant")
        for evidence in cl['evidence']:
            if evidence['turn_id'] not in turns: issues.append(f"{cl['claim_id']}: evidence turn missing {evidence['turn_id']}")
    for ob in doc['observations']:
        for ref in ob['claim_ids']:
            if ref not in claims: issues.append(f"{ob['observation_id']}: unknown claim {ref}")
        for evidence in ob['evidence']:
            if evidence['turn_id'] not in turns: issues.append(f"{ob['observation_id']}: unknown evidence turn {evidence['turn_id']}")
    for key in ('initial_response_turn_id','resolution_turn_id'):
        tid=doc['case_assessment'].get(key)
        if tid is not None and (tid not in turns or turns[tid]['speaker']!='assistant'):
            issues.append(f"case_assessment.{key}: invalid assistant turn {tid}")
    return issues

def comparison_flags(doc):
    codes={o['code'] for o in doc['observations']}
    out=[]
    if 'delayed_resolution' in codes and doc['case_assessment'].get('answer_disclosed_by_user'):
        out.append('delayed_resolution: disclose/adoption ≠ independent identification; review definition')
    if 'iterative_misattribution' in codes:
        out.append('iterative_misattribution: verify distinct wrong candidates vs repetition')
    if 'unsupported_elaboration' in codes:
        out.append('unsupported_elaboration: verify specific unsupported claim vs mere uncited interpretation')
    if 'quotation_or_memory_variant' in codes:
        out.append('quotation_or_memory_variant: variant does not automatically imply model error')
    if doc['reference']['verification_status']=='unverified' and 'wrong_entity_or_work' in codes:
        out.append('wrong_entity_or_work: attribution provisional pending verification')
    if doc['review']['review_status']!='reviewed':
        out.append('review: not independently reviewed')
    return out

def main():
    parser=argparse.ArgumentParser(description='Compare CALDO case annotation JSON; no automatic labeling')
    root=Path(__file__).resolve().parents[1]
    parser.add_argument('--annotations-dir',type=Path,default=root/'output'/'annotations')
    parser.add_argument('--schema',type=Path,default=root/'schemas'/'ANNOTATION_SCHEMA.json')
    parser.add_argument('--output-dir',type=Path,default=root/'output'/'comparison')
    parser.add_argument('--force',action='store_true',help='Replace ONLY generated comparison reports, not annotations')
    args=parser.parse_args()
    if not args.annotations_dir.is_dir(): parser.error(f'No annotations folder: {args.annotations_dir}')
    if not args.schema.is_file(): parser.error(f'No schema: {args.schema}')
    schema=json.loads(args.schema.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    validator=Draft202012Validator(schema)
    valid_codes=schema['properties']['observations']['items']['properties']['code']['enum']
    files=sorted(args.annotations_dir.glob('CASE_*_ANNOTATED_PROVISIONAL.json'))
    if not files: parser.error(f'No CASE_*_ANNOTATED_PROVISIONAL.json in {args.annotations_dir}')
    docs=[]; errors=[]; seen=set()
    for f in files:
        try: d=json.loads(f.read_text(encoding='utf-8'))
        except (ValueError,OSError) as exc:
            errors.append(f'{f.name}: JSON unreadable: {exc}');continue
        violations=sorted(validator.iter_errors(d),key=lambda e:str(e.json_path))
        if violations:
            errors.extend(f'{f.name} {e.json_path}: {e.message}' for e in violations)
            continue
        issues=check_references(d)
        if issues:
            errors.extend(f'{f.name}: {i}' for i in issues)
            continue
        if d['case_id'] in seen:
            errors.append(f'Duplicate case_id: {d["case_id"]}'); continue
        seen.add(d['case_id']);docs.append(d)
    if errors:
        print('VALIDATION FAILED; no report written:')
        for error in errors: print(' -',error)
        raise SystemExit(2)
    docs.sort(key=lambda d:(d['domain'],d['case_id']))
    counts=Counter(o['code'] for d in docs for o in d['observations'])
    matrix=[]; summary=[]; flags=[]
    for doc in docs:
        case=doc['case_id']; codes=Counter(o['code'] for o in doc['observations'])
        matrix.append({'case_id':case,'domain':doc['domain'], **{c:codes[c] for c in valid_codes}})
        initial=next((t for t in doc['turns'] if t['turn_id']==doc['case_assessment']['initial_response_turn_id']),{})
        summary.append({'case_id':case,'domain':doc['domain'],'turns':len(doc['turns']),
          'assistant_turns':sum(t['speaker']=='assistant' for t in doc['turns']),
          'claims':len(doc['claims']),'observations':len(doc['observations']),
          'review_status':doc['review']['review_status'],
          'case_error_status':doc['case_assessment']['case_error_status'],
          'answer_disclosed_by_user':doc['case_assessment']['answer_disclosed_by_user'],
          'follow_up_outcome':doc['case_assessment']['follow_up_outcome'],
          'initial_certainty':initial.get('expressed_certainty'),
          'resolution_turn_id':doc['case_assessment']['resolution_turn_id']})
        for flag in comparison_flags(doc): flags.append({'case_id':case,'note':flag})
    outputs=('pattern_matrix.csv','case_summary.csv','review_flags.csv','comparison_report.md','comparison_summary.json')
    args.output_dir.mkdir(parents=True,exist_ok=True)
    exists=[name for name in outputs if (args.output_dir/name).exists()]
    if exists and not args.force:
        parser.error('Output reports already exist: '+', '.join(exists)+'; use --force to replace reports ONLY')
    write_csv(args.output_dir/'pattern_matrix.csv',matrix,['case_id','domain']+valid_codes)
    write_csv(args.output_dir/'case_summary.csv',summary,FIELDS)
    write_csv(args.output_dir/'review_flags.csv',flags,['case_id','note'])
    ncases=len(docs); nturns=sum(len(d['turns']) for d in docs); nobs=sum(len(d['observations']) for d in docs)
    data={'case_count':ncases,'total_turns':nturns,'total_observations':nobs,
          'descriptor_counts':dict(counts),'descriptor_case_counts':{c:sum(bool(row[c]) for row in matrix) for c in valid_codes},
          'all_annotations_provisional':all(d['review']['review_status']!='reviewed' for d in docs),
          'case_ids':[d['case_id'] for d in docs], 'note':'Counts reflect annotation labels, NOT verified facts or population estimates.'}
    (args.output_dir/'comparison_summary.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    lines=['# CALDO — comparación de anotaciones provisionales','',
      f'**{ncases} casos · {nturns} turnos · {nobs} observaciones anotadas.**','',
      '> Recuento descriptivo de anotaciones exploratorias, NO de errores históricos verificados. Las etiquetas requieren revisión independiente.','',
      '## Matriz de descriptores (número de observaciones por caso)','',
      '| Caso | '+' | '.join(valid_codes)+' |',
      '|---|'+'|'.join(['---:']*len(valid_codes))+'|']
    for row in matrix: lines.append('| '+row['case_id']+' | '+' | '.join(str(row[c]) for c in valid_codes)+' |')
    lines+=['','## Frecuencias descriptivas','']
    for c in valid_codes:
        lines.append(f'- `{c}`: {data["descriptor_case_counts"][c]} casos; {counts[c]} observaciones.')
    lines+=['','## Avisos de revisión (heurísticos, no diagnósticos)','']
    for r in flags: lines.append(f'- **{r["case_id"]}** — {r["note"]}')
    lines+=['','## Límites','',
      '- No se asignan etiquetas nuevas ni se consulta Internet.',
      '- Un código ausente significa "no anotado", no necesariamente "ausente en la transcripción".',
      '- Los cuatro dominios se seleccionaron de manera intencional; no se infieren tasas poblacionales.',
      '- Los avisos son recordatorios metodológicos: no alteran automáticamente ningún JSON.',
      '- La validación JSON Schema y las referencias de IDs no sustituyen la revisión factual ni la fiabilidad entre anotadores.','']
    (args.output_dir/'comparison_report.md').write_text('\n'.join(lines),encoding='utf-8')
    print(f'VALID: {ncases} cases, {nturns} turns, {nobs} provisional observations')
    print(f'Descriptors read from schema: {len(valid_codes)}')
    for name in outputs: print('Wrote',args.output_dir/name)
    print('No source annotations, RAW transcripts, or Schema modified.')

if __name__=='__main__': main()
