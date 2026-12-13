"""Condition on each list's total number of expanded rows. Predict which subset received separate discussion."""
import argparse,itertools,math,platform
from collections import Counter,defaultdict
from pathlib import Path
from statistics import mean
import scipy,numpy as np
from scipy.stats import nchypergeom_fisher as fisher
from scipy.stats import _discrete_distns, _biasedurn
from scipy.optimize import minimize
from scipy.special import logsumexp
from readlists import HERE,checksum,inputs,unpack,write,summarize,json

def check_reference():
    # SciPy 1.17.0 documented shape example and its CDF/PPF roundtrip.
    M,n,N,odds=140,80,60,.5
    lb,ub=fisher.support(M,n,N,odds)
    stats=fisher.stats(M,n,N,odds,moments='mvsk')
    x=np.arange(fisher.ppf(.01,M,n,N,odds),fisher.ppf(.99,M,n,N,odds))
    assert np.allclose(x,fisher.ppf(fisher.cdf(x,M,n,N,odds),M,n,N,odds))
    assert np.allclose(fisher(M,n,N,odds).pmf(x),fisher.pmf(x,M,n,N,odds))
    return dict(python=platform.python_version(),scipy=scipy.__version__,numpy=np.__version__,
                source_hash={m.__name__:checksum(Path(m.__file__)) for m in [_discrete_distns,_biasedurn]},
                support=[int(lb),int(ub)],stats=list(map(float,stats)),round_trip=True)

# classes = no entry, invited without assessment, invited + at least one assessment
def classify(r,variant):
    if r['subsection'] is None or r['entry']=='.':return None
    if variant=='restricted' and r['tag'] not in {'standard','alternative','alternative_unclear','conflict','later_round','recalled'}:return None
    if variant=='direct' and (r['entry'] not in '10' or r['first_assessment'] in '+-'):return None
    e=r['entry']; a=r['first_assessment']
    if e=='0':return 0
    if variant=='blank_fail' and e=='?':return 0
    if variant=='blank_pass' and e=='?':return 2
    if e in '1+' and a in '0-1+':
        if variant=='participation' and r['table_participation']=='0':return 1
        return 1+int(a in '1+')
    return None

def features(tuples):
    return np.array([[b+c,c] for a,b,c in tuples],float)

def make_group(g,rows,variant):
    c=Counter()
    h=Counter()
    for r in rows:
        k=classify(r,variant)
        if k is None:continue
        c[k]+=1;h[k]+=r['subsection']
    ns=tuple(c[k] for k in range(3))
    d=sum(h.values())
    if d==0 or d==sum(ns):return
    counts=[(i,j,d-i-j) for i in range(ns[0]+1) for j in range(ns[1]+1) if 0<=d-i-j<=ns[2]]
    multiplicity=[math.prod(math.comb(n,x) for n,x in zip(ns,xs)) for xs in counts]
    assert sum(multiplicity)==math.comb(sum(ns),d)
    return dict(group=g,family=rows[0]['family'],phase=rows[0]['phase'],n=sum(ns),d=d,ns=ns,hs=tuple(h[k] for k in range(3)),
                y=features([tuple(h[k] for k in range(3))])[0],x=features(counts),logw=np.log(multiplicity))

def validate_distribution(groups):
    # Under a single common odds tilt, the marginal distribution of the highlighted
    # class must agree with SciPy's conditional law, not just integrate to one.
    errs=[]
    for g in groups:
        for j in [0,1]:
            n=(sum(g['ns'][1:]),g['ns'][2])[j]
            v=g['x'][:,j]
            for odds in [.5,1.,4.,20.]:
                a=v*math.log(odds)+g['logw']
                probs=np.exp(a-logsumexp(a))
                for k in np.unique(v):
                    p=fisher.pmf(k,g['n'],n,g['d'],odds)
                    errs.append(abs(float(p)-probs[v==k].sum()))
    assert max(errs)<1e-10
    return dict(cells=len(errs),max_error=float(max(errs)))

def loss(g,beta):
    v=g['x']@beta+g['logw']
    lz=logsumexp(v)
    expct=np.exp(v-lz)@g['x']
    return lz-g['y']@beta,expct-g['y']

