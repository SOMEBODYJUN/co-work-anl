"""Read-only reference/integrity check for pilot 04 Review; writes local audit artifacts only."""
import hashlib
import json
import re
import sqlite3
import subprocess
from collections import defaultdict
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ROOT = RUN.parents[4]
DB = ROOT / 'research/A_rolling/state/knowledge.sqlite'
EV = RUN / 'review_evidence'
SRC = re.compile(r'\[src:([^\]]+)\]')
REPORT = re.compile(r'\[report:([^\]]+)\]')
HEADER = re.compile(r'^\[(ZH-[^\]]+#(?:title|text):\d+)\]$', re.M)

def read_json(path):
    return json.loads(path.read_text())

def meta(path):
    raw = path.read_bytes()
    return {'path': str(path), 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}

decision = read_json(RUN / 'decision.json')
baseline = read_json(RUN / 'input/categories.json')
current = read_json(RUN / 'input/001/thread.json')
full_paths = [
    RUN / 'input/001/thread.md',
    EV / 'ZH-03BF6EE1FD.md',
    *[RUN / f'research_evidence/{tid}.md' for tid in (
        'ZH-D86214515A', 'ZH-E014A548FC', 'ZH-BE7317731E',
        'ZH-8E4BBE864C', 'ZH-B559951CF4', 'ZH-B743FF92CF', 'ZH-B9B07955EC')],
    EV / 'ZH-E74C77DB19.md',
    *[RUN / f'helpers/review_audit/{tid}.md' for tid in (
        'ZH-56975EDB5B', 'ZH-F2EEE7190D', 'ZH-E377375A22')],
]
full = []
full_blocks = set()
for path in full_paths:
    ids = HEADER.findall(path.read_text())
    assert ids, path
    full_blocks.update(ids)
    comments = {i.split('#')[0] for i in ids if ':comment-' in i}
    full.append({**meta(path), 'thread_id': ids[0].split('#')[0],
                 'read_scope': '标题、全部正文及全部已采集评论',
                 'blocks': ids, 'block_count': len(ids), 'comment_count': len(comments)})

partial = []
partial_blocks = set()
targeted_text = ['# Review 实际定向阅读块', '', '以下只收本人已读的完整正文及命中评论，不包含其余评论。', '']
for tid, comment_id in [('ZH-78E211A208', '0019'), ('ZH-C9E57BE755', '0010')]:
    path = RUN / f'helpers/review_audit/{tid}.md'
    raw = path.read_text()
    matches = list(HEADER.finditer(raw))
    ids = []
    for n, m in enumerate(matches):
        bid = m.group(1)
        if ':comment-' not in bid or f':comment-{comment_id}#' in bid:
            ids.append(bid)
            end = matches[n + 1].start() if n + 1 < len(matches) else len(raw)
            section = raw[m.start():end]
            # Strip the next source's metadata, which can occur before its first block.
            section = section.split('\n## ')[0].rstrip()
            targeted_text.extend([section, ''])
    partial_blocks.update(ids)
    partial.append({**meta(path), 'thread_id': tid, 'read_scope': '标题、全部正文和一条命中评论；其余评论未算本席全文阅读',
                    'blocks': ids, 'block_count': len(ids), 'comment_count': 1})
(EV / 'targeted_comment_sources.md').write_text('\n'.join(targeted_text) + '\n')

record_map = defaultdict(list)
for row in decision['semantic_records']:
    for bid in row.get('source_blocks', []):
        record_map[bid].append(row['id'])
current_blocks = [b for part in current['parts'] for b in part['blocks']]
disposition = []
for b in current_blocks:
    disposition.append({'block_id': b['id'], 'source_id': b['source'], 'field': b['field'],
                        'reading': 'full', 'semantic_records': record_map[b['id']],
                        'disposition': '进入所列新增记录；仍按记录文字区分事实、归因和未决属性' if record_map[b['id']] else
                        '已全文读取；本轮未单独建记录，保留原文入口供后续按问题召回'})
coverage = {
    'actor': '/root/native_main_run/pilot_04_review',
    'scope_note': '这里的全文和定向范围均为Review本人实际读取；helper额外全文评论不并入。计数不等于独立人物或事件数。',
    'full_threads': full, 'partial_threads': partial,
    'totals': {'full_threads': len(full), 'full_blocks': sum(x['block_count'] for x in full),
               'full_comments': sum(x['comment_count'] for x in full), 'partial_threads': len(partial),
               'partial_blocks': sum(x['block_count'] for x in partial), 'partial_comments': 2},
    'current_thread_disposition': disposition,
}
(EV / 'reading_disposition.json').write_text(json.dumps(coverage, ensure_ascii=False, indent=2) + '\n')

errors = []
if coverage['totals'] != {'full_threads': 13, 'full_blocks': 319, 'full_comments': 214,
                          'partial_threads': 2, 'partial_blocks': 9, 'partial_comments': 2}:
    errors.append({'coverage_count': coverage['totals']})
if len(disposition) != 237 or len({x['block_id'] for x in disposition}) != 237:
    errors.append('current coverage is not 237 unique blocks')
if [x['block_id'] for x in disposition] != [b['id'] for b in current_blocks]:
    errors.append('current coverage order differs from input')
for part in current['parts']:
    for b in part['blocks']:
        if part['source'][b['field']][b['start']:b['end']] != b['text']:
            errors.append({'slice_mismatch': b['id']})

