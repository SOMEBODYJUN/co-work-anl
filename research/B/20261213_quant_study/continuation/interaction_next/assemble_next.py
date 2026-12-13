"""Join self-reported source strata and reference-rank alternatives to frozen activity reports."""
from pathlib import Path
import json
import re
import sys
import pandas as pd
import numpy as np

D = Path(__file__).resolve().parent
B = D.parents[1]
ROOT = B.parents[2]
S = B/'continuation/structure_transfer'
J = B/'joint_followup/structure'
V = B/'portfolios/v1/named.csv'
L = J/'transfer/results/ledger.csv'
W = ROOT/'data/current/application_analysis_wide.csv'
sys.path[:0] = [str(J), str(B/'portfolios/v2'), str(S)]
import measure
import readlists
from assemble import save
from replay import contrast

RECAP = 'ZH-252F3559F0'
FUSION = 'ZH-9A2394B182'
LATE = 'ZH-F97C97A3EA'
NINE = 'ZH-1CCE99D8F4'
PHASE = ['summer','pre']
LOCKS = {
    'DESIGN.md':'b7199b1544aad8ca6f9e7fdc873c57d7741e8804180c23e49a275d5aec68dcb2',
    'origins.psv':'6e15b549c951d32699ba19a331955703229e7907ca6b588f1f4cad2bb2b0acad',
    'additions.psv':'fbf23387d1a811b229b64e7d36817c3e5fcd33273d83a24e68afbac0ea219b47',
    'evidence.psv':'686d371cb77aba11c728007e79be7be1cf5b9b56185281dd56aa5750271eeedd',
}

def provenance(out, docs, info, hashes):
    for name, expected in LOCKS.items():
        assert measure.sha(D/name) == expected, name
    for file in [*map(lambda s:D/s, LOCKS), D/'assemble_next.py', D/'compare.py',
                 S/'results/units.csv', S/'results/events.csv', S/'results/predictions.csv',
                 S/'assemble.py', S/'replay.py', J/'measure.py', J/'upstream.py',
                 J/'upstream.json', D/'upstream.json', B/'portfolios/v2/readlists.py', V, L, W]:
        hashes[str(file.relative_to(ROOT))] = measure.sha(file)
    (out/'inputs.json').write_text(json.dumps(hashes,indent=2,sort_keys=True)+'\n')
    tables, anchors = {}, []
    for name in ['origins','additions','evidence']:
        a = pd.read_csv(D/(name+'.psv'),sep='|',keep_default_na=False,dtype=str)
        tables[name] = a
        for k,r in enumerate(a.itertuples(), 2):
            s = 'ZH-E74C77DB19' if getattr(r,'evidence',None)=='linked' else r.sid
            assert info[s]['family']==info[r.sid]['family']
            field = getattr(r,'field','text')
            text = docs[s][field]
            for quote in r.anchor.split('~'):
                if not quote: continue
                start=text.index(quote)
                anchors.append([name,k,r.sid,s,info[s]['family'],docs[s]['sha'],field,start,start+len(quote),text.count(quote),quote])
    save(pd.DataFrame(anchors,columns='table line sid source family db_sha field start end matches quote'.split()),out,'anchors')
    return tables['origins'].set_index('sid').tag, tables['additions'].set_index(['sid','phase'])


def discover(docs,info,prior,out):
    # Two complementary lexical frames. Matches do not mark a report or a gate in the models.
    rows=[]
    for s,a in sorted(docs.items()):
        t=a['text']
        if not t: continue
        peer=re.search(r'(?:专业第一|第一名|前一名|同[专业校学]|我们[院校]|我校|本校).{0,23}(?:入营|进了|没入|没进|也没|过筛|被刷|都被拒|都进|初审|入围|进面)|(?:入营|通过|没入|没进|初审|入围|进面).{0,17}(?:前一名|第一名|我校|我们[院校]|同专业|专业第一)',t)
        peer=bool(peer and ('营' in t or '推免' in t))
        joint=all(re.search(pattern,t,re.I) for pattern in [
            r'(?:六级|cet[-－ ]?6|四六|6级|六[:：]|英语|\W6[:：])[^。？!！]{0,15}[3456][0-9]{2}',
            r'排名|rank|rk|绩点|前.{0,3}%|[1-9]/[1-9]|专排|%|％|第[一二三]',
            '夏令营|[入参优]营|预推|推免|初审'])
        if peer or joint:
            rows.append([s,info[s]['family'],a['sha'],a['kind'],int(peer),int(joint),
                         int(info[s]['family'] in prior),info[s]['family_in_prior']])
    save(pd.DataFrame(rows,columns='sid family sha kind peer joint in_861_or_previous_panel in_wide_b9_or_v1'.split()),out,'search')


