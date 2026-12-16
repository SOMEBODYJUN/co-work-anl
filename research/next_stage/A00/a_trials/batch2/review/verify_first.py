"""Run from checkout with python3 -B research/next_stage/A00/a_trials/batch2/review/verify_first.py."""
from pathlib import Path
import json
from hashlib import sha256

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[5]
SEEDS = json.loads((OUT.parents[2] / 'seed_manifest.json').read_text())
READER = OUT.parent / 'reader'
R_LOCK = {r["file"]: r["sha256"] for r in map(json.loads, (READER/'locks.jsonl').read_text().splitlines()) if r["file"].endswith('.first.json')}
I_LOCK = {n: digest for digest, n in (line.split() for line in (OUT/'FIRST.sha256').read_text().splitlines())}
S = {s['thread_id']:s for s in SEEDS['seeds'] if s['batch']==2}
assert set(R_LOCK) == set(I_LOCK) == {t+'.first.json' for t in S}
docs = {}
for kind, expected in SEEDS['source_files'].items():
    src = ROOT/'data/sources'/(kind+'.jsonl')
    assert sha256(src.read_bytes()).hexdigest()==expected
    with src.open() as rows:
        for raw in rows:
            row = json.loads(raw)
            if row['thread_id'] in S:
                assert row['source_id'] not in docs
                docs[row['source_id']]=row

for sid, info in S.items():
    fname = sid+'.first.json'
    gold = {k:r['sha'] for k, r in docs.items() if r['thread_id']==sid}
    assert gold == info['evidence']
    print(sid, 'unique input chars (title included)',sum(len(docs[k][field] or '') for k in gold for field in ('text','title')))
    for base, locks in [(READER, R_LOCK), (OUT, I_LOCK)]:
        raw = (base/fname).read_bytes()
        assert sha256(raw).hexdigest() == locks[fname]
        d = json.loads(raw)
        assert d['source_id']==sid and d['source_sha']==gold[sid] and d['title']==docs[sid]['title']
        assert d['read_sources']==list(gold) and d.get('read_source_sha',d.get('source_hashes'))==gold
        evs=[e for c in d['claims'] for e in c['evidence']]
        for e in evs:
            source=e['source_id']
            assert source in gold and e.get('source_sha',gold[source]) == gold[source]
            t=docs[source][e['field']]
            i, j=e['start'], e['end']
            assert 0<=i<=j<=len(t) and t[i:j]==e['quote']
            assert i<j or (source=='TI-70DBCC23E5:comment-0008' and not t)
        print(' ',base.name,'chars',len(raw.decode()),'claims',len(d['claims']),'nonempty quotes',sum(bool(e['quote']) for e in evs),'empty markers',sum(not e['quote'] for e in evs))

# Check the anonymous key signal behind the proposed TI interpretation, without exposing the keys.
meta=[]
for i in range(1,13):
    m=docs[f'TI-70DBCC23E5:comment-{i:04d}']['meta']
    meta.append(json.loads(m) if isinstance(m,str) else m)
assert all(m["parent_comment_id"] is None and m['speaker_metadata']['is_author'] is None for m in meta)
assert str(meta[2]['speaker_metadata']['sub_comment_count'])=='1'
groups={}
for i,m in enumerate(meta,1):
    k=m['speaker_metadata']['masked_nickname_hash']
    assert k
    groups.setdefault(k,[]).append(i)
assert list(groups.values())==[[1,2,4,8,9,10,11],[3],[5,6,7],[12]]
print('Verified sources, titles, first-file digests, slices and TI metadata only.')