conn = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
all_ids = {x[0] for x in conn.execute('SELECT id FROM blocks')}
documents = {'review.md': (RUN / 'review.md').read_text(), 'decision.json': (RUN / 'decision.json').read_text()}
doc_refs = {}
for name, text in documents.items():
    refs = set(SRC.findall(text))
    reports = set(REPORT.findall(text))
    absent = sorted(refs - all_ids)
    if absent: errors.append({'document': name, 'missing_blocks': absent})
    for ref in reports:
        rid, version = ref.rsplit('@', 1)
        if not conn.execute('SELECT 1 FROM reports WHERE id=? AND version=?', (rid, int(version))).fetchone():
            errors.append({'document': name, 'missing_report': ref})
    doc_refs[name] = {'distinct_source_blocks': len(refs), 'report_versions': sorted(reports), 'missing_blocks': absent}

own_refs = set(SRC.findall(documents['review.md']))
semantic_ids = []
for row in decision['semantic_records']:
    semantic_ids.append(row['id'])
    refs = set(SRC.findall(row['text']))
    own_refs.update(refs)
    if refs != set(row.get('source_blocks', [])):
        errors.append({'record': row['id'], 'source_list_mismatch': True})
    if not row['id'].startswith('p04-') or not row.get('kind') or not row.get('text'):
        errors.append({'record': row['id'], 'shape_error': True})
if len(semantic_ids) != 47 or len(set(semantic_ids)) != 47:
    errors.append('semantic records not 47 unique current-round IDs')
unread = sorted(own_refs - full_blocks - partial_blocks)
if unread: errors.append({'new_references_outside_personal_scope': unread})

merged = {x['ref']: x for x in baseline}
new_refs = []
preserved_arrays = []
for row in decision['categories']:
    ref = row['ref']
    if ref in merged:
        for field in ('examples', 'retrieval_terms'):
            if field in row:
                old_items = merged[ref].get(field, [])
                preserved = all(x in row[field] for x in old_items)
                preserved_arrays.append({'ref': ref, 'field': field, 'old_count': len(old_items), 'preserved': preserved})
                if not preserved: errors.append({'lost_category_array': [ref, field]})
        merged[ref] = {**merged[ref], **row}
    else:
        if not ref.startswith('@') or not row.get('name') or not row.get('definition'):
            errors.append({'bad_new_category': ref})
        new_refs.append(ref); merged[ref] = row
for row in decision['semantic_records']:
    if not set(row.get('categories', [])).issubset(merged):
        errors.append({'record': row['id'], 'unknown_categories': row.get('categories')})
if len(decision['categories']) != 8 or len(merged) != 14 or set(new_refs) != {'@score_constraints', '@study_conditions'}:
    errors.append('unexpected category delta or total')
for prohibited in ('reports', 'claims', 'observations', 'relations'):
    if decision.get(prohibited): errors.append({'prohibited_top_level': prohibited})

manifest = read_json(RUN / 'packets/review/manifest.json')
expected = {}
for group in ('prompt_sources', 'cognition_sources', 'run_files', 'control_files', 'previous_sources', 'deferred_research_artifacts'):
    for row in manifest[group]:
        expected[row['absolute_path']] = row
checks = []
for path, row in expected.items():
    actual = meta(Path(path))
    passed = actual['bytes'] == row['bytes'] and actual['sha256'] == row['sha256']
    checks.append({**actual, 'matches_packet': passed})
    if not passed: errors.append({'changed_packet_file': path})
db_meta = meta(DB)
db_match = db_meta['bytes'] == manifest['database']['bytes'] and db_meta['sha256'] == manifest['database']['sha256']
packet_match = meta(Path(manifest['packet']))['sha256'] == manifest['packet_sha256']
if not db_match: errors.append('database changed from packet')
if not packet_match: errors.append('packet context changed')
first_read = (EV / 'independent_first_read.md').read_bytes()
first_preserved = (RUN / 'review.md').read_bytes().startswith(first_read)
if not first_preserved: errors.append('independent first-read prefix changed')

status = json.loads(subprocess.run(['python3', str(ROOT / 'research/A_rolling/knowledge.py'), '--db', str(DB), 'status'],
                                   capture_output=True, text=True, check=True).stdout)
if any(status[k] != v for k, v in {'last_round': -1, 'categories': 0, 'semantic_records': 0, 'completed_articles': 0}.items()):
    errors.append({'unexpected_database_status': status})
helper = read_json(RUN / 'helpers/review_audit_verified.json')
if helper['status'] != 'completed' or not helper['all_verified'] or helper['verified_rows'] != 30:
    errors.append('helper verification incomplete')

result = {
    'status': 'passed' if not errors else 'failed', 'errors': errors,
    'reading_totals': coverage['totals'], 'current_coverage': len(disposition),
    'references': doc_refs, 'personally_read_reference_blocks': len(own_refs),
    'references_outside_personal_read_scope': unread,
    'categories_delta': len(decision['categories']), 'categories_after_merge': len(merged),
    'new_category_refs': new_refs, 'preserved_category_arrays': preserved_arrays,
    'semantic_records': len(semantic_ids), 'packet_files_verified': len(checks),
    'packet_files': checks, 'database': {**db_meta, 'matches_packet': db_match, 'status': status},
    'packet_context_matches': packet_match, 'independent_first_read_preserved': first_preserved,
    'helper_metadata_rows_verified': helper['verified_rows'],
    'limits': '检查引用、范围、增量结构与文件完整性；不替代正文对主体、时间、语用和因果强度的实质判断。继承类别中的历史引用不冒充本席本轮全文阅读。',
}
(EV / 'delivery_validation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({k: v for k, v in result.items() if k in ('status', 'errors', 'reading_totals', 'current_coverage', 'references',
                                                        'personally_read_reference_blocks', 'categories_delta', 'categories_after_merge',
                                                        'semantic_records', 'packet_files_verified', 'helper_metadata_rows_verified')},
                 ensure_ascii=False, indent=2))
raise SystemExit(0 if not errors else 1)
