"""Source-disjoint paired comparisons, using scikit-learn's L2 logistic fit."""
import json
from pathlib import Path
from collections import Counter, defaultdict
from itertools import product
from math import log
from statistics import mean
import numpy as np
import sklearn
from sklearn.linear_model import LogisticRegression
from threadpoolctl import threadpool_limits
from scan import PRIOR, read, save

OUT = Path(__file__).resolve().parent / 'results'
UPSTREAM = PRIOR/'continuation/interaction_next/upstream.json'
VIEWS = ['units','no_link','plain','clear','explicit_ai','same_host','same_degree','visits','direct']
MODELS = {
    'field':['AI'],
    'major':['AI','math'],
    'experience':['AI','math','AI_work_report','algorithm_report','no_algorithm'],
    'conditions':['AI','pre','doctoral','known_degree','joint','recommend'],
    'joint_major':['AI','pre','doctoral','known_degree','joint','recommend','math'],
    'joint_full':['AI','pre','doctoral','known_degree','joint','recommend','math','AI_work_report','algorithm_report','no_algorithm']
}


def eligible(r, view):
    flags = set(r['flags'])
    if r['phase'] not in ('summer','pre') or not r['entry'] or 'q' in flags:
        return ''
    exclusions = {'no_link':'l', 'plain':'larf', 'clear':'h', 'direct':'i'}
    if (view != 'visits' and 'v' in flags) or set(exclusions.get(view, '')) & flags:
        return ''
    if view == 'explicit_ai':
        if 'T' in flags:
            return 'A'
        return 'G' if r['unit']=='G' else ''
    return r['unit'] if r['unit'] in ('A','G') else ''


def features(a,g):
    # Oriented A minus G; fixed person features only interact with the side.
    def diff(fun):
        return int(fun(a))-int(fun(g))
    return dict(AI=1, math=int(a['major']=='M'), pre=int(a['phase']=='pre'),
                AI_work_report=int(a['ai_work']=='Y'), algorithm_report=int(a['algo']=='Y'),
                no_algorithm=int(a['algo']=='N'),
                doctoral=diff(lambda x:x['degree']=='D'), known_degree=diff(lambda x:x['degree']!='?'),
                joint=diff(lambda x:'l' in x['flags']), recommend=diff(lambda x:'r' in x['flags']))


def expand(data, view):
    stages = defaultdict(lambda: defaultdict(list))
    for r in data:
        k = eligible(r,view)
        if k:
            stages[r['sid'], r['phase']][k].append(r)
    diffs, pairs = [], []
    for (sid,stage), rows in sorted(stages.items()):
        valid = []
        for a,g in product(rows['A'], rows['G']):
            if view == 'same_host' and a['host'] != g['host']:
                continue
            if view == 'same_degree' and (a['degree']=='?' or a['degree']!=g['degree']):
                continue
            valid.append((a,g))
        if not valid:
            continue
        a = valid[0][0]
        head = {x:a[x] for x in ['family','sid','panel','phase','major','ai_work','algo','cohort']}
        dy = [int(a['entry'])-int(g['entry']) for a,g in valid]
        diffs.append(dict(view=view, **head, A=len({a['route'] for a,g in valid}),
                          G=len({g['route'] for a,g in valid}), pairs=len(valid),
                          A_wins=dy.count(1),G_wins=dy.count(-1),tied=dy.count(0),delta=mean(dy)))
        for (a,g), v in zip(valid,dy):
            if v:
                pairs.append(dict(**head, A_id=a['route'],G_id=g['route'],y=int(v>0),**features(a,g)))
    return diffs,pairs


def weigh(items):
    # Source family -> account in that family -> stage -> oriented discordant pairs.
    n = Counter((r['family'],r['sid'],r['phase']) for r in items)
    m = Counter((f,d) for f,d,p in n)
    h = Counter(f for f,d in m)
    return np.array([1/(n[r['family'],r['sid'],r['phase']]*m[r['family'],r['sid']]*h[r['family']])
                     for r in items])


def summary(diffs):
    out = []
    for view, panel, major in product(VIEWS,['development','extension'],['M','C']):
        rs = [x for x in diffs if x['view']==view and x['panel']==panel and x['major']==major]
        if not rs:
            continue
        w = weigh(rs)
        delta = [x['delta'] for x in rs]
        fam = sorted({x['family'] for x in rs})
        jack = [np.average(delta,weights=w*[x['family']!=f for x in rs]) for f in fam] if len(fam)>1 else []
        out.append(dict(view=view,panel=panel, major=major, families=len(fam), stages=len(rs),
                        A=sum(x['A'] for x in rs),G=sum(x['G'] for x in rs), pairs=sum(x['pairs'] for x in rs),
                        discordant=sum(x['A_wins']+x['G_wins'] for x in rs), delta=np.average(delta,weights=w),
                        drop_min=min(jack,default=''),drop_max=max(jack,default='')))
    return out


