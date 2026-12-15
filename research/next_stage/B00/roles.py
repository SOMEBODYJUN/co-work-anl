"""One applicant and application period per row. Reconnect documented responsibility
for a particular manuscript to reported roles, then refit on the same groups.
Usage: python -B research/next_stage/B00/roles.py <new output directory>
"""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import runpy
import sys
from tempfile import TemporaryDirectory
from unittest.mock import patch

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
B01 = HERE.parent / 'B01/behaviour'
B05 = HERE.parent / 'B05'
A = ROOT / 'research/B/20261214_restarted/research_actions'
sys.path.insert(0, str(A))
import model

SID = 'ZH-157494CCB5'
inputs = {}


def pin(path):
    with path.open('rb') as f:
        sha = hashlib.file_digest(f, 'sha256').hexdigest()
    inputs[str(path.relative_to(ROOT))] = sha
    return path


def read(path):
    return pd.read_csv(pin(path), keep_default_na=False)


def save(df, path):
    df.to_csv(path, index=False, float_format='%.12g', lineterminator='\n')


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, pin(path))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def responsibility(out, data):
    # Search in the full P/self_report task population, then require the direct
    # action and submission to refer to the same work in a single passage.
    tasks = [dict(x) for x in model.db.execute("""
        SELECT person_id, fact_id, feature, phase, mode, value FROM facts
        WHERE actor_kind='P' AND mode='self_report' AND feature='task'
          AND source_quality='reported_source_not_independently_verified'
        ORDER BY fact_id""")]
    for t in tasks:
        t['role'] = json.loads(t['value']).get('personal_role')
    save(pd.DataFrame(tasks).groupby('role', dropna=False).agg(
        facts=('fact_id','size'), people=('person_id','nunique')).reset_index(), out/'task_roles.csv')
    lead, = [t for t in tasks if t['role'] == 'self_reported_lead']
    assert lead['fact_id'] == SID+':R0024' and lead['phase'] == 'year2_sem2'
    rows = [dict(x) for x in model.db.execute("""
        SELECT f.fact_id,f.person_id,f.feature,f.phase,f.mode,f.value,e.evidence_id,e.source_id,
               e.start,e.end,e.quote,e.span_valid FROM facts f JOIN evidence e
               ON f.fact_id=e.owner_id AND e.owner_type='fact'
        WHERE f.fact_id IN (?,?) ORDER BY f.fact_id""", (lead['fact_id'], SID+':R0025'))]
    action, status = rows
    for r in rows:
        doc = model.docs[r['source_id']]
        assert r['source_id'] == SID and r['span_valid'] and r['person_id'] == lead['person_id']
        assert r['phase'] == lead['phase'] and r['quote'] == doc['text'][r['start']:r['end']]
        r['source_sha'] = doc['sha']
    assert status['value'] == 'submitted' and status['quote'] == '二作投递某A刊'
    assert action['start'] < status['start'] and action['end'] == status['end']
    assert action['quote'] == '主导完成扩刊工作，二作投递某A刊'
    assert doc['text'][action['start']-4:action['start']] == '二下， '
    save(pd.DataFrame(rows),out/'role_evidence.csv')
    before = data[data.person == lead['person_id']]
    assert set(before.phase) == {'summer','pre'} and len(before) == 2
    assert set(before.sid) == {SID} and set(before.profile) == {'P012'}
    assert set(before.actions) == {'replicate+rewrite'} and set(before.role_report) == {0}
    after = data.copy()
    after.loc[before.index, 'actions'] += '+lead'
    after.loc[before.index, 'role_report'] = 1
    # The original report already had an operation, so neither union changes.
    assert ((after.role_report | after.operation_report) == after.work_detail).all()
    assert (after.manuscript * after.work_detail == after.paper_work).all()
    save(after, out/'matrix_vnext.csv')
    return after


def reestimate(temp):
    # Run the original B01 script unchanged. Keep the unrounded design for refits.
    folder = temp/'replica'
    with patch.object(sys, 'argv', [str(B01/'reestimate.py'),str(folder)]):
        result = runpy.run_path(str(pin(B01/'reestimate.py')))
    for f in folder.glob('*.csv'):
        assert f.read_bytes() == pin(B01/'matrices/reestimated'/f.name).read_bytes(), f
    for path,sha in json.loads((folder/'inputs.json').read_text()).items():
        # The imported reestimate.py already hashed each of these paths.
        inputs[path] = sha
    return result


