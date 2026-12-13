"""Select families for an out-of-source assessment format challenge, no label fitting."""
import csv, sys, re
from pathlib import Path
HERE = Path(__file__).resolve().parent
B = HERE.parents[1]
ROOT = B.parents[2]
sys.path.insert(0, str(B / 'portfolios/v3'))
from compare import read_inputs, write, checksum
OLD = HERE.parent / 'gate_requirements' / 'results'
PAT = r'人大(?:高瓴|信息|信院)|高瓴|人信|北航(?:大学)?(?:计算机|网安|软件| ?CS|计院)|BUAA ?CS'


def get_rows(path, separator=','):
    with path.open(encoding='utf8') as f:
        return list(csv.DictReader(f, delimiter=separator))


def select():
    docs, ids, fp, other = read_inputs(ROOT)
    csp = {ids[s]['family'] for s,d in docs.items()
           if re.search('csp', d['text']+d['title'], re.I)}
    old = {r['family'] for p in ('machine','transfer','carry') for r in get_rows(OLD / (p+'.csv'))}
    prior = {r['family'] for r in get_rows(OLD / 'candidates.csv')}
    # Initial mechanism search displayed short snippets containing a school near a machine exam.
    # Keep this flag for checking transfer on less exposed text.
    snippets = r'(?:[南天武]大|北航|N[JU]+[CS]*|人[民]?大学?|RUC|BUAA|浙大|北大|上交).{0,45}(?:机试|机考)|(?:机试|机考).{0,50}(?:[南天武]大|北航|N[JU]+[CS]*|人[民]?大学?|RUC|BUAA|浙大|北大|上交)'
    records = []
    for s,d in docs.items():
        t = d['text']+' '+d['title']
        fam = ids[s]['family']
        if d['kind']!='article' or fam in old|csp or str(d['year'])!='2026':
            continue
        n = len(re.findall(PAT,t,re.I))
        if not n or not re.search('保研|推免|夏令营|直博|优营|入营',t):
            continue
        records.append(dict(source=s,family=fam,hits=n,selected=int(n>=2 or '北航网安' in t),
                            short_snippet=int(bool(re.search(snippets,d['text'],re.I))),
                            previous_search=int(fam in prior), other_studies=','.join(sorted(other.get(fam,[]))),
                            comments=sum(doc['kind']=='comment' and doc['thread_id']==s for doc in docs.values()),
                            source_sha=d['sha']))
    return docs,ids,fp,records,csp,old


if __name__ == '__main__':
    docs,ids,fp,records,csp,old=select()
    for r in get_rows(HERE/'anchors.psv','|'):
        assert ids[r['source']]['family'] in csp-old
        for anchor in r['evidence'].split('~'):
            assert docs[r['source']]['text'].count(anchor)==1,(r['id'],anchor)
    write(Path(sys.argv[1]),records)
