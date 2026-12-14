"""Candidate scan only. Use prior B family construction to isolate documents."""
import csv
import hashlib
import importlib.util
import json
import re
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[3]
PRIOR = ROOT / 'research/B/20261213_quant_study'
OLD = PRIOR / 'reporting/report_structure.py'
WIDE = ROOT / 'data/current/application_analysis_wide.csv'
CORPUS = [ROOT / ('data/sources/' + f + '.jsonl') for f in ['articles', 'comments']]
A = ROOT / 'research/A/20261212_language_study/outputs/m2'
TERMS = ['AI|人工智能|高瓴|LAMDA|智科|智能学院|中关村学院|创智|机器学习|深度学习|知能|智院',
         '计算机|软件|CS|软微|计院|计科|计系|计软|计智|计算学部',
         '预推|夏令营|入营|投递|入面|优营|初筛|初审|推免|海投|参营']


def read(path):
    with path.open(encoding='utf-8-sig') as handle:
        return list(csv.DictReader(handle))


def save(path, data):
    with path.open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(data[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(data)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sources():
    return {r['source_id']: r for f in CORPUS for r in map(json.loads, f.open(encoding="utf-8"))}


def scan():
    mod = importlib.util.spec_from_file_location('families', OLD)
    impl = importlib.util.module_from_spec(mod)
    mod.loader.exec_module(impl)
    family = dict(impl.load_inputs()[1].set_index('doc_id').family)
    groups = defaultdict(lambda: defaultdict(set))
    index = defaultdict(list)
    old = set()
    for r in read(WIDE):
        docs = json.loads(r['source_docs'])
        old.update(family[d] for d in docs if d in family)
        if r['include'] == '1' and r['direction'] in ('AI','CS','人工智能','计算机'):
            for d in docs:
                groups[d][r['phase']].add('AI' if r['direction'] in ('AI','人工智能') else 'CS')
                index[d].append(r['application_id'])
    docs = sources()
    assert len(docs) == 8488 and len(family) == 2234
    rows = []
    for d, r in docs.items():
        fam = family[r['thread_id']]
        both = [k for k, v in groups[d].items() if len(v) == 2]
        hits = [bool(re.search(q, r['text'], re.I)) for q in TERMS]
        a = A / (d + '.json')
        if d in index or all(hits) or (a.exists() and any(hits[:2])):
            rows.append(dict(sid=d, thread=r['thread_id'], family=fam,
                             panel='development' if fam in old else 'extension',
                             prior_pairs='|'.join(both), wide=len(index[d]), query=int(all(hits)),
                             a_m2=int(a.exists()), chars=len(r['text']), sha=r['sha'], title=r['title']))
    save(BASE/'candidates.csv', rows)
    out = {'documents': len(docs),'terms': TERMS, 'sha256': {str(p.relative_to(ROOT)): sha(p)
           for p in [*CORPUS, WIDE, OLD, impl.OLD, impl.DB, A/'ZH-33446EB3F6.json', BASE/'candidates.csv']}}
    (BASE/'scan.json').write_text(json.dumps(out, ensure_ascii=False, indent=2) + '\n')


if __name__ == '__main__':
    scan()
