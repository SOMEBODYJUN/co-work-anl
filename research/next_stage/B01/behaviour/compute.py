"""B01. Re-score frozen predictions; assemble four-cell and session diagnostics."""
import csv
import json
import math
import sys
from collections import defaultdict, Counter
from hashlib import sha256
from itertools import product
from pathlib import Path
from statistics import mean

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
B = ROOT / 'research/B/20261214_restarted'
Q = ROOT / 'research/B/20261213_quant_study/continuation'
A = B / 'research_actions'
J = B / 'joint_structure/results'
RAW = ROOT / 'data/sources'
OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=False)
hashes = {}


def pin(path):
    hashes[str(path.relative_to(ROOT))] = sha256(path.read_bytes()).hexdigest()
    return path


def read(path):
    with pin(path).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def save(name, rows):
    with (OUT / (name+'.csv')).open('w', encoding='utf-8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def groups(data, key):
    d = defaultdict(list)
    for row in data:
        d[row[key]].append(row)
    return d


def count(data, key):
    return len({r[key] for r in data if r[key]})


for path in (HERE/'compute.py', HERE/'research_cards/questions.md', A/'model.py', A/'extend.py',
             B/'joint_structure/build.py', Q/'interaction_next/assemble_next.py'):
    pin(path)
with pin(RAW/'articles.jsonl').open() as f:
    docs = {r['source_id']: r for r in map(json.loads, f)}
profiles = read(A/'v2/profiles.csv')
cases = read(A/'v2/cases.csv')
lang = read(J/'matrix.csv')
evidence = read(A/'v2/evidence.csv')
english = read(J/'evidence.csv')
assert (len(profiles), len(cases), len(lang), len(evidence)) == (142, 55, 65, 445)
for row in evidence + english:
    doc = docs[row.get('sid') or row['source_id']]
    field = doc[row.get('field', 'text')]
    assert doc['sha'] == row['source_sha']
    assert sha256(field.encode()).hexdigest() == (row.get('text_sha256') or row['field_sha256'])
    assert field[int(row['start']):int(row['end'])] == row['quote']

# One tag per self-description and one recorded report per person-phase.
units = {(r['sid'], r['phase']): r for r in read(Q/'interaction_next/results/units.csv')
         if r['panel'] in {p['panel'] for p in profiles}}
assert len(units) == len(profiles) == len({(r['person'], r['phase']) for r in profiles})
for p in profiles:
    u = units[p['sid'],p['phase']]
    assert all(p[k] == u[k] for k in u), (u,p)
    p['cell'] = p['top5'] + p['cet500'] if p['top5'] and p['cet500'] else ''
    missing = [k for k in ['top5','cet500'] if p[k]=='']
    p['status'] = ('missing_' + '_'.join(missing)) if missing else (
        'unknown_stratum' if p['tag']=='unknown' else 'use')
    p['sample'] = 'dev' if p['panel']=='development' else 'other'
    p['n'], p['k'] = int(p['n']), int(p['k'])
    assert 0 <= p['k'] <= p['n']
    p['rate'] = p['k']/p['n']
save('person_phase',profiles)
CODES = {'00':1,'01':-1,'10':-1,'11':1}


def stratum(data, sample, phase, tag, drop='', scenario='named'):
    kept = [p for p in data if p['group'] != drop]
    cells = groups(kept, 'cell')
    rec = dict(sample=sample,phase=phase,tag=tag,scenario=scenario,drop=drop)
    detail = []
    for cell in CODES:
        c = cells[cell]
        k,n = sum(p['k'] for p in c),sum(p['n'] for p in c)
        detail.append(dict(**rec,cell=cell,ids='|'.join(p['sid'] for p in c),
                           people=count(c,'person'),groups=count(c,'group'),k=k,n=n,
                           person=mean(p['rate'] for p in c) if c else '',
                           event=k/n if n else ''))
    rec.update(groups=count(kept,'group'),people=count(kept,'person'),
               empty='|'.join(d['cell'] for d in detail if not d['people']))
    for weight in ['person','event']:
        point = sum(CODES[d['cell']]*d[weight] for d in detail if d['people'])
        for name,fn in (('low',min),('high',max)):
            rec[weight+'_'+name] = point+sum(fn(0,CODES[d['cell']]) for d in detail if not d['people'])
    return rec, detail


layers, cells, drops = [],[],[]
for sample,phase,tag in product(['dev','other'],['summer','pre'],['nine','two','other']):
    sub=[p for p in profiles if p['status']=='use' and
         (p['sample'],p['phase'],p['tag'])==(sample,phase,tag)]
    layer, detail = stratum(sub,sample,phase,tag)
    layers.append(layer)
    cells.extend(detail)
    for g in sorted(groups(sub,'group')):
        drops.append(stratum(sub,sample,phase,tag,drop=g)[0])
save('cells',cells)
save('strata',layers)
save('drop_group',drops)
# Reconstruct both saved logits before attributing any loss change. No retraining here.
matrix = read(A/'fitted/matrix.csv')
terms = ('operation_report','role_report')
params = {(r['fold'],r['name']):r for r in read(A/'fitted/parameters.csv')
          if r['C']=='1' and r['ctrl']=='usual' and r['name'] in ('profile','actions')}
pred = {(r['sid'],r['phase'],r['name']):r for r in read(A/'fitted/predictions.csv')
        if r['C']=='1' and r['ctrl']=='usual' and r['name'] in ('profile','actions')}
assert len(pred)==len(matrix)*2==284
changes = []
for x in matrix:
    key = x['sid'],x['phase']
    u=units[key]
    assert all(x[k]==u[k] for k in u)
    old,new = [pred[(*key,name)] for name in ('profile','actions')]
    assert old['fold']==new['fold'] and old['group']==new['group']==x['group']
    def logit(row, omit=()):
        coef = params[row['fold'],row['name']]
        return float(coef['intercept'])+sum(float(coef[k])*float(x[k]) for k in x
                                           if k not in omit and coef.get(k))
    def loss(eta):
        return math.log1p(math.exp(eta)) - eta*int(x['k'])/int(x['n'])
    for r in (old,new):
        assert abs(1/(1+math.exp(-logit(r)))-float(r['p']))<1e-8
        assert abs(loss(logit(r))-float(r['loss']))<1e-8
    initial, mid, final = map(loss, (logit(old), logit(new, terms), logit(new)))
    changes.append(dict(**{k:x[k] for k in ('panel','sid','phase','person','group','n','k',*terms)},
                        fold=old['fold'],before=initial,omit_terms=mid,after=final,
                        refit=initial-mid,terms=mid-final,total=initial-final))
assert all(count(v,'fold')==1 for v in groups(changes,'group').values())
save('saved_changes',changes)
scores=[]
for sample in ['development','lists','remaining']:
    sub=[x for x in changes if (x['panel'] if x['panel'] in ('lists','development') else 'remaining')==sample]
    for weighting in ['person','event']:
        by_person=groups(sub,'person')
        def combine(field):
            if weighting=='person':
                return mean(mean(y[field] for y in z) for z in by_person.values())
            return sum(y[field]*int(y['n']) for y in sub)/sum(int(y['n']) for y in sub)
        scores.append(dict(sample=sample,weight=weighting,people=len(by_person),groups=count(sub,'group'),
                           units=len(sub),events=sum(int(x['n']) for x in sub),
                           with_term=count([r for r in sub if '1' in (r[t] for t in terms)],'person'),
                           **{k:combine(k) for k in ['before','after','refit','terms','total']}))
save('saved_attribution',scores)

# Hand-reviewed links. D05 is the May MDS early interview described in the summer section.
pairs = dict(zip('I001 I002 I028 I032 I036 I037 I038 I039 I040 I041 I042 I043 I044 I045 I046 I016 I015 I018 I019 I021 I020 I024 I025 I026 I027'.split(),
                 'D01 D02 D05 D06 D07 D08 D09 D10 D11 D12 D13 D14 D15 D16 D17 D18 D19 D20 D21 D22 D23 D33 D34 D35 D36'.split()))
assert {(i['key'],j['id']) for i in cases for j in lang if i['application_id'] and
        i['application_id']==j['application_id']} == set(pairs.items())
E, L=groups(evidence,'key'),groups(english,'id')
by_language={r['id']:r for r in lang}
content={'project','contest','external','mixed','technical','contribution','paper'}
gates=[]
for i in cases:
    link = pairs.get(i['key'],'')
    j=by_language.get(link,{})
    if j:
        assert i['sid']==j['source'] and i['person']==j['person_id']
        assert i['phase']==j['phase'] or link=='D05'
        assert any(int(a['start'])<int(b['end']) and int(a['end'])>int(b['start'])
                   for a in E[i['key']] for b in L[link])
    p=[p for p in profiles if p['sid']==i['sid'] and p['phase']==i['phase']]
    assert len(p)==int(bool(i['phase']))
    if p:
        assert p[0]['profile']==i['profile']
    gates.append(dict(**i,language_id=link,language_program=j.get('program',''),
                      language_phase=j.get('phase',''),tier=j.get('tier',''),tasks=j.get('tasks',''),
                      prior_work=j.get('prior_work',''),response_language=j.get('response',''),
                      paper=p[0]['paper'] if p else '?',
                      coding='yes' if i['work'] in content else 'no' if i['work']=='none' else '?',
                      personal='room' if link=='D33' else 'assigned' if i['route']=='assigned' else 'keep'))
save('gates',gates)
save('language',[dict(**r,paired=next((i for i,j in pairs.items() if j==r['id']),'')) for r in lang])
summary=[]
for sample,pool in [('all',gates),('same_gate',[r for r in gates if r['language_id']]),
                    ('no_paper',[r for r in gates if r['paper']=='none']),
                    ('no_paper_main',[r for r in gates if r['paper']=='none' and r['sid']!='ZH-729109FDD8'])]:
    for definition in ['legacy','personal']:
        sub=[r for r in pool if definition=='legacy' or r['personal']=='keep']
        values=Counter(r['coding'] for r in sub)
        positives=[r for r in sub if r['coding']=='yes']
        for unit in ['event','person','group']:
            bins=[[r] for r in sub] if unit=='event' else list(groups(sub,unit).values())
            low=mean(mean(r['coding']=='yes' for r in z) for z in bins)
            high=mean(mean(r['coding']!='no' for r in z) for z in bins)
            summary.append(dict(sample=sample,definition=definition,weight=unit,events=len(sub),
                                people=count(sub,'person'),groups=count(sub,'group'),
                                yes=values['yes'],no=values['no'],uncertain=values['?'],
                                people_yes=count(positives,'person'),low=low,high=high,
                                explicit_en=sum(r['prior_work']=='en' for r in positives),
                                same_room_or_session=sum(r['prior_work']=='co' for r in positives)))
save('work_support',summary)
summary=[]
for panel, data in [('all',profiles),('use', [p for p in profiles if p['status']=='use']),
                    ('dev_use', [p for p in profiles if p['status']=='use' and p['sample']=='dev']),
                    ('dev_common', [p for p in profiles if p['cell'] and p['sample']=='dev']),
                    ('common', [p for p in profiles if p['cell']])]:
    summary.append(dict(view=panel,rows=len(data),sources=count(data,'sid'),people=count(data,'person'),
                        groups=count(data,'group'),persons_phase=len(data),reported=sum(p['n'] for p in data)))
for panel,data in [('action',gates),('paired',[g for g in gates if g['language_id']])]:
    summary.append(dict(view=panel,rows=len(data),sources=count(data,'sid'),people=count(data,'person'),
                        groups=count(data,'group'),persons_phase=len({(g['person'],g['phase']) for g in data if g['phase']}),
                        reported=''))
summary.append(dict(view='language',rows=len(lang),sources=count(lang,'source'),people=count(lang,'person_id'),
                    groups=count(lang,'family'),persons_phase='',reported=''))
save('units_and_coverage',summary)
(OUT/'inputs.json').write_text(json.dumps(hashes, indent=2,sort_keys=True,ensure_ascii=False)+'\n')
