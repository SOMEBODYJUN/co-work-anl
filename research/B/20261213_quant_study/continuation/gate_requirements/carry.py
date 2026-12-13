"""Exact finite bounds with retest => some later pre-admission step, by source."""
from collections import defaultdict
from fractions import Fraction
from itertools import product


def possible(row, endpoint):
    p = row['procedure']
    r = row[endpoint]
    opts = [(u, v) for u, v in ((0,0),(1,0),(1,1))
            if p in (str(u),'?') and r in (str(v),'?')]
    assert opts, row
    return opts


def project_count(rows, endpoint):
    groups = defaultdict(list)
    for row in rows:
        groups[row['source']].append(row)
    assert len(groups) == len({r['family'] for r in rows})
    states = {(0,0)}
    solo = []
    for source, grp in groups.items():
        local = {(sum(x),sum(y)) for combination in product(*(possible(r,endpoint) for r in grp))
                 for x,y in (zip(*combination),)}
        states = {(a+c,b+d) for a,b in states for c,d in local}
        n = len(grp)
        solo.append(dict(source=source, ids=' '.join(r['id'] for r in grp), n=n,
                         p_lo=min(p for p,r in local), p_hi=max(p for p,r in local),
                         r_lo=min(r for p,r in local), r_hi=max(r for p,r in local),
                         discord_p_lo=min(int(0<p<n) for p,r in local),
                         discord_p_hi=max(int(0<p<n) for p,r in local),
                         discord_r_lo=min(int(0<r<n) for p,r in local),
                         discord_r_hi=max(int(0<r<n) for p,r in local)))
    stats = dict(n=len(rows), families=len(groups), multi=sum(s['n']>1 for s in solo),
                 p_lo=min(p for p,r in states), p_hi=max(p for p,r in states),
                 r_lo=min(r for p,r in states), r_hi=max(r for p,r in states),
                 r_with_p_lo=min(Fraction(r,p) for p,r in states if p),
                 r_with_p_hi=max(Fraction(r,p) for p,r in states if p),
                 feasible_counts=len(states))
    for suffix in ('p_lo','p_hi','r_lo','r_hi'):
        stats['per_source_'+suffix] = sum(Fraction(s[suffix],s['n']) for s in solo)/len(solo)
        stats['discord_'+suffix] = sum(s['discord_'+suffix] for s in solo)
    # Cross-check the source enumeration by row-level marginal limits. The
    # constraint retest => procedure couples these counts even for unknown p.
    p_min = sum(r['procedure']=='1' or r[endpoint]=='1' for r in rows)
    p_max = sum(r['procedure']!='0' for r in rows)
    r_min = sum(r[endpoint]=='1' for r in rows)
    r_max = sum(r[endpoint]!='0' and r['procedure']!='0' for r in rows)
    required_unexamined = sum(r['procedure']=='1' and r[endpoint]=='0' for r in rows)
    assert [stats[k] for k in ('p_lo','p_hi','r_lo','r_hi')] == [p_min,p_max,r_min,r_max]
    if r_max:
        assert stats['r_with_p_lo'] == Fraction(r_min,p_max)
        assert stats['r_with_p_hi'] == Fraction(r_max,r_max+required_unexamined)
    return stats, solo, states


def summarize(rows):
    main = [r for r in rows if r['award']=='1']
    slim = [r for r in main if r['id']!='U1']
    scenarios = [('explicit_award',slim,'retest'),
                 ('plus_context',main,'retest'),
                 ('assume_formalities_skip',main,'soft_retest'),
                 ('before_jlu_notice',[dict(r,retest='?') if r['id']=='G1' else r for r in main],'retest')]
    result = defaultdict(list)
    for label, subset, endpoint in scenarios:
        stats, solo, states = project_count(subset,endpoint)
        result['carry_bounds'].append(dict(scope=label, **stats))
        result['by_author'].extend(dict(scope=label, **r) for r in solo)
        result['feasible'].extend(dict(scope=label,procedure=p,retest=r) for p,r in sorted(states))
    # How much could another verified *retest* answer narrow the strict ratio?
    # Force each answer in turn without specifying any other missing component.
    base = result['carry_bounds'][0]
    baseline = base['r_with_p_hi']-base['r_with_p_lo']
    for case in slim:
        if case['retest'] != '?':
            continue
        widths = []
        for v in ('0','1'):
            subset = [dict(r,retest=v) if r['id']==case['id'] else r for r in slim]
            conditional = project_count(subset,'retest')[0]
            widths.append(conditional['r_with_p_hi'] - conditional['r_with_p_lo'])
        result['retest_value'].append(dict(id=case['id'],source=case['source'],target=case['target'],
                                            width_if_exempt=widths[0], width_if_required=widths[1],
                                            minimum_reduction=baseline-max(widths),
                                            minimum_reduction_pp=round(100*float(baseline-max(widths)),5)))
    return result


if __name__ == '__main__':
    # One exemption with a filing obligation, one explicit second exam, one unknown.
    cases = [dict(source='a',family='a',id=i,procedure=p,retest=r)
             for i,p,r in [('1','1','0'),('2','1','1'),('3','?','?')]]
    stats, _, states = project_count(cases,'retest')
    assert states == {(2,1),(3,1),(3,2)}
    assert stats['r_with_p_lo'] == Fraction(1,3) and stats['r_with_p_hi'] == Fraction(2,3)
    assert stats['discord_r_lo'] == 1
