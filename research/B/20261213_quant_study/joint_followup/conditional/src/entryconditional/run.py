"""Replay the five development splits and the frozen low-density transfer split."""
import argparse
from itertools import product
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import logit

from .data import STRATUM, load, measure, sha
from .model import LEVELS, Support, fit, keys

MODELS = {'pooled_school': (['school'], False), 'pooled_track': (['school', 'track'], False),
          'conditional_school': (['school'], True), 'conditional_track': (['school', 'track'], True)}
ALL = ['prior_project', *MODELS]
TOL = 1e-4
SEED = 12613


def fit_fold(train, test, name, coefficients, diagnostics):
    assert not set(train.validation_group) & set(test.validation_group)
    a = test.copy()
    a['prior_project'] = logit(a.project.to_numpy())
    for key, (levels, conditional) in MODELS.items():
        a[key], coefs, diag = fit(train, test, levels, conditional)
        diagnostics.append(dict(split=name, model=key, **diag))
        for label, value in coefs:
            coefficients.append(dict(split=name, model=key, label='|'.join(label), beta=value))
    graphs = {}
    for level in LEVELS:
        graph = graphs[level] = Support(train, level)
        key = keys(a, level)
        a[level + '_key'] = key
        for suffix, counts in [('seen', graph.seen), ('informative', graph.informative)]:
            a[level + '_' + suffix] = [counts.get(k, 0) if k is not None else np.nan for k in key]
    pairs = []
    for (person, stage), b in a.groupby(STRATUM):
        for pos, neg in product(b[b.y == 1].itertuples(), b[b.y == 0].itertuples()):
            r = dict(partition=pos.partition, split=name, validation_group=pos.validation_group,
                     person_id=person, stage=stage, positive=pos.application_id, negative=neg.application_id,
                     joint=pos.joint and neg.joint, current=pos.current and neg.current)
            for k, g in graphs.items():
                u, v = getattr(pos, k + '_key'), getattr(neg, k + '_key')
                r[k] = g.relation(u, v)
                if k in ['school', 'track']:
                    r[k + '_for'] = len(g.edges.get((u, v), ()))
                    r[k + '_against'] = len(g.edges.get((v, u), ()))
            for model in ALL:
                delta = getattr(pos, model) - getattr(neg, model)
                r[model] = 0.5 if abs(delta) < TOL else float(delta > 0)
            pairs.append(r)
    cols = ['partition', 'split', 'application_id', 'person_id', 'validation_group', 'source_docs',
            'stage', 'school', 'direction', 'department', 'program', 'degree', 'joint', 'current', 'y']
    return a[cols + [k + suffix for k in LEVELS for suffix in ['_seen', '_informative']] + ALL], pairs


def support_table(scores, pairs):
    result = []
    for part, t in scores.groupby('partition'):
        p = pairs[pairs.partition == part]
        for level in LEVELS:
            seen, info = t[level + '_seen'], t[level + '_informative']
            rel = p[level]
            linked = rel.isin(['strong', 'weak'])
            supported = linked | rel.eq('disconnected')
            # Distinguish both endpoints in the training set from a usable contrast.
            known = rel.ne('missing')
            result.append(dict(partition=part, level=level, rows=len(t), complete=seen.count(),
                               seen=int((seen > 0).sum()), informative=int((info > 0).sum()),
                               pairs=len(p), both_complete=int(known.sum()), same=int(rel.eq('same').sum()),
                               distinct=int((known & rel.ne('same')).sum()), distinct_seen=int(supported.sum()),
                               connected=int(linked.sum()), strong=int(rel.eq('strong').sum()),
                               people_connected=p[linked].person_id.nunique(),
                               people_strong=p[rel.eq('strong')].person_id.nunique()))
    return pd.DataFrame(result)


def masks(p):
    strong = p.track.eq('strong')
    return {
        'all': np.ones(len(p), dtype=bool), 'current': p.current, 'joint': p.joint,
        'joint_current': p.joint & p.current,
        'pre': p.stage.eq('pre'), 'summer': p.stage.eq('summer'),
        'same_school': p.school.eq('same'),
        'school_connected': p.school.isin(['weak', 'strong']),
        'school_strong': p.school.eq('strong'),
        'track_connected': p.track.isin(['weak', 'strong']),
        'track_strong': strong, 'track_not_strong': ~strong,
        'track_direct_both': (p.track_for > 0) & (p.track_against > 0),
        'track_same_school': p.school.eq('same') & p.track.isin(['weak', 'strong']),
        'department_connected': p.department.isin(['weak', 'strong']),
        'detail_connected': p.detail.isin(['weak', 'strong']),
    }


