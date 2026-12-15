"""Partial identification, finite minimax regret and held-source evaluation."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from build import D, materialize, subsets, write, VOCAB

PAIRS=subsets('IGPR',2)
CORE={'experienced','chosen'}
def average(vals):
    return sum(vals,F())/len(vals)

def plans(data,detail=False):
    out={}
    for r in data:
        opts=r['options'].split('/')
        if detail:
            # Split only a posteriori. V=Chinese terminology -> English. L=passage.
            opts=[x.replace('R','V' if r['id'] in VOCAB else 'L') for x in opts]
            if r['tasks']=='U':opts=subsets('IGPLV')
        out[r['id']]=opts
    return out

def weights(data):
    n=Counter(r['family'] for r in data)
    return {r['id']:F(1,len(n)*n[r['family']]) for r in data}

def covers(option,plan):
    return int(set(option)<=set(plan))

def contrast(opts,w,left,right=''):
    # A single task realization per session is shared between plans.
    lo=hi=F()
    witness=[]
    for k,x in opts.items():
        vals=[(covers(s,left)-covers(s,right),s) for s in x]
        lo+=min(vals)[0]*w[k]
        hi+=max(vals)[0]*w[k]
        witness.append(k+'='+max(vals)[1])
    return lo,hi,' '.join(witness)

def audit_milp(opts,w,plan,rivals):
    """Pick one rival and one legal pattern per session. Each rival's advantage
    restricts the objective only if that rival is active. -1 <= gap <= 1."""
    cells=[(k,t) for k in opts for t in opts[k]]
    p=len(cells)
    width=p+len(rivals)+1
    A=[]; low=[]; high=[]
    for k in opts:
        m=np.zeros(width)
        m[:p]=[int(a==k) for a,_ in cells]
        A.append(m);low.append(1);high.append(1)
    m=np.zeros(width);m[p:-1]=1
    A.append(m);low.append(1);high.append(1)
    for j,other in enumerate(rivals):
        m=np.zeros(width)
        m[:p]=[float(w[k])*(covers(t,plan)-covers(t,other)) for k,t in cells]
        m[p+j]=2
        m[-1]=1
        A.append(m);low.append(-np.inf);high.append(2)
    cost=np.zeros(width);cost[-1]=-1
    res=milp(cost,integrality=[1]*(width-1)+[0],
        bounds=Bounds([0]*(width-1)+[-1],np.ones(width)),
        constraints=LinearConstraint(np.array(A),low,high),options={'mip_rel_gap':0.0})
    assert res.success,res.message
    return -res.fun

def minimax(opts,w,rivals):
    loss={}
    for p in rivals:
        gap,other,witness=max((contrast(opts,w,q,p)[1],q,contrast(opts,w,q,p)[2]) for q in rivals)
        loss[p]=(gap,other,witness)
    optimum=min(z[0] for z in loss.values())
    selected=[p for p in rivals if loss[p][0]==optimum]
    return loss,selected

def family_bounds(data,opts,plan):
    # Can the same two modules cover every reported session in this source group?
    grouped=defaultdict(list)
    for r in data:
        grouped[r['family']].append([covers(t,plan) for t in opts[r['id']]])
    return tuple(average([min(op(x) for x in items) for items in grouped.values()]) for op in (min,max))

def focus(name,data,opts,w,left='IG',right='PR'):
    l,h,_=contrast(opts,w,left,right)
    return dict(sample=name,n=len(data),families=len({r['family'] for r in data}),
                left=left,right=right,lo=str(l),hi=str(h),lower=round(float(l),6),upper=round(float(h),6))

def scenario(data,tag):
    if tag=='room_added':return [r for r in data if r['tier'] in CORE|{'room'}]
    if tag=='language_added':return [r for r in data if r['tier'] in CORE|{'inferred_language'}]
    data=[r for r in data if r['tier'] in CORE]
    if tag=='core':return data
    if tag=='specified':return [r for r in data if '/' not in r['options']]
    if tag=='no_chosen':return [r for r in data if r['tier']!='chosen']
    if tag=='without_XMU_math':return [r for r in data if r['id'] not in VOCAB]
    if tag=='outside_prior_wide_b9_v1':return [r for r in data if not int(r['prior_wide_b9_v1'])]
    if tag=='model_branches':
        alt={'X25':'R/IR','X04':'IR/IPR','D24':'P/IP','X29':'IG/IGP','X40':'G/P'}
        return [dict(r,options=alt.get(r['id'],r['options'])) for r in data]
    raise ValueError(tag)

def run(out):
    matrix=materialize(out)
    scores=[];cases=[];delta=[];adversary=[];drops=[];joint=[];conditional=[]
    locked={}
    for split in ['development','XH']:
        allrows=[r for r in matrix if r['frame']==split]
        tags=['core','specified','no_chosen','room_added','language_added','model_branches']
        if split=='XH':tags+=['without_XMU_math','outside_prior_wide_b9_v1']
        core=scenario(allrows,'core')
        for tag in tags:
            rows=scenario(allrows,tag)
            if not rows:continue
            name=split+'_'+tag
            opts=plans(rows);w=weights(rows)
            delta.append(focus(name,rows,opts,w))
            if tag=='core':
                delta.append(focus(name+'_equal_session',rows,opts,{k:F(1,len(rows)) for k in opts}))
            for detailed in ([False,True] if tag=='core' else [False]):
                opts=plans(rows,detailed)
                labels='IGPLV' if detailed else 'IGPR'
                rivals=subsets(labels,2)
                label=name+('_split_R' if detailed else '')
                losses,winners=minimax(opts,w,rivals)
                if split=='development' and tag=='core':locked[detailed]=winners
                if tag=='core':
                    for p,(gap,alt,witness) in losses.items():
                        audit=audit_milp(opts,w,p,rivals)
                        assert abs(audit-float(gap))<1e-8,(label,p,audit,gap)
                        adversary.append(dict(sample=label,plan=p,regret=str(gap),rival=alt,
                                              milp_check=round(audit,8),realization=witness))
                for p in (subsets(labels) if tag=='core' and not detailed else rivals):
                    lo,hi,_=contrast(opts,w,p)
                    flo,fhi=family_bounds(rows,opts,p)
                    gap=str(losses[p][0]) if p in losses else ''
                    scores.append(dict(sample=label,n=len(rows),families=len({r['family'] for r in rows}),
                        plan=p,n_cost=len(p),development_choice=int(p in locked[detailed]),
                        in_sample_minimax=int(p in winners),lo=str(lo),hi=str(hi),lower=round(float(lo),6),
                        upper=round(float(hi),6),all_in_family_lo=str(flo),all_in_family_hi=str(fhi),
                        worst_regret=gap))
                    if p in locked[detailed] and tag=='core':
                        for k,x in opts.items():
                            vals=[covers(t,p) for t in x]
                            cases.append(dict(sample=label,plan=p,id=k,w=str(w[k]),options='/'.join(x),
                                              lower=min(vals),upper=max(vals)))
                if not detailed:
                    for p in locked[False]:
                        if p!='IG':delta.append(focus(name,rows,opts,w,p,'IG'))
        for f in sorted({r['family'] for r in core}):
            z=[r for r in core if r['family']!=f]
            op=plans(z);w=weights(z)
            _,winners=minimax(op,w,PAIRS)
            drops.append(dict(**focus(split,z,op,w),omitted=f,would_choose='/'.join(winners)))
        for zname,z in [('all',core),('direct_project',[r for r in core if r['prior_work']=='en']),
                        ('another_project_question',[r for r in core if r['prior_work']=='co']),
                        ('course',[r for r in core if r['course']=='1'])]:
            if not z: continue
            flags=lambda rule:sum(rule(r) for r in z)
            joint.append(dict(sample=split,subset=zname,n=len(z),families=len({r['family'] for r in z}),
                current_application=flags(lambda r:bool(r['application_id'])),
                anchor=flags(lambda r:r['research_anchor']),
                prior_work_en=flags(lambda r:r['prior_work']=='en'),
                prior_work_co=flags(lambda r:r['prior_work']=='co'),
                course=flags(lambda r:r['course']=='1'),credential=flags(lambda r:r['credential']!='?'),
                prep=flags(lambda r:r['prep']!='?'),response=flags(lambda r:r['response']!='?'),
                triple=flags(lambda r:r['prep']!='?' and r['response']!='?' and r['credential']!='?'),
                exact_form=flags(lambda r:'/' not in r['options'])))
            conditional.append(focus(split+'_'+zname,z,plans(z),weights(z)))
    for key,rows in [('coverage',scores),('contrast',delta),('adversary',adversary),('drop_family',drops),
                     ('transfer',cases),('joint',joint),('conditional',conditional)]:write(out/(key+'.csv'),rows)
    print('Development minimax choices (False=original, True=split R)',locked)
    for x in scores:
        if x['sample'] in ('development_core','XH_core','XH_without_XMU_math','XH_core_split_R') and (
               x['development_choice'] or x['in_sample_minimax'] or x['plan'] in ('IG','PR')):
            print(x['sample'],x['plan'],x['lo'],x['hi'],x['worst_regret'])
    return scores

if __name__=='__main__':run(Path(sys.argv[1]))
