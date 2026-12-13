"""Retrospective two-cut interaction. Run in a fresh output directory."""
import argparse
import inspect
import json
import warnings
from importlib.metadata import version
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from threadpoolctl import threadpool_limits
from assemble import build, save, measure, J, PHASE, COUNT, CAR, FOUR, ACM, SOFT

# Person-stage means. A missing cell can range from zero to one.
SIGNS = {'11': 1, '10': -1, '01': -1, '00': 1}
MODELS = {'stage': (None, []),
          'report': ('stage', ['log_n']),
          'visibility': ('report', ['has_r', 'has_e']),
          'rank': ('visibility', ['r']),
          'english': ('visibility', ['e']),
          'both': ('visibility', ['r', 'e']),
          'product': ('both', ['r', 'e', 're'])}


def contrast(t):
    rows, lo, hi = {}, 0., 0.
    for cell, sign in SIGNS.items():
        z = t[t.cell == cell]
        share = z.rate.mean()
        rows.update({f'n{cell}': len(z), f'g{cell}': z.group.nunique(), f'm{cell}': share})
        lo += sign * share if len(z) else min(sign, 0)
        hi += sign * share if len(z) else max(sign, 0)
    return dict(**rows, lo=lo, hi=hi)


def exact_cells(data, out):
    dev = data[data.part == 'development']
    a = dev[dev.layer == 'admission'].copy()
    w = dev[dev.layer == 'wide'].copy()
    both = w.merge(a[['person','phase']], on=['person','phase'], validate='1:1')
    car = data[(data.layer == 'vehicle')].copy()
    car0 = car.assign(rate=5/6)
    seen = data[data.layer.isin(['v2', 'v3'])]
    narrow = data[(data.part == 'transfer') & (data.layer == 'admission')]
    mods = {}
    for key, x in [('admission', a), ('same_people_stages_wide', both), ('wide', w)]:
        mods[key] = x
        mods[key + '_approx'] = x.assign(top5=x.top5_approx)
        mods[key + '_without_cet500minus'] = x[~x.cet.eq('<500')]
        mods[key + '_no_comprehensive'] = x[~((x.sid == 'ZH-8BC0C34C1F') & (x.phase == 'summer'))]
    mods['sparse'] = narrow
    mods['external_lists'] = seen
    mods['sparse_full_6B9'] = pd.concat([narrow[narrow.sid != SOFT], data[data.layer == 'reread']])
    # Explicit mixed-source scenarios, never appended to the primary estimate.
    mods['add_vehicle_min'] = pd.concat([a, car0])
    mods['add_vehicle_max'] = pd.concat([a, car])
    summaries, removed, count_grid = [], [], []
    for label, x in mods.items():
        x = x.dropna(subset=['top5', 'cet500']).copy()
        x['cell'] = x.top5.astype(int).astype(str) + x.cet500.astype(int).astype(str)
        for phase in PHASE:
            t = x[x.phase == phase]
            if not len(t) or (label.startswith('add_vehicle') and phase != 'pre'):
                continue
            assert not t.person.duplicated().any()
            result = contrast(t)
            summaries.append(dict(frame=label, phase=phase, people=len(t), groups=t.group.nunique(), **result))
            for g, gg in t.groupby('group'):
                removed.append(dict(frame=label, phase=phase, removed=g, subjects=','.join(sorted(gg.sid)),
                                    **contrast(t[t.group != g])))
            # Substitute one person's self-reported total. N is a scenario, not a newly observed value.
            if (label in ('admission','wide','add_vehicle_min','add_vehicle_max')) and COUNT in set(t.sid):
                for n in ([50, 51, 60, 80, 100, None] if phase == 'pre' else [30, 31, 40, 60, 80, None]):
                    k = 12 if phase == 'pre' else 9
                    u = t.copy()
                    assert (u.loc[u.sid == COUNT, 'cell'] == '10').all()
                    u.loc[u.sid == COUNT, 'rate'] = k/n if n else 0
                    r = contrast(u)
                    count_grid.append(dict(frame=label, phase=phase, sid=COUNT, assumed_k=k, assumed_n=n or 'limit',
                                           before_lo=result['lo'], before_hi=result['hi'], after_lo=r['lo'], after_hi=r['hi']))
    save(pd.DataFrame(summaries), out, 'cells')
    save(pd.DataFrame(removed), out, 'drop_group')
    save(pd.DataFrame(count_grid), out, 'count_sensitivity')


