"""Resolve source anchors and explicit report versions in accepted study files."""
from pathlib import Path
from datetime import datetime, timezone
import json
import re
import sqlite3

ROOT = Path(__file__).resolve().parents[3]
M = ROOT / 'research/A_rolling'
blocks = set()
reports = set()
for database in (M / 'state/knowledge.sqlite', M / 'validation/knowledge.sqlite'):
    if not database.is_file():
        continue
    con = sqlite3.connect('file:' + str(database) + '?mode=ro', uri=True)
    blocks.update(row[0] for row in con.execute('select id from blocks'))
    reports.update((row[0], row[1]) for row in con.execute('select id, version from reports'))
    con.close()

files = set()
runs = sorted((M / 'pilot/articles').glob('[0-9][0-9]'))
runs += [M / 'pilot/consolidation']
runs += sorted((M / 'validation/rounds').glob('*'))
for run in runs:
    for name in ('research.md', 'review.md', 'decision.json'):
        path = run / name
        if path.is_file():
            files.add(path)
    decision_path = run / 'decision.json'
    if decision_path.is_file():
        decision = json.loads(decision_path.read_text())
        for report in decision.get('reports', []):
            if report.get('file'):
                path = run / report['file']
                if path.is_file():
                    files.add(path)

source_re = re.compile(r'\[src:([^\]\n]+)\]')
report_re = re.compile(r'\[report:([^\]\n]+)\]')
errors = []
source_count = report_count = 0
seen_sources = set()
seen_reports = set()
template_or_alias_refs = []
for path in sorted(files):
    content = path.read_text()
    for ref in source_re.findall(content):
        if '#' not in ref:
            template_or_alias_refs.append({'file': str(path.relative_to(ROOT)), 'reference': 'src:' + ref})
            continue
        source_count += 1
        seen_sources.add(ref)
        if ref not in blocks:
            errors.append({'file': str(path.relative_to(ROOT)), 'kind': 'source', 'reference': ref})
    for ref in report_re.findall(content):
        match = re.fullmatch(r'([^@]+)@(\d+)', ref)
        if not match:
            template_or_alias_refs.append({'file': str(path.relative_to(ROOT)), 'reference': 'report:' + ref})
            continue
        key = (match[1], int(match[2]))
        report_count += 1
        seen_reports.add(key)
        if key not in reports:
            errors.append({'file': str(path.relative_to(ROOT)), 'kind': 'report_version', 'reference': ref})

result = {
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'scope': 'Canonical accepted research, review, decision, and report files referenced by decisions. Archived attempts and helper drafts excluded.',
    'files_checked': len(files), 'source_anchor_occurrences': source_count,
    'distinct_source_anchors': len(seen_sources), 'explicit_report_version_occurrences': report_count,
    'distinct_report_versions': len(seen_reports), 'errors': errors,
    'template_or_local_alias_references': template_or_alias_refs,
    'note': 'A resolved anchor confirms the referenced object exists; source fidelity and interpretation require substantive reading and Review.',
}
print(json.dumps(result, ensure_ascii=False, indent=2))