def refit(data, scenario, temp, b01):
    # Reuse the fitted consumer including the paper interaction and the two B01
    # action variants. No writes go to the original research_actions directory.
    forms = {**model.models,
             **{k:(model.signal+model.participation+b01['forms'][k], 'profile') for k in ('specific','split')}}
    with patch.object(model,'prepare',return_value=data), patch.object(model,'models',forms):
        with threadpool_limits(limits=1):
            model.run(temp)
    p = pd.read_csv(temp/'predictions.csv')
    p = p[(p.ctrl=='usual') & (p.C==1)].copy()
    c = pd.read_csv(temp/'parameters.csv')
    c = c[(c.ctrl=='usual') & (c.C==1)].copy()
    with threadpool_limits(limits=1):
        if scenario != 'B00':
            b01['fit_and_score'](data, scenario)
    chk = pd.DataFrame(b01['outputs'])
    chk = chk[chk.scenario==scenario]
    joined = chk.merge(p, on=['sid','phase','fold','name'], validate='1:1')
    assert len(joined) == 142*3
    np.testing.assert_allclose(joined.after,joined.loss,rtol=0,atol=1e-11)
    np.testing.assert_allclose(joined.total,joined.gain,rtol=0,atol=1e-11)
    for label in ['denominator_followup','reporting_sensitivity']:
        consumer = B05/label
        script = consumer/('compare.py' if label=='denominator_followup' else 'replay.py')
        m = load_module('rescore',script)
        folder = temp/label
        folder.mkdir()
        m.PRED = temp/'predictions.csv'
        if label=='denominator_followup':
            m.run(folder)
            for file in ['scope_eligibility.csv','additional_evidence.csv']:
                assert (folder/file).read_bytes() == pin(consumer/'results'/file).read_bytes()
        else:
            m.replay(folder)
        for rel in ('IN_SCOPE','FROZEN_SCOPE','NAMING','SCOPES','NAMES'):
            if hasattr(m,rel):
                pin(getattr(m,rel))
    return p, c, pd.read_csv(temp/'scores.csv')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('out',type=Path)
    out = parser.parse_args().out
    out.mkdir()
    for f in [Path(__file__), A/'model.py', A/'discover.py', A/'v2/family_holdout.csv',
              ROOT/'data/current/current_fusion.sqlite', model.U]:
        pin(f)
    with TemporaryDirectory(dir=HERE) as td:
        temp = Path(td)
        b01 = reestimate(temp)
        x = b01['x']
        assert len(x) == 142 and x.n.sum() == 895
        after = responsibility(out,x)
        cols = [[],[],[]]
        for scenario,data in [('B00',x), ('work_lead',after)]:
            for target,df in zip(cols,refit(data,scenario,temp/scenario,b01),strict=True):
                target.append(df.assign(version=scenario))
        p,c,s = [pd.concat(pair,ignore_index=True) for pair in cols]
        # Isolate this correction from the already corrected denominators.
        for file in ['denominator_followup/scores.csv','reporting_sensitivity/fixed_scores.csv',
                     'reporting_sensitivity/thresholds.csv']:
            sub, name = file.split('/')
            snapshots = [read(B05/sub/'results'/name).assign(version='historical_frozen')]
            for scenario in ['B00','work_lead']:
                snapshots.append(pd.read_csv(temp/scenario/file).assign(version=scenario))
            save(pd.concat(snapshots,ignore_index=True),out/('B05_'+name))
    save(c,out/'coefficients.csv')
    save(s[(s.C==1)&(s.ctrl=='usual')&(s['sample']=='all')],out/'scores.csv')
    keys = ['sid','phase','person','group','fold','panel','name','k','n']
    fit = p[p.version=='B00'].merge(p[p.version=='work_lead'], on=keys, suffixes=('_old','_new'),validate='1:1')
    assert len(fit)==142*9
    fit['delta_gain'] = fit.gain_new-fit.gain_old
    assert (fit.loc[~fit.name.isin(['actions','specific','split','paper_action'])].delta_gain == 0).all()
    save(fit[keys+['p_old','p_new','gain_old','gain_new','delta_gain']],out/'per_phase.csv')
    outputs = pd.DataFrame(b01['outputs'])
    s = outputs[outputs.scenario!='frozen']
    rows=[]
    for (version,panel,name),z in s.groupby(['scenario','panel','name']):
        for weight in ['person','event']:
            cols = ['before','mid','after','refit','terms','total']
            values = (z.groupby('person')[cols].mean().mean() if weight=='person'
                      else z[cols].multiply(z.n,axis=0).sum()/z.n.sum())
            rows.append(dict(version=version,panel=panel,model=name,weight=weight,
                             people=z.person.nunique(),groups=z.group.nunique(),
                             events=z.n.sum(),**values.to_dict()))
    save(pd.DataFrame(rows),out/'attribution.csv')
    (out/'inputs.json').write_text(json.dumps(inputs,indent=2,sort_keys=True)+'\n')


if __name__ == '__main__':
    main()