def feature_matrix(z, train):
    # Stage and the log count are retrospective. Fit the scale on train only.
    x = pd.DataFrame(index=z.index)
    x['pre'] = z.phase.eq('pre').astype(float)
    n = np.log1p(z.n)
    x['log_n'] = (n - n[train].mean()) / n[train].std(ddof=0)
    x['has_r'], x['has_e'] = z.top5.notna().astype(float), z.cet500.notna().astype(float)
    x['r'], x['e'] = (2*z.top5 - 1).fillna(0), (2*z.cet500 - 1).fillna(0)
    x['re'] = x.r * x.e
    return x


def scores(z, p, tag, strength):
    rows = []
    for key, (base, _) in MODELS.items():
        pred = p[key]
        # Binary log loss averaged over reports within a person-stage.
        ll = -z.rate*np.log(pred) - (1-z.rate)*np.log1p(-pred)
        rows.append(z[['part','group','person','sid','phase','k','n','joint','top5','cet500']].assign(
            test=tag, C=strength, model=key, p=pred, loss=ll, base=base or '',
            gain=(p['loss_' + base] - ll) if base else 0.))
        p['loss_' + key] = ll
    return pd.concat(rows)


def fit(train, test, fold, strength):
    assert set(train.group).isdisjoint(test.group)
    tr = np.arange(len(train) + len(test)) < len(train)
    z = pd.concat([train, test], ignore_index=True)
    x = feature_matrix(z, tr)
    # Two weighted binary rows per person-stage reproduce the empirical share
    # exactly. Each person has weight 1, divided over reported phases.
    w = 1 / train.groupby('person').person.transform('size').to_numpy()
    rate = train.rate.to_numpy()
    sw = np.r_[w * rate, w * (1 - rate)]
    y = np.r_[np.ones(len(rate)), np.zeros(len(rate))]
    pred, coefs = {}, []
    for name, (_, terms) in MODELS.items():
        columns = ['pre']
        if name != 'stage':
            columns += ['log_n']
        if name not in ['stage','report']:
            columns += ['has_r','has_e']
        if name not in ['stage','report','visibility']:
            columns += terms
        xx = x[columns].to_numpy()
        model = LogisticRegression(C=strength, max_iter=2000, tol=1e-9)
        model.fit(np.tile(xx[tr], (2, 1)), y, sample_weight=sw)
        pred[name] = model.predict_proba(xx[~tr])[:,1].clip(1e-10, 1-1e-10)
        # Check both the score equation and the weighted binary reduction.
        q = model.predict_proba(xx[tr])[:,1]
        residual = w * (q - rate)
        assert abs(residual.sum()) < 1e-4
        assert max(abs(xx[tr].T @ residual + model.coef_[0]/strength)) < 1e-4
        assert np.allclose(np.logaddexp(0, model.decision_function(xx[tr])) - rate * model.decision_function(xx[tr]),
                           -rate*np.log(q) - (1-rate)*np.log1p(-q))
        coefs.append(dict(fold=fold,C=strength, model=name, intercept=model.intercept_[0],
                          **dict(zip(columns, model.coef_[0]))))
    return pred, coefs


def comparison(t):
    rows = []
    for (test, C, model, base), b in t.groupby(['test','C','model','base']):
        for subset, x in [('all', b), ('joint', b[b.joint])]:
            if x.empty: continue
            u = x.groupby(['group','person'])[['loss','gain']].mean()
            leave = [u.loc[u.index.get_level_values(0) != g, 'gain'].mean() for g in u.index.get_level_values(0).unique()]
            rows.append(dict(test=test, C=C, subset=subset, model=model, compared_to=base, n=x.n.sum(),
                             people=len(u), person_stages=len(x), groups=x.group.nunique(),
                             loss=u.loss.mean(), gain=u.gain.mean(), improved=int((u.gain > 0).sum()),
                             min_without_group=min(leave), max_without_group=max(leave)))
    return pd.DataFrame(rows)


