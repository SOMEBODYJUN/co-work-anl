"""Build evidence-linked opportunity paths and descriptive joint measurements.

Counts describe this purposive corpus. They are not admission probabilities.
Substantive coding lives in the reader files and explicit adjudications.
"""
import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path
import sqlite3


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')


def table(path, rows):
    if not rows:
        path.write_text('')
        return
    fields = list(dict.fromkeys(k for r in rows for k in r))
    with path.open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator='\n')
        w.writeheader()
        for r in rows:
            w.writerow({k: json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v
                        for k, v in r.items()})


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--repo', type=Path, required=True)
    ap.add_argument('--out', type=Path, required=True)
    args = ap.parse_args()
    root = Path(__file__).resolve().parent
    out = args.out
    out.mkdir(parents=True, exist_ok=True)
    db = args.repo / 'research/A_rolling/state/knowledge.sqlite'
    con = sqlite3.connect(db.resolve().as_uri() + '?mode=ro', uri=True)
    con.row_factory = sqlite3.Row
    source = {}
    for row in con.execute('SELECT id,thread,raw FROM sources'):
        source[row['id']] = {'thread': row['thread'], **json.loads(row['raw'])}
    scope = json.loads((root / 'scope.json').read_text())
    if hashlib.sha256(db.read_bytes()).hexdigest() != scope['db_sha256']:
        raise ValueError('Use the frozen A snapshot recorded in scope.json')
    episodes = []
    dispositions = []
    fingerprints = {}
    for name in ['reader_a.json', 'reader_b.json']:
        f = root / 'measurements' / name
        data = json.loads(f.read_text())
        episodes.extend(data['episodes'])
        dispositions.extend(data['dispositions'])
        fingerprints[name] = hashlib.sha256(f.read_bytes()).hexdigest()
    changes_path = root / 'adjudications.json'
    changes = json.loads(changes_path.read_text()) if changes_path.exists() else {'patches': []}
    index = {e['id']: e for e in episodes}
    if len(index) != len(episodes):
        raise ValueError('duplicate episode id')
    for change in changes['patches']:
        index[change['id']].update(change['set'])
    evidence = []
    gaps = []
    for e in episodes:
        e.setdefault('domain', 'employment' if e['thread_id'] == 'ZH-C4A39F73DA' else
                     'internship' if e['thread_id'] == 'ZH-7D06E30BB2' else 'admission')
        e.setdefault('include_primary', True)
        gates = e.get('remaining_gate_at_signal', [])
        if isinstance(gates, str):
            gates = [gates]
        unknown = {'unknown', '未知', '不明', '未明', '未报告'}
        e['explicit_remaining_step'] = bool([g for g in gates if g.strip().lower() not in unknown])
        e['remaining_gate_at_signal'] = gates
        refs = list(e.get('evidence', []))
        for field in ['signal_quote', 'capacity_quote', 'later_quote']:
            if e.get(field):
                refs.append({'source_id': e['source_id'], 'quote': e[field], 'role': field})
        seen = set()
        for ref in refs:
            sid, quote = ref['source_id'], ref['quote']
            key = (sid, quote)
            if key in seen:
                continue
            seen.add(key)
            if sid not in source or not isinstance(quote, str):
                gaps.append({'episode': e['id'], **ref, 'reason': 'missing source/quote'})
                continue
            text = source[sid]['text']
            offsets = []
            start = text.find(quote)
            while start >= 0:
                offsets.append(start)
                start = text.find(quote, start + 1)
            if not offsets:
                gaps.append({'episode': e['id'], **ref, 'reason': 'not an exact original substring'})
                continue
            blocks = []
            for start in offsets:
                blocks.extend(r[0] for r in con.execute(
                    "SELECT id FROM blocks WHERE source=? AND field='text' AND start<? AND end>?",
                    (sid, start + len(quote), start)))
            evidence.append({'episode': e['id'], 'source_id': sid, 'role': ref.get('role', ''),
                             'quote': quote, 'offsets': offsets, 'length': len(quote),
                             'blocks': sorted(set(blocks)),
                             'text_sha256': hashlib.sha256(text.encode()).hexdigest()})
    policy_path = root / 'policy_paths.json'
    policies = json.loads(policy_path.read_text())['cases'] if policy_path.exists() else []
    for case in policies:
        for ref in case['evidence']:
            sid, quote = ref['source_id'], ref['quote']
            text = source[sid]['text']
            start = text.find(quote)
            if start < 0:
                gaps.append({'episode': case['id'], **ref, 'reason': 'policy quote not exact'})
                continue
            blocks = [r[0] for r in con.execute(
                "SELECT id FROM blocks WHERE source=? AND field='text' AND start<? AND end>?",
                (sid, start + len(quote), start))]
            evidence.append({'episode': case['id'], 'source_id': sid, 'role': ref['role'],
                             'quote': quote, 'offsets': [start], 'length': len(quote),
                             'blocks': blocks, 'text_sha256': hashlib.sha256(text.encode()).hexdigest()})
    save(out / 'citation_findings.json', gaps)
    if gaps:
        raise ValueError(f'{len(gaps)} quotes need source correction; see citation_findings.json')
    selected = {t['thread'] for t in scope['threads']}
    covered = {d['thread_id'] for d in dispositions}
    primary = [e for e in episodes if e['include_primary']]
    summary = {
        'scope_threads': len(selected), 'disposition_threads': len(covered),
        'missing_disposition_threads': sorted(selected - covered),
        'full_source_records_in_scope': sum(len(t['sources']) for t in scope['threads']),
        'coded_records': len(episodes), 'episodes': len(primary),
        'episode_threads': len({e['thread_id'] for e in primary}),
        'person_keys': len({e['person_key'] for e in primary}),
        'domains': dict(collections.Counter(e['domain'] for e in primary)),
        'signal_types': dict(collections.Counter(e['signal_type'] for e in primary)),
        'later_states': dict(collections.Counter(e['later_state'] for e in primary)),
        'evidence_rows': len(evidence), 'reader_sha256': fingerprints,
        'adjudication_sha256': hashlib.sha256(changes_path.read_bytes()).hexdigest() if changes_path.exists() else None,
        'interpretation': 'Purposive source-linked trajectory counts; neither independent people nor population conversion probabilities.'
    }
    cells = collections.defaultdict(list)
    for e in primary:
        key = (e['domain'], e['signal_type'], e['later_state'])
        cells[key].append(e)
    joint = []
    for (domain, signal, later), rows in sorted(cells.items()):
        joint.append({'domain': domain, 'signal_type': signal, 'later_state': later,
                      'episodes': len(rows), 'threads': len({e['thread_id'] for e in rows}),
                      'ids': [e['id'] for e in rows]})
    save(out / 'summary.json', summary)
    save(out / 'episodes.json', episodes)
    save(out / 'dispositions.json', dispositions)
    table(out / 'matrix.csv', episodes)
    table(out / 'evidence.csv', evidence)
    table(out / 'transitions.csv', joint)
    waitlists = [e for e in primary if e.get('capacity_basis') == 'waitlist']
    forward = [e for e in waitlists if e.get('initial_observation_basis') != 'back_inferred_from_conversion']
    strict = [e for e in forward if e.get('initial_observation_basis') != 'contextual_waitlist_inference']
    without_concentrated = [e for e in forward if e['thread_id'] != 'ZH-1339832528']
    comparisons = []
    for label, rows in [('all_coded_waitlist_starts', waitlists),
                        ('exclude_outcome_inferred_starts', forward),
                        ('also_exclude_context_inferred_start', strict),
                        ('forward_excluding_ZH_1339832528', without_concentrated)]:
        obtained = [e for e in rows if e.get('ever_waitlist_conversion') == 'explicit']
        comparisons.append({'subset': label, 'paths': len(rows),
                            'local_person_keys': len({e['person_key'] for e in rows}),
                            'documented_conversion_paths': len(obtained),
                            'conversion_person_keys': len({e['person_key'] for e in obtained}),
                            'terminal_program_offer_paths': sum(e['later_state'] == 'program_offer' for e in rows),
                            'terminal_offer_or_choice_paths': sum(e['later_state'] in ['program_offer', 'reported_choice'] for e in rows),
                            'converted_then_declined': [e['id'] for e in obtained if e['later_state'] == 'student_decline'],
                            'documented_conversion_ids': [e['id'] for e in obtained],
                            'not_documented_ids': [e['id'] for e in rows if e not in obtained]})
    table(out / 'waitlist_measurement_comparison.csv', comparisons)
    save(out / 'waitlist_measurement_comparison.json', comparisons)
    policy_rows = []
    for case in policies:
        dropped = case['dropped_after_anchor']
        policy_rows.append({'id': case['id'], 'source_id': case['source_id'],
                            'anchor': case['anchor'],
                            'named_dropped_paths': len(dropped) if isinstance(dropped, list) else None,
                            'documented_continued_paths': len(case['continued_after_anchor']),
                            'later_named_dropped_paths': len(case['later_dropped']) if 'later_dropped' in case else None,
                            'serious_final_options': len(case.get('serious_final_comparison', [])) or None,
                            'chosen': case['chosen'], 'anchor_final_state': case['anchor_final_state']})
    table(out / 'policy_comparison.csv', policy_rows)
    save(out / 'policy_paths.json', policies)
    if policies:
        case = next(p for p in policies if p['id'] == 'P4')
        text = source[case['source_id']]['text']
        positions = [text.index(r['quote']) for r in case['evidence'][:3]]
        claim = con.execute("SELECT id,version,report_id,report_version FROM current_claims WHERE id='LEGACY-MC02'").fetchone()
        correction = {'claim': dict(claim), 'source_id': case['source_id'],
                      'observed_order': ['second_confirmation', 'abandon_other_options', 'third_confirmation'],
                      'source_offsets': positions, 'order_matches_source': positions == sorted(positions),
                      'old_embedded_observation': '导师给名额、嗯嗯、会淘汰但你应该不会→放弃其他预推',
                      'correction': '两次回复后已放弃其他预推，第三次询问淘汰风险在后。',
                      'consumption': 'B current knowledge and P4 use corrected order; A production database is not edited by this study.'}
        save(out / 'source_correction.json', correction)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
