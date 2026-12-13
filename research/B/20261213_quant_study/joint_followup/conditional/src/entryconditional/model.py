"""Ridge-regularized exact conditional likelihood and literal train-only support."""
from collections import defaultdict
from itertools import product

import numpy as np
import pandas as pd
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import expit
from statsmodels.discrete.conditional_models import ConditionalLogit

from .data import STRATUM, AMBIGUOUS, MISSING, informative


LEVELS = {
    'school': ['school', 'stage'],
    'track': ['school', 'stage', 'direction'],
    'department': ['school', 'stage', 'department'],
    'detail': ['school', 'stage', 'department', 'program', 'degree'],
}


def keys(t, level):
    cols = LEVELS[level]
    a = t[cols].fillna('')
    valid = ~a.isin(MISSING).any(axis=1) & ~a.school.isin(AMBIGUOUS)
    # Never make a common bucket for unknown schools, tracks or departments.
    return a.agg(lambda r: tuple(r), axis=1).where(valid, None)


class Support:
    """For a single categorical model, trace cross-stratum links in the training data."""

    def __init__(self, train, level):
        a = train.assign(key=keys(train, level)).dropna(subset=['key'])
        self.seen = a.groupby('key').validation_group.nunique().to_dict()
        self.edges = defaultdict(set)
        by_key = defaultdict(set)
        for _, b in a.groupby(STRATUM):
            yes, no = set(b.key[b.y == 1]), set(b.key[b.y == 0])
            for u, v in product(yes, no):
                if u != v:
                    group = b.validation_group.iloc[0]
                    self.edges[u, v].add(group)
                    by_key[u].add(group)
                    by_key[v].add(group)
        self.informative = {k: len(g) for k, g in by_key.items()}
        labels = {k: i for i, k in enumerate(sorted(self.informative))}
        n = len(labels)
        graph = np.zeros((n, n), dtype=np.int8)
        for u, v in self.edges:
            graph[labels[u], labels[v]] = 1
        self.parts = {}
        for method in ['strong', 'weak']:
            _, ids = connected_components(csr_matrix(graph), directed=True, connection=method)
            self.parts[method] = {k: int(ids[i]) for k, i in labels.items()}

    def relation(self, u, v):
        if u is None or v is None:
            return 'missing'
        if u == v:
            return 'same'
        if u not in self.seen or v not in self.seen:
            return 'unseen'
        for strength in ['strong', 'weak']:
            parts = self.parts[strength]
            if u in parts and parts[u] == parts.get(v):
                return strength
        return 'disconnected'


def encode(train, test, levels):
    """For a missing or unseen key the additive term is zero, with coverage exported."""
    labels, xs, zs = [], [], []
    for k in levels:
        tr, te = keys(train, k), keys(test, k)
        vocab = sorted(set(tr.dropna()))
        labels.extend(vocab)
        for data, block in [(tr, xs), (te, zs)]:
            lookup = {v: i for i, v in enumerate(vocab)}
            x = np.zeros((len(data), len(vocab)))
            for i, value in enumerate(data):
                if value in lookup:
                    x[i, lookup[value]] = 1
            block.append(x)
    return labels, np.column_stack(xs), np.column_stack(zs)


def ridge(x, y, groups=None, penalty=1.0):
    """Use statsmodels' exact denominator and analytic score for the conditional fit.

    With no groups, the caller supplies unpenalized stage intercepts in the last two
    columns of the pooled comparator. Both losses are sums, not averages.
    """
    weight = np.full(x.shape[1], float(penalty))
    if groups is not None:
        model = ConditionalLogit(y, x, groups=groups)

        def objective(beta):
            return (-model.loglike(beta) + 0.5 * np.dot(weight * beta, beta),
                    -model.score(beta) + weight * beta)
    else:
        weight[-2:] = 0.0

        def objective(beta):
            eta = x @ beta
            return (np.logaddexp(0, eta).sum() - y @ eta + 0.5 * np.dot(weight * beta, beta),
                    x.T @ (expit(eta) - y) + weight * beta)

    res = minimize(objective, np.zeros(x.shape[1]), method='L-BFGS-B', jac=True,
                   options={'ftol': 1e-13, 'gtol': 1e-8, 'maxiter': 1000})
    err = np.max(np.abs(res.jac))
    if not res.success or not np.isfinite(res.fun) or not err < 1e-4:
        raise ArithmeticError(f'{res.message}, gradient {err}')
    return res.x, dict(iterations=res.nit, gradient_max=err, objective=res.fun)


def fit(train, test, levels, conditional=True):
    # Explicitly record the omitted constant-outcome strata instead of relying on
    # the library warning. Dropping them contributes exactly zero log likelihood.
    a = train[informative(train)] if conditional else train
    labels, x, z = encode(a, test, levels)
    groups = None
    if conditional:
        groups = a.groupby(STRATUM).ngroup().to_numpy()
    else:
        for stage in ['pre', 'summer']:
            labels.append(('intercept', stage))
            x = np.column_stack([x, a.stage.eq(stage).astype(float)])
            z = np.column_stack([z, test.stage.eq(stage).astype(float)])
    beta, diag = ridge(x, a.y.to_numpy(), groups)
    diag.update(rows=len(a), groups=a.validation_group.nunique(), strata=a.groupby(STRATUM).ngroups,
                columns=x.shape[1], omitted_rows=len(train)-len(a))
    return z @ beta, list(zip(labels, beta)), diag