def fit(train,axes,penalty):
    if not axes:return np.zeros(2)
    k=Counter(g['family'] for g in train)
    def risk(b):
        beta=np.zeros(2)
        beta[axes]=b
        value=.5*penalty*np.dot(b,b)
        grad=penalty*b.copy()
        for g in train:
            nll,delta=loss(g,beta)
            value+=nll/k[g['family']]
            grad+=delta[axes]/k[g['family']]
        return value,grad
    sol=minimize(risk,np.zeros(len(axes)),jac=True,method='BFGS',options={'gtol':1e-8})
    assert max(abs(sol.jac))<2e-6,sol
    beta=np.zeros(2)
    beta[axes]=sol.x
    return beta

def compare(rows,development):
    bybag=defaultdict(list)
    for r in rows:bybag[r['bag']].append(r)
    out=[];denom=[];checks={};summaries=[]
    for variant in ('base','restricted','direct','participation','blank_fail','blank_pass'):
        groups=[g for key,rr in bybag.items() if (g:=make_group(key,rr,variant))]
        checks[variant]=validate_distribution(groups)
        for g in groups:
            m=g['n'];d=g['d'];r,u,a=g['ns'];rq,uq,aq=g['hs']
            denom.append(dict(variant=variant,bag=g['group'],family=g['family'],rows=m,expanded=d,
                             no_entry=r,offered_no_assess=u,assessed=a,no_entry_expanded=rq,offered_no_assess_expanded=uq,
                             assessed_expanded=aq,entry_uplift=(uq+aq)/d-(u+a)/m,
                             assessment_uplift=aq/(uq+aq)-a/(u+a) if uq+aq and u+a else None))
        for split in ('development_to_other','leave_family_out'):
            for penalty in ([.25,1.,4.] if variant=='base' else [1.]):
                for model,axes in [('uniform',[]),('invitation',[0]),('assessment',[1]),('both',[0,1])]:
                    byfamily=defaultdict(list)
                    for f in sorted({g['family'] for g in groups}):
                        if split=='development_to_other' and f in development:continue
                        train=[g for g in groups if g['family']!=f and (split=='leave_family_out' or g['family'] in development)]
                        assert f not in {g['family'] for g in train} and train
                        beta=fit(train,axes,penalty)
                        for g in groups:
                            if g['family']!=f:continue
                            nll,delta=loss(g,beta)
                            byfamily[f].append(float(nll/g['n']))
                            out.append(dict(variant=variant,split=split,penalty=penalty,model=model,
                                train_families=len(set(h['family'] for h in train)),held_family=f,bag=g['group'],
                                n=g['n'],d=g['d'],entry_log_odds=beta[0],exam_log_odds=beta[1],
                                expected_entry=delta[0]+g['y'][0],expected_exam=delta[1]+g['y'][1],
                                subset_log_loss=nll,per_row=nll/g['n']))
                    summaries.append(dict(variant=variant,split=split,penalty=penalty,model=model,
                                          families=len(byfamily),bags=sum(map(len,byfamily.values())),
                                          equal_family_loss=mean(mean(z) for z in byfamily.values())))
    return out,denom,summaries,checks

def main(root,out):
    docs,ids,fp=inputs(root)
    rows=unpack(HERE/'rows.txt',docs,ids)[0]
    supplement,spans,slices=unpack(HERE/'challenge.txt',docs,ids)
    development={x['family'] for x in rows}
    assert development.isdisjoint({x['family'] for x in supplement})
    reference=check_reference()
    pred,strata,summaries,checks=compare(rows+supplement,development)
    out.mkdir(parents=True,exist_ok=True)
    for name,table in [('extra_rows',supplement),('extra_spans',spans),('extra_slices',slices),
                       ('extra_comparisons',summarize(supplement)),('strata',strata),('held_out',pred),('scores',summaries)]:
        write(out/(name+'.csv'),table)
    spec=dict(inputs={**fp,**{x:checksum(HERE/x) for x in ['rows.txt','challenge.txt','selection.py','readlists.py']}},
              reference=reference,verification=checks)
    (out/'validation.json').write_text(json.dumps(spec,indent=2)+'\n')
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('root',type=Path)
    cli.add_argument('out',type=Path)
    args=cli.parse_args()
    main(args.root,args.out)
