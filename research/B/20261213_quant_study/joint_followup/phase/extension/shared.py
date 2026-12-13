"""Sharp static-score bounds over common notification/submission timelines.

The same ordered notifications apply to every target and to both B9 seeds.
Only notification-on-notification and notification-on-target order constraints
are used. This is not an estimator of the applicants' actual dates.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import itertools
import json
import math
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
import scipy
from scipy.optimize import brentq
from scipy.special import expit, softmax

HERE = Path(__file__).resolve().parent
PHASE = HERE.parent
sys.path.insert(0, str(PHASE))
from frame import DB, OLD, ROOT, EVENTS, export
from replay import read, review_orders

FRAME = PHASE / "inputs/dependencies.csv"
OOF = OLD.with_name("hierarchical_oof_predictions.csv")
DIAG = OLD.with_name("hierarchical_fit_diagnostics.csv")
MODEL = "hier_full_library"


def gain_table(links, predictions, scales, updates):
    """Compute the 2^n x targets scores separately for each split."""
    person, = {r["person_id"] for r in links}
    events = sorted({r["consumed_summer_event_id"] for r in links})
    targets = sorted({r["target_event_id"] for r in links})
    assert len(links) == len(targets) * len(events) == len({
        (r["target_event_id"], r["consumed_summer_event_id"]) for r in links})
    n = len(events)
    masks = (np.arange(1 << n)[:, None] >> np.arange(n)) & 1
    nodes, weights = np.polynomial.hermite.hermgauss(21)
    logweights = np.log(weights / np.sqrt(np.pi))
    tables = {}
    worst = 0.0
    for seed in ("812", "1209"):
        rows = [r for r in updates if r["person_id"] == person and r["seed"] == seed]
        fold, = {r["fold"] for r in rows}
        group = seed, fold
        offsets = np.sqrt(2) * nodes * scales[group]

        def logits(event):
            p = float(predictions[group, event]["p"])
            b = brentq(lambda x: expit(x + offsets) @ np.exp(logweights) - p, -60, 60)
            return b + offsets

        z = np.stack([logits(e) for e in events])
        y = np.array([float(predictions[group, e]["y"]) for e in events])
        assert all(y[events.index(r["consumed_summer_event_id"])] == float(r["consumed_I"]) for r in links)
        posterior = softmax(logweights + masks @ (y[:, None] * z - np.logaddexp(0, z)), axis=1)
        p = posterior @ expit(np.stack([logits(t) for t in targets])).T
        by_event = {r["event_id"]: r for r in rows}
        assert sorted(by_event) == targets
        base = np.array([float(by_event[t]["p"]) for t in targets])
        old = np.array([float(by_event[t]["p_updated"]) for t in targets])
        worst = max(worst, abs(p[0] - base).max(), abs(p[-1] - old).max())
        assert worst < 1e-10
        p[0] = base
        target_y = np.array([float(by_event[t]["y"]) for t in targets])
        tables[seed] = np.where(target_y, np.log(p / base), np.log((1 - p) / (1 - base)))
    tables["joint"] = (tables["812"] + tables["1209"]) / 2
    return events, targets, tables, worst


def pareto(values, witness):
    """Discard dominated states. No rounding in the dominance test."""
    if values.shape[1] == 2:
        # A descending scan along coordinate one leaves only new records
        # along coordinate two. Sort by the second key too to break ties.
        order = np.lexsort((-values[:, 1], -values[:, 0]))
        z = values[order, 1]
        keep = order[np.r_[True, z[1:] > np.maximum.accumulate(z[:-1])]]
    else:
        # Prefer likely dominators. No state is removed by score sum alone.
        order = np.argsort(-values.sum(axis=1), kind="stable")
        keep = []
        while order.size:
            best = order[0]
            keep.append(best)
            rest = order[1:]
            order = rest[(values[rest] > values[best]).any(axis=1)]
    return values[keep], witness[keep]


def optimize(gains, sign, valid=None, available=None):
    """Maximize sign times gain on a nested chain with reversible prefix DP.

    valid[m] allows notification prefix m. available[m,t] permits submission t
    at that prefix. The return has one row per budget of notifications that
    might still be unknown at the earliest submission of this person.
    """
    size, m = gains.shape
    n = size.bit_length() - 1
    assert size == 1 << n
    valid = np.ones(size, bool) if valid is None else valid
    score = sign * gains
    if available is not None:
        score = np.where(available, score, -np.inf)
    by_budget = []
    peak = 0
    last = {}
    for budget in range(n + 1):
        level = {}
        best = (-np.inf, None) if not by_budget else by_budget[-1]
        for missing in itertools.combinations(range(n), budget):
            mask = size - 1 - sum(1 << bit for bit in missing)
            if not valid[mask]:
                continue
            if not budget:
                values = score[[mask]]
                witness = np.full((1, m), mask, dtype=np.int32)
            else:
                suffixes = [last[mask | (1 << bit)] for bit in missing if mask | (1 << bit) in last]
                if not suffixes:
                    continue
                prev = np.concatenate([x[0] for x in suffixes])
                prev_witness = np.concatenate([x[1] for x in suffixes])
                values = np.maximum(prev, score[mask])
                witness = np.where(prev > score[mask], prev_witness, mask)
                values, witness = pareto(values, witness)
            level[mask] = values, witness
            peak = max(peak, len(values))
            totals = values.mean(axis=1)
            i = totals.argmax()
            if totals[i] > best[0]:
                best = float(totals[i]), witness[i].tolist()
        last = level
        by_budget.append(best)
    return [(sign * value, witness) for value, witness in by_budget], peak


def data():
    groups = defaultdict(list)
    for r in read(FRAME):
        groups[r["person_id"]].append(r)
    pr = {((r["seed"], r["fold"]), r["event_id"]): r
          for r in read(OOF) if r["model"] == MODEL}
    scales = {(r["seed"], r["fold"]): float(r["sigma_person"])
              for r in read(DIAG) if r["model"] == MODEL}
    upd = [r for r in read(OLD) if r["model"] == MODEL]
    return groups, pr, scales, upd


def evidence():
    """Verify each source location and the mapping to recovered event keys."""
    rows = read(HERE / "review.psv", "|")
    with EVENTS.open(encoding="utf-8-sig", newline="") as handle:
        events = {r["event_id"]: r for r in csv.DictReader(handle)}
    anchors = []
    with sqlite3.connect(DB.as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        for index, r in enumerate(rows, 1):
            source = r["source_id"]
            body, sha = db.execute("select text,sha from source_documents where source_id=?", (source,)).fetchone()
            text_sha = hashlib.sha256(body.encode()).hexdigest()
            for col in ("first", "second"):
                if r[col]:
                    assert all(events[e]["doc_id"] == source for e in r[col].split(","))
            for col in ("anchor_a", "anchor_b"):
                quote = r[col]
                assert quote and body.count(quote) == 1
                start = body.index(quote)
                anchors.append(dict(review_row=index, field=col, source_id=source,
                                    source_sha=sha, text_sha=text_sha, start=start, end=start + len(quote), quote=quote))
    return rows, anchors


def rules(events, targets, rows, inherited, use_context, use_stress):
    """Allowed notification prefixes and permitted submission positions."""
    states = np.arange(1 << len(events))
    valid = np.ones(len(states), bool)
    eligible = np.ones((len(states), len(targets)), bool)
    before = set()
    order = set()
    for r in rows:
        first, second = r["first"], r["second"]
        if first not in events:
            continue
        if r["kind"] == "signal_order":
            assert second in events
            order.add((first, second))
        elif (r["kind"] == "context" and use_context) or (r["kind"] == "stress" and use_stress):
            assert second in targets
            before.add((second, first))
    for (target, event), level in inherited.items():
        if target in targets and (level == "before" or (use_context and level == "context")):
            before.add((target, event))
    for first, second in order:
        valid &= ((states >> events.index(first)) & 1 >= (states >> events.index(second)) & 1)
    for target, event in before:
        eligible[:, targets.index(target)] &= ((states >> events.index(event)) & 1).astype(bool)
    return valid, eligible, len(order), len(before)


def combine(curves, sign):
    """Min/max convolution over persons. One unit is one distinct signal."""
    dp = [(0., ())]
    for curve in curves:
        nxt = [(-sign * np.inf, None)] * (len(dp) + len(curve) - 1)
        for j, (v, path) in enumerate(dp):
            for k, (w, _) in enumerate(curve):
                if sign * (v + w) > sign * nxt[j + k][0]:
                    nxt[j + k] = v + w, path + (k,)
        dp = nxt
    return [(v / len(curves), path) for v, path in dp]


def check_witness(values, sol, valid, eligible):
    """A chain of downsets can be completed to a notification order."""
    n = len(values).bit_length() - 1
    for budget, (value, masks) in enumerate(sol):
        assert masks is not None
        chain = sorted(set(masks))
        assert all(x & y == x for x, y in zip(chain, chain[1:]))
        assert n - chain[0].bit_count() <= budget
        assert all(valid[m] and eligible[m, i] for i, m in enumerate(masks))
        assert abs(value - values[masks, np.arange(len(masks))].mean()) < 1e-12


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    out = parser.parse_args().output
    out.mkdir(parents=True, exist_ok=True)
    groups, pr, scales, upd = data()
    rows, anchors = evidence()
    inherited, _ = review_orders(read(FRAME))
    assert sum(s == "context" for s in inherited.values()) == 10
    assert not ({"before", "after"} & set(inherited.values()))
    export(out / "anchors.csv", anchors)
    scenarios = {"shared": (False, False), "context": (True, False), "fudan_stress": (True, True)}
    solutions = defaultdict(dict)
    records, people, sensitivity, witnesses = [], [], [], []
    frame = {}
    max_error = 0.
    for person, links in groups.items():
        events, targets, tables, error = gain_table(links, pr, scales, upd)
        max_error = max(max_error, error)
        label = {r["consumed_summer_event_id"]: int(float(r["consumed_I"])) for r in links}
        frame[person] = events, targets, tables, label
        for split, values in tables.items():
            cache = {}
            for mode, flags in scenarios.items():
                if split != "joint" and mode != "shared":
                    continue
                valid, eligible, orders, before = rules(events, targets, rows, inherited, *flags)
                record = dict(mode=mode, split=split, person=person, signals=len(events),
                              yes=sum(label.values()), targets=len(targets), signal_orders=orders,
                              required_before=before, old=values[-1].mean())
                possible = eligible & valid[:, None]
                all_yes = sum(1 << i for i, e in enumerate(events) if label[e])
                all_no = len(values) - 1 - all_yes
                assert valid[all_yes] and valid[all_no]
                # Stress when knowledge of every negative is withheld, and vice versa.
                # The bare profiles may violate contextual edges, so save for shared only.
                for field, mask in (("only_known_yes", all_yes), ("only_known_no", all_no)):
                    record[field] = values[mask].mean() if mode == "shared" else ""
                for sign, side in ((-1, "min"), (1, "max")):
                    key = (sign, valid.tobytes(), eligible.tobytes())
                    if key not in cache:
                        cache[key] = optimize(values, sign, valid, eligible)
                    sol, peak = cache[key]
                    check_witness(values, sol, valid, eligible)
                    solutions[mode, split, side][person] = sol
                    record["separate_" + side] = sign * np.where(possible, sign * values, -np.inf).max(axis=0).mean()
                    record["shared_" + side] = sol[-1][0]
                    record["peak_" + side] = peak
                    assert sign * (record["separate_" + side] - sol[-1][0]) >= -1e-12
                people.append(record)

    for (mode, split, side), solution in sorted(solutions.items()):
        sign = 1 if side == "max" else -1
        curve = combine(list(solution.values()), sign)
        rows = [r for r in people if r["mode"] == mode and r["split"] == split]
        old = float(np.mean([r["old"] for r in rows]))
        threshold = next((k for k, (v, _) in enumerate(curve) if v <= 0), None)
        records.append(dict(mode=mode, split=split, side=side, signals=sum(r["signals"] for r in rows),
                            required_before=sum(r["required_before"] for r in rows),
                            signal_orders=sum(r["signal_orders"] for r in rows),
                            old=old, targetwise=np.mean([r["separate_" + side] for r in rows]),
                            common=curve[-1][0], first_nonpositive=threshold,
                            only_known_yes=np.mean([r["only_known_yes"] for r in rows]) if mode == "shared" else "",
                            only_known_no=np.mean([r["only_known_no"] for r in rows]) if mode == "shared" else ""))
        for budget, (gain, path) in enumerate(curve):
            assert sign * (gain - old) >= -1e-12
            assert not budget or sign * (gain - curve[budget - 1][0]) >= -1e-12
            if not budget:
                assert abs(gain - old) < 1e-12
            sensitivity.append(dict(mode=mode, split=split, side=side, budget=budget, gain=gain))
            if budget not in {threshold, len(curve) - 1}:
                continue
            for person, k in zip(solution, path):
                events, targets, tables, label = frame[person]
                person_gain, masks = solution[person][k]
                for j, (target, mask) in enumerate(zip(targets, masks)):
                    late = [e for i, e in enumerate(events) if not (mask >> i) & 1]
                    witnesses.append(dict(mode=mode, split=split, side=side, budget=budget,
                                          person=person, target=target,
                                          omitted=",".join(late), omitted_yes=sum(label[e] for e in late),
                                          omitted_no=sum(1 - label[e] for e in late),
                                          target_gain=tables[split][mask, j], person_gain=person_gain))
    assert len(frame) == 19
    assert sum(len(e) for e, t, _, _ in frame.values()) == 84
    assert sum(len(t) for e, t, _, _ in frame.values()) == 66
    assert sum(len(t) * len(e) for e, t, _, _ in frame.values()) == 546
    for file, records_out in (("people", people), ("bounds", records), ("budgets", sensitivity),
                              ("witnesses", witnesses)):
        export(out / (file + ".csv"), records_out)
    paths = [DB, FRAME, OOF, DIAG, OLD, EVENTS, PHASE / "orders.psv", PHASE / "extensions.psv",
             HERE / "review.psv", PHASE / "frame.py", PHASE / "replay.py", HERE / "shared.py"]
    meta = dict(model=MODEL, source="fixed B9 OOF probabilities, no fitting", people=len(frame),
                explicit_signal_orders=sum(r["signal_orders"] for r in people
                                           if r["split"] == "joint" and r["mode"] == "shared"),
                positive_signals=sum(sum(label.values()) for e, t, _, label in frame.values()),
                replay_error=max_error, python=sys.version.split()[0], numpy=np.__version__,
                scipy=scipy.__version__, inputs={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                                for p in paths})
    (out / "run.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
