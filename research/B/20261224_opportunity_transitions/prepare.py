"""Read the A snapshot, link current claims to full source threads, freeze scope."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path
import re
import sqlite3

FOCAL = ['A-ADVISOR', 'A-GROUP-TRIAL', 'A-SUMMER-RIGHTS', 'A-OFFER-CHECK',
         'LEGACY-MC02', 'LEGACY-MC04', 'LEGACY-MC05', 'A-WORK-OFFER']


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', type=Path, required=True)
    p.add_argument('--out', type=Path, required=True)
    p.add_argument('--packets', type=Path, required=True)
    a = p.parse_args()
    db = a.repo / 'research/A_rolling/state/knowledge.sqlite'
    c = sqlite3.connect(db.resolve().as_uri() + '?mode=ro', uri=True)
    c.row_factory = sqlite3.Row
    claims = []
    for row in c.execute('SELECT * FROM current_claims ORDER BY id'):
        d = dict(row)
        body = c.execute('SELECT body FROM reports WHERE id=? AND version=?',
                         (d['report_id'], d['report_version'])).fetchone()[0]
        d['sources'] = sorted(set(re.findall(r'\[src:([^#\]]+)#', body)))
        claims.append(d)
    edges = []
    for x, y in itertools.combinations(claims, 2):
        shared = sorted(set(x['sources']) & set(y['sources']))
        if shared:
            edges.append({'left': x['id'], 'right': y['id'], 'shared_sources': shared,
                          'count': len(shared)})
    edges.sort(key=lambda x: (-x['count'], x['left'], x['right']))
    selected = [d for d in claims if d['id'] in FOCAL]
    cited = sorted(set().union(*(set(d['sources']) for d in selected)))
    threads = sorted({c.execute('SELECT thread FROM sources WHERE id=?', (sid,)).fetchone()[0]
                      for sid in cited})
    a.out.mkdir(parents=True, exist_ok=True)
    a.packets.mkdir(parents=True, exist_ok=True)
    manifest = {'date': '2026-12-24', 'db_sha256': hashlib.sha256(db.read_bytes()).hexdigest(),
                'all_claims': len(claims), 'claims': selected, 'cited_source_ids': cited,
                'threads': [], 'selection': 'Eight A claims about signals, capacity, selection and retained options; purposive exploratory corpus, not a random sample.'}
    for tid in threads:
        sources = [dict(r) for r in c.execute('SELECT * FROM sources WHERE thread=? ORDER BY ordinal', (tid,))]
        text = []
        meta = []
        for s in sources:
            raw = json.loads(s['raw'])
            value = raw['text']
            meta.append({'source_id': s['id'], 'kind': s['kind'], 'chars': len(value),
                         'text_sha256': hashlib.sha256(value.encode()).hexdigest()})
            text.append(f"\nSOURCE {s['id']} KIND {s['kind']}\nTITLE {raw.get('title', '')}\n{value}\nEND SOURCE\n")
        (a.packets / (tid + '.txt')).write_text(''.join(text))
        manifest['threads'].append({'thread': tid, 'sources': meta})
    (a.out / 'scope.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    (a.out / 'claim_source_edges.json').write_text(json.dumps(edges, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'claims': len(claims), 'focal_claims': len(selected), 'cited_sources': len(cited),
                      'threads': len(threads), 'full_sources': sum(len(t['sources']) for t in manifest['threads'])}))


if __name__ == '__main__':
    main()