def summary(pairs):
    metrics, effects, people = [], [], []
    comparisons = [('conditional_school', 'pooled_school'), ('conditional_track', 'pooled_track'),
                   ('conditional_track', 'conditional_school'), ('conditional_track', 'prior_project'),
                   ('pooled_track', 'pooled_school')]
    for part, a in pairs.groupby('partition'):
        for scope, mask in masks(a).items():
            p = a[mask]
            if p.empty:
                continue
            k = ['validation_group', 'person_id']
            by_person = p.groupby(k)[ALL].mean()
            by_person['pairs'] = p.groupby(k).size()
            for (group, pid), q in by_person.iterrows():
                people.append(dict(partition=part, scope=scope, validation_group=group,
                                   person_id=pid, **q.to_dict()))
            for m in ALL:
                metrics.append(dict(partition=part, scope=scope, model=m, pairs=len(p),
                                    strata=p.groupby(STRATUM).ngroups, people=len(by_person),
                                    groups=p.validation_group.nunique(), wins=int((p[m] == 1).sum()),
                                    ties=int((p[m] == 0.5).sum()), losses=int((p[m] == 0).sum()),
                                    pair_accuracy=p[m].mean(), person_accuracy=by_person[m].mean()))
            for m, base in comparisons:
                delta = by_person[m] - by_person[base]
                g = delta.groupby(level=0).agg(['size', 'sum'])
                low = high = np.nan
                if len(g) >= 2:
                    rng = np.random.default_rng(SEED)
                    sample = rng.integers(len(g), size=(5000, len(g)))
                    value = g['sum'].to_numpy()[sample].sum(1) / g['size'].to_numpy()[sample].sum(1)
                    low, high = np.quantile(value, [.025, .975])
                effects.append(dict(partition=part, scope=scope, model=m, base=base, people=len(delta),
                                    groups=len(g), gain=delta.mean(), low=low, high=high,
                                    better=int((delta > 1e-12).sum()), worse=int((delta < -1e-12).sum())))
    return [pd.DataFrame(rows) for rows in [metrics, effects, people]]


def run(root, out):
    out.mkdir(exist_ok=True, parents=True)
    x, files = load(root)
    measure(x, files, out)
    dev = x[x.partition == 'development']
    preds, pairs, coefficients, diagnostics = [], [], [], []
    for name, test in x.groupby('split'):
        train = dev[dev.split != name]
        s, p = fit_fold(train, test, name, coefficients, diagnostics)
        preds.append(s)
        pairs.extend(p)
    scores = pd.concat(preds, ignore_index=True)
    assert scores.application_id.is_unique and len(scores) == len(x)
    pairs = pd.DataFrame(pairs)
    assert not pairs.duplicated(['positive', 'negative']).any()
    table = support_table(scores, pairs)
    metrics, effects, people = summary(pairs)
    tables = dict(scores=scores, pairs=pairs, support=table, coefficients=pd.DataFrame(coefficients),
                  fits=pd.DataFrame(diagnostics), metrics=metrics, effects=effects, people=people)
    for name, t in tables.items():
        t.to_csv(out / (name + '.csv'), index=False, float_format='%.10g')
    manifest = dict(inputs={str(f.relative_to(root)): sha(f) for f in files.values()},
                    base='0810558870c01c78ddca99cf5dae9a97fc54f0ab', tolerance=TOL, seed=SEED)
    (out / 'inputs.json').write_text(json.dumps(manifest, indent=2) + '\n')
    print(table.to_string(index=False))
    print(metrics[metrics.scope == 'all'].to_string(index=False))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path, help='co-work-anl checkout')
    parser.add_argument('output', type=Path, help='fresh directory for result files')
    args = parser.parse_args()
    run(args.root.resolve(), args.output)


if __name__ == '__main__':
    main()
