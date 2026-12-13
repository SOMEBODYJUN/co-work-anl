"""Join fixed split indices and the older scores, preserving the partitions."""
import hashlib
import json

import numpy as np
import pandas as pd

STRATUM = ['person_id', 'stage']
# The same unresolved-school screen as methods/adapter/src/entryqlib/support.py.
AMBIGUOUS = {"华师（简称未消歧）", "工人所（简称未消歧）", "交大（简称未消歧）",
             "中国科学院（某所）", "某985（匿名）", "本校", "本校（匿名）",
             "未具名夏令营", "中国科学院数学相关机构", "中国石油大学（校区未明）"}
MISSING = {'', '?', 'unknown', 'other_or_unknown'}


def sha(path):
    with path.open('rb') as handle:
        return hashlib.file_digest(handle, 'sha256').hexdigest()


def load(root):
    joint = root / 'research/B/20261213_quant_study/joint_followup'
    transfer = joint / 'structure/transfer/results'
    files = dict(ledger=transfer / 'ledger.csv',
                 dev=joint / 'structure/development/predictions.csv',
                 transfer=transfer / 'predictions.csv',
                 wide=root / 'data/current/application_analysis_wide.csv',
                 credential=joint / 'credentials/results/matrix.csv',
                 thresholds=joint / 'credentials/thresholds.psv',
                 eligibility=joint / 'eligibility/observations.psv')
    x = pd.read_csv(files['ledger'])
    assert x.application_id.is_unique and len(x) == 861
    x = x.loc[x.used].copy()
    keys = ['application_id', 'person_id', 'validation_group', 'stage', 'joint', 'y', 'partition']
    scores = []
    for part, name in [('development', 'dev'), ('transfer', 'transfer')]:
        s = pd.read_csv(files[name]).assign(partition=part)
        scores.append(s[keys + ['fold', 'project']])
    x = x.merge(pd.concat(scores), on=keys, validate='1:1')
    cols = ['application_id', 'include_current_supported_inference', 'include_observed_only',
            'submission_evidence_level', 'activity_entry_value']
    x = x.merge(pd.read_csv(files['wide'], usecols=cols), on='application_id', validate='1:1')
    assert len(x) == 730 and x.y.isin([0, 1]).all() and x.y.eq(x.activity_entry_value).all()
    assert x.groupby(STRATUM)[['top5', 'cet500']].nunique(dropna=False).max().max() == 1
    x['current'] = x.include_current_supported_inference.eq(1)
    x['observed'] = x.include_observed_only.eq(1)
    x['split'] = np.where(x.partition.eq('development'), 'dev-' + x.fold.astype(str), 'transfer')
    for col in ['validation_group', 'person_id']:
        assert x.groupby(col).split.nunique().max() == 1
    for col in ['family_ids', 'source_docs']:
        a = x[[col, 'split']].copy()
        a[col] = a[col].map(json.loads)
        assert a.explode(col).groupby(col).split.nunique().max() == 1
    return x, files


def informative(data):
    return data.groupby(STRATUM).y.transform('nunique').eq(2)


def coverage(t, label):
    g = t.groupby(STRATUM).y.agg(['sum', 'size'])
    d = g['sum'] * (g['size'] - g['sum'])
    z = t[informative(t)]
    return dict(scope=label, rows=len(t), people=t.person_id.nunique(),
                groups=t.validation_group.nunique(), strata=len(g), positives=int(t.y.sum()),
                informative_rows=len(z), informative_people=z.person_id.nunique(),
                informative_groups=z.validation_group.nunique(), informative_strata=int((d > 0).sum()),
                pairs=int(d.sum()))


def measure(x, files, out):
    rows, switches = [], []
    for name, a in x.groupby('partition'):
        for scope, t in [('all', a), ('joint', a[a.joint]), ('current', a[a.current]),
                         ('direct_only', a[a.observed]), ('joint_current', a[a.joint & a.current]),
                         ('joint_stage_anchor', a[a.stage_pair.eq(True)]),
                         ('direction_known', a[a.contrast.notna()]),
                         ('direction_joint', a[a.contrast.notna() & a.joint])]:
            rows.append(coverage(t, name + '/' + scope))
        d = a[a.contrast.notna()]
        s = d[informative(d) & d.groupby(STRATUM).contrast.transform('nunique').eq(2)]
        rows.append(coverage(s, name + '/switch'))
        rows.append(coverage(s[s.joint], name + '/switch_joint'))
        for (person, stage), b in s.groupby(STRATUM):
            left, right = b[b.contrast == -1], b[b.contrast == 1]
            plus = int(right.y.sum() * (1 - left.y).sum())
            minus = int(left.y.sum() * (1 - right.y).sum())
            r = b.iloc[0]
            switches.append(dict(partition=name, person_id=person, stage=stage, group=r.validation_group,
                                 doc=r.doc, top5=r.top5, cet500=r.cet500, joint=r.joint,
                                 math_stats=len(left), math_stats_y=left.y.sum(),
                                 cs_ai=len(right), cs_ai_y=right.y.sum(),
                                 only_cs_ai_entered_pairs=plus, only_math_stats_entered_pairs=minus,
                                 ids='|'.join(b.application_id)))
    pd.DataFrame(switches).to_csv(out / 'direction_switches.csv', index=False)
    # An ID link is not enough. A later gate (C09) does not describe screening.
    cred = pd.read_csv(files['credential']).query('old_include == 1')
    cols = ['id', 'application_id', 'channel', 'display', 'outcome', 'source', 'stage']
    matches = cred[cols].merge(x, on=['application_id', 'stage'], validate='1:1')
    assert len(matches) == len(cred)
    rows.append(coverage(matches, 'credentials/linked_all_gates'))
    matches = matches[matches.channel.eq('外校活动初筛')].copy()
    assert matches.outcome.map({'passed': 1, 'failed': 0}).eq(matches.y).all()
    rows.append(coverage(matches, 'credentials/entry'))
    th = pd.read_csv(files['thresholds'], sep='|')
    matches = matches.merge(th, on='id', how='left', validate='1:1')
    matches[cols + ['person_id', 'y', 'metric', 'state', 'value', 'evidence_scope']].to_csv(
        out / 'credential_links.csv', index=False)
    for metric in ['rank', 'cet']:
        gate = matches[matches.metric.eq(metric) & matches.evidence_scope.eq('explicit_gate')]
        rows.append(coverage(gate, 'credentials/explicit_' + metric))
    # Six purposefully documented paths. Preserve the unassigned phase.
    a = pd.read_csv(files['eligibility'], sep='|')
    a = a[a.stage.isin(['summer', 'pre']) & a.known_by.eq('prior') & a.entry.isin([0, 1])]
    a = a.rename(columns={'source_id': 'person_id', 'entry': 'y'})
    rows.append(coverage(a.assign(validation_group=a.person_id), 'eligibility/prior_assigned_stage'))
    pd.DataFrame(rows).to_csv(out / 'coverage.csv', index=False)
