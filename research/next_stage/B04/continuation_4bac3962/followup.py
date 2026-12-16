"""Two follow-ups at fixed decision endpoints. All clocks are conditional."""
from itertools import product


def clicks(read, window):
    # Start at the clicked item, then add optional retests and the nested named choices.
    reconstructed = set()
    for chosen in 'DTO':
        for d, t, other in product(range(4), range(4), range(2)):
            if {'D': d == 3, 'T': t == 3, 'O': bool(other)}[chosen]:
                reconstructed.add((d, t, other, chosen))
    saved = read(window / 'results/states.csv')
    assert reconstructed == {(int(r['D']), int(r['T']), int(r['outside_retest']), r['clicked'])
                             for r in saved}
    assert len(reconstructed) == len(saved) == 32
    scenarios = []
    for name, outside in [('unknown', None), ('no_outside_retest', 0), ('outside_retest', 1)]:
        feasible = {w for w in reconstructed if outside is None or w[2] == outside}
        sizes = [int(d == 3)+int(t == 3) for d, t, _, _ in feasible]
        scenarios.append(dict(scenario=name, possible_clicks=''.join(sorted({x[3] for x in feasible})),
                              named_min=min(sizes), named_max=max(sizes),
                              d_min=min(int(x[0] == 3) for x in feasible),
                              t_min=min(int(x[1] == 3) for x in feasible)))
    return scenarios


def lab(read, window):
    # Only B2/B3 remain in the "U25 will not return" stratum. One Lab window for both.
    changes = read(window / 'results/changes.csv')
    for mode in ('direct', 'context'):
        candidates = [r for r in changes if r['mode'] == mode and r['possible_if_no_U25_return'] == '1']
        assert [r['key'] for r in candidates] == ['B2', 'B3']
        assert all(r['family'] == 'ZH-BE1810BBE8' and '111' in r['at_comparison'] for r in candidates)
    # L: a nonempty national acceptance interval for Lab in which the applicant is willing.
    # X: Xi'an waitlist converted. S: Shenzhen refusal preceded every possible joint window.
    # x,s stand for the remaining pair-specific overlap and preference conditions.
    worlds = []
    for L, X, S, x, s in product((0, 1), repeat=5):
        b2 = L * X * x
        b3 = L * (1-S) * s
        worlds.append(dict(L=L, X=X, S=S, b2=b2, b3=b3, both=b2+b3))
    outputs = []
    for facts in ({}, {'L': 0}, {'L': 1}, {'X': 0}, {'S': 1}, {'X': 0, 'S': 1}, {'X': 1, 'S': 0}):
        subset = [r for r in worlds if all(r[k] == v for k, v in facts.items())]
        bound = {'evidence': ' '.join(f'{k}={v}' for k,v in facts.items()) or 'unknown'}
        for column in ('b2', 'b3', 'both'):
            values = [r[column] for r in subset]
            bound[column + '_lo'] = min(values)
            bound[column + '_hi'] = max(values)
        outputs.append(bound)
    return outputs