def build(out):
    docs,info,hashes=readlists.inputs(ROOT)
    tags,extra=provenance(out,docs,info,hashes)
    full=pd.read_csv(S/'results/units.csv')
    z=full[full.layer.isin(['admission','v2','v3']) & full.phase.isin(PHASE)].copy()
    z['panel']=z.part.replace({'v2':'lists','v3':'lists'})
    assert z.groupby('panel').n.sum().to_dict()=={'development':684,'transfer':46,'lists':131}
    ledger=pd.read_csv(L,low_memory=False)
    all861={f for ids in ledger.family_ids for f in json.loads(ids)}
    prior=all861|{info[s]['family'] for s in full.sid}
    discover(docs,info,prior,out)
    events=[]
    def add(panel,sid,stage,key,name,entry):
        if panel!='rescue': assert info[sid]['family'] not in prior
        assert entry in ['+','1','0','-']
        events.append([panel,sid,info[sid]['family'],stage,key,name,entry,int(entry in ['1','+'])])
    for r in pd.read_csv(V,dtype=str).itertuples():
        if info[r.source_id]['family'] not in prior and r.phase in PHASE and r.entry in ['+','1','0','-']:
            assert docs[r.source_id]['sha']==r.source_sha
            add('v1',r.source_id,r.phase,r.event,r.name,r.entry)
    for idx,name in enumerate(['清华物理系','北大光学所']):
        assert name in docs[RECAP]['text'] and not info[RECAP]['family_in_prior']
        add('new',RECAP,'summer',f'recap{idx+1}',name,'+')
    wide=pd.read_csv(W,low_memory=False).set_index('application_id')
    for i in range(1,9):
        key=f'A3:{FUSION}:AP{i:03}'
        row=wide.loc[key]
        assert row.activity_entry_value==1
        add('rescue',FUSION,'summer' if i<=6 else 'pre',key,json.loads(row.application_names)[0],'+')
    ev=pd.DataFrame(events,columns='panel sid family phase key target entry y'.split())
    assert not ev.key.duplicated().any()
    save(ev,out,'extra_events')
    cols='panel sid group person phase rank cet k n'.split()
    units=[]
    for (panel,sid,family,phase), t in ev.groupby(['panel','sid','family','phase']):
        group=family
        person=sid
        if panel=='rescue':
            l=ledger[ledger.doc==sid]
            assert set(l.stage)=={'other'} and set(l.partition)=={'transfer'}
            group,person=l[['validation_group','person_id']].drop_duplicates().iloc[0]
        profile=extra.loc[(sid,phase)] if (sid,phase) in extra.index else None
        rank,cet=('?','?') if profile is None else (profile['rank'],profile.cet)
        units.append([panel,sid,group,person,phase,rank,cet,t.y.sum(),len(t)])
    x=pd.concat([z[cols],pd.DataFrame(units,columns=cols)],ignore_index=True)
    assert not x.duplicated(['person','phase']).any()
    assert set(tags.index)==set(x.sid)|{LATE} and tags.index.is_unique
    assert x.groupby('group').panel.nunique().max()==1 and x.groupby('person').group.nunique().max()==1
    assert set(x[x.panel=='v1'].group).isdisjoint(set(x[x.panel!='v1'].group))
    for field,expr in [('top5', lambda r:measure.cut(r['rank'],5,True)),('cet500', lambda r:measure.cut(r.cet,500))]:
        assert np.allclose(x[:len(z)].apply(expr,axis=1),z[field],equal_nan=True)
    # Sensitivities are scored separately from the main groups.
    stress=[]
    ref=x[(x.sid==NINE)&(x.phase=='summer')].iloc[0]
    assert (ref.k,ref.n)==(4,4)
    stress.append(['plus_nine',NINE,ref.group,ref.person,'summer',ref['rank'],ref.cet,4,13])
    assert info[LATE]['family'] not in prior
    assert wide.at[f'{LATE}:AP001','activity_entry_value']==1
    assert all(pd.isna(wide.at[f'{LATE}:AP00{i}','activity_entry_value']) for i in [2,3,4])
    a=extra.loc[(LATE,'variable')]
    for p in PHASE:
        for k in [1,2,3,4]:
            stress.append([f'late_{k}_{p}',LATE,info[LATE]['family'],LATE,p,a['rank'],a.cet,k,4])
    return enrich(pd.concat([x,pd.DataFrame(stress,columns=cols)],ignore_index=True),tags)


def enrich(x,tags):
    x=x.copy()
    x['tag']=x.sid.map(tags)
    x['rate']=x.k/x.n
    x['top5']=x['rank'].map(lambda v:measure.cut(v,5,True))
    x['top3']=x['rank'].map(lambda v: float(int(v.split('/')[0])<=3) if '/' in v else np.nan)
    # Three-valued disjunction: one confirmed yes suffices, two no's are required.
    x['either']=np.where((x.top5==1)|(x.top3==1),1,
                          np.where((x.top5==0)&(x.top3==0),0,np.nan))
    for cut in (500,550): x[f'cet{cut}']=x.cet.map(lambda v:measure.cut(v,cut))
    return x


def ruc(out):
    pairs=[
        ('ZH-5326252E3F','V5:A008','V5:A009','professional_master','professional_master','both_denied'),
        ('ZH-FCEC5165F4','V5:A004','V5:A007','unknown','unknown','adjacent_rank_third_party'),
        ('ZH-4807042AA2','V8:E0006','V8:E0007','professional_master','professional_master','later_waitlist'),
        ('ZH-4D2995D772','V5:A058','V5:A057','masters_to_phd','direct_phd','different_tracks')]
    ev=pd.read_csv(S/'results/events.csv').query("layer=='admission'").set_index('key')
    rows=[]
    for s,left,right,d1,d2,note in pairs:
        a,b=ev.loc[left],ev.loc[right]
        assert a.sid==b.sid==s and a.phase==b.phase=='summer'
        assert a.person==b.person and a.group==b.group
        for panel,delta in [('ever',0),('initial_if_waiting_not_in',int(note=='later_waitlist'))]:
            rows.append([panel,s,left,right,d1,d2,note,a.y,b.y-delta,b.y-delta-a.y])
    cols='timing sid statistics data stats_application data_application note stats_y data_y difference'.split()
    save(pd.DataFrame(rows,columns=cols),out,'ruc')