def fit(train,test,cols,c):
    x = lambda rows: np.array([[r[k] for k in cols] for r in rows],dtype=float)
    # Reverse orientations in training only so even a perfect one-sided pattern is estimable.
    a, w = x(train),weigh(train)
    y = np.array([r['y'] for r in train])
    mdl = LogisticRegression(C=c, fit_intercept=False, solver='lbfgs',tol=1e-10,max_iter=3000)
    mdl.fit(np.vstack((a,-a)),np.r_[y,1-y],sample_weight=np.r_[w,w]/2)
    p = mdl.predict_proba(x(test))[:,1]
    beta = mdl.coef_[0]
    # Validation against analytic score for the original (undoubled) data, including penalty.
    grad = a.T @ (w * (1/(1+np.exp(-a@beta))-y)) + beta/c
    assert abs(grad).max()<1e-5, grad
    return p, beta, abs(grad).max()


def compare(pairs,view,c):
    train = [x for x in pairs if x['panel']=='development']
    ext = [x for x in pairs if x['panel']=='extension']
    folds = sorted(set(x['family'] for x in train))
    preds, coefficients = [], []
    for f in folds+[None]:
        sub = [x for x in train if x['family']!=f]
        test = [x for x in train if x['family']==f] if f else ext
        if not test or not sub:
            continue
        assert not {x['family'] for x in sub} & {x['family'] for x in test}
        for model,cols in MODELS.items():
            p,beta,res = fit(sub,test,cols,c)
            coefficients.append(dict(view=view,C=c,heldout=f or 'extension',model=model,
                                     trained_families=len({r['family'] for r in sub}),gradient_max=res,
                                     coefficients=json.dumps(dict(zip(cols,beta)),sort_keys=True)))
            for r,u in zip(test,p):
                preds.append(dict(view=view,C=c,model=model,**r,p=u,loss=-log(u if r['y'] else 1-u),
                                  concordance=0.5 if abs(u-.5)<1e-10 else float((u>.5)==r['y'])))
    return preds, coefficients


def scores(preds, by_family=False):
    groups = defaultdict(list)
    for r in preds:
        k = (r['view'], r['C'], r['panel'], r['model'], r['family'] if by_family else 'all')
        groups[k].append(r)
    out = []
    for (view,c,panel,model,f),rows in sorted(groups.items()):
        w = weigh(rows)
        out.append(dict(view=view,C=c,panel=panel,model=model,family=f,
                        families=len(set(r['family'] for r in rows)), pairs=len(rows),
                        loss=np.average([r['loss'] for r in rows],weights=w),
                        ordering=np.average([r['concordance'] for r in rows],weights=w)))
    return out


def main():
    data = read(OUT/'matrix.csv')
    assert all(r['major'] in ('M','C') for r in data)
    assert sklearn.__version__ == json.loads(UPSTREAM.read_text())['dependencies']['scikit-learn']
    diffs, preds, coeffs = [],[],[]
    for view in VIEWS:
        ds,ps = expand(data,view)
        diffs.extend(ds)
        if view == 'units':
            save(OUT/'paired_inputs.csv',ps)
        if view in ('units','plain','no_link'):
            for c in ([0.1,1,10] if view=='units' else [1]):
                pred,coef = compare(ps,view,c)
                preds.extend(pred)
                coeffs.extend(coef)
    save(OUT/'contrasts.csv',diffs)
    save(OUT/'sensitivity.csv',summary(diffs))
    save(OUT/'coefficients.csv',coeffs)
    save(OUT/'family_scores.csv',scores(preds,True))
    save(OUT/'scores.csv',scores(preds))
    save(OUT/'predictions.csv',[x for x in preds if x['view']=='units' and x['C']==1])
    for row in summary(diffs):
        print(row['view'],row['panel'],row['major'],row['families'],row['stages'],round(row['delta'],4))
    for row in scores(preds):
        if row['C']==1:
            print(row['view'],row['panel'],row['model'],row['families'],row['pairs'],
                  round(row['loss'],4),round(row['ordering'],4))


if __name__ == '__main__':
    with threadpool_limits(limits=1):
        main()