def fit_all(data, out):
    ad = data[data.layer == 'admission']
    train, sparse = ad[ad.part == 'development'], ad[ad.part == 'transfer']
    lists = data[data.layer.isin(['v2','v3'])]
    probe = data[data.layer == 'probe']
    assert train.group.nunique() == 58 and len(train) == 93
    assert set(train.group).isdisjoint(sparse.group)
    assert set(ad.group).isdisjoint(lists.group) and set(lists.group).isdisjoint(probe.group)
    assert lists.sections_available.all() and (lists.section_n > 0).all()
    section = lists.assign(k=lists.section_k, n=lists.section_n, rate=lists.section_k/lists.section_n)
    changed = pd.concat([sparse[sparse.sid != SOFT], data[data.layer == 'reread']])
    ac0, ac1 = probe.copy(), probe.copy()
    for q, side in [(ac0, 0), (ac1, 1)]:
        q.loc[q.sid == ACM, 'cet500'] = side
        q.loc[(q.sid == FOUR) & q.phase.eq('pre'), 'top5'] = 0  # term 5 assumed to carry
        q['joint'] = q.top5.notna() & q.cet500.notna()
    scenarios = {'sparse':sparse, 'lists':lists, 'probe':probe, 'sparse_full_6B9':changed,
                 'lists_section':section, 'probe_carry_490low':ac0, 'probe_carry_490high':ac1}
    for v in [2, 3]:
        scenarios[f'v{v}'] = lists[lists.layer == f'v{v}']
    rows, params = [], []
    for strength in [0.1, 1, 10]:
        test = pd.concat(scenarios.values(),ignore_index=True)
        pred, coefs = fit(train, test, 'all_dev', strength)
        params.extend(coefs)
        j = 0
        for label, x in scenarios.items():
            p = {k: v[j:j+len(x)] for k,v in pred.items()}
            rows.append(scores(x, p, label, strength))
            if label == 'lists':
                # Freeze the full-list predictions, change only which outcomes
                # would be observed when taking the sections alone.
                rows.append(scores(section, p.copy(), 'lists_section_fixed_p', strength))
            j += len(x)
    # Genuine leave-one-source-component-out retraining on development reports.
    for group, test in train.groupby('group'):
        pred, coefs = fit(train[train.group != group], test, group, 1.)
        params.extend(coefs)
        rows.append(scores(test, pred, 'development_logo', 1.))
    res = pd.concat(rows, ignore_index=True)
    summary = comparison(res)
    save(pd.DataFrame(params), out, 'parameters')
    save(res, out, 'predictions')
    save(summary, out, 'scores')
    return res


def completions(data, out):
    """Stress a reporting-layer change on the same nine families.

    Three unmarked E3 rows may be outside the risk set, unsuccessful, or
    successful. Two accounting targets can count as failures only under
    the source's exhaustive-success reading and if submitted.
    """
    dev = data[(data.layer == 'admission') & (data.part == 'development')]
    lists = data[data.layer.isin(['v2', 'v3'])].copy().reset_index(drop=True)
    e3 = lists.sid.eq('ZH-E3D4B25BB8') & lists.phase.eq('pre')
    acc = lists.sid.eq('ZH-E07A6DB09A')
    assert list(lists.loc[e3, 'uncertain']) == [3] and list(lists.loc[acc, 'uncertain']) == [2]
    assert lists.uncertain.sum() == 5
    assert lists.groupby('person').group.nunique().max() == 1
    assert lists.groupby('group').person.nunique().max() == 1
    frames, assumptions = [], []
    for n in range(4):
        for k in range(n+1):
            for extra in range(3):
                x = lists.copy()
                x.loc[e3, 'n'] += n
                x.loc[e3, 'k'] += k
                x.loc[acc, 'n'] += extra
                x['rate'] = x.k / x.n
                frames.append(x)
                assumptions.append((n, k, extra))
    # None of the five uncertain rows is in a detailed section.
    detail = lists.assign(n=lists.section_n, k=lists.section_k, rate=lists.section_k/lists.section_n)
    z = pd.concat(frames + [detail], ignore_index=True)
    records = []
    for C in [0.1, 1, 10]:
        ps, _ = fit(dev, z, 'all_dev', C)
        probs = {key: values.reshape(len(frames)+1, len(lists)) for key, values in ps.items()}
        w = 1 / lists.groupby('person').person.transform('size').to_numpy() / lists.person.nunique()
        for i, (n, k, extra) in enumerate(assumptions):
            for model in ['report', 'both', 'product']:
                base = MODELS[model][0]
                def gain(j, table):
                    a, b = probs[model][j], probs[base][j]
                    q = table.rate.to_numpy()
                    return w @ (q*np.log(a/b) + (1-q)*np.log((1-a)/(1-b)))
                full, frozen, section = gain(i, frames[i]), gain(i, detail), gain(-1, detail)
                records.append([C, model, n, k, extra, full, frozen, section, frozen-full, section-frozen])
    ans = pd.DataFrame(records, columns=('C model E3_extra_n E3_extra_k accounting_extra_n '
                        'full fixed_prediction section label_shift count_shift').split())
    save(ans, out, 'completions')


def main(out):
    out.mkdir(parents=True, exist_ok=False)
    upstream = json.loads((J / 'upstream.json').read_text())
    for package, pinned in upstream['dependencies'].items():
        assert pinned == version(package), package
    assert measure.sha(Path(inspect.getsourcefile(LogisticRegression))) == upstream['sha256']['LogisticRegression']
    with threadpool_limits(limits=1), warnings.catch_warnings():
        warnings.simplefilter('error', ConvergenceWarning)
        data = build(out)
        exact_cells(data, out)
        fit_all(data, out)
        completions(data, out)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('output', type=Path)
    main(p.parse_args().output)
