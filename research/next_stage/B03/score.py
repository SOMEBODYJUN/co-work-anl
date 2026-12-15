"""Score the three frozen two-item preparation lists. Run with -B; stdlib only."""
import argparse
import csv
import itertools
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from statistics import mean

from leads import D, I, R, B, checksum, csvdata, docs, family, sha, write

BATCH = {"initial": D, "followup": D / "followup", "verification": D / "verification"}
TASKS = set("OCMRL")


def psv(file):
    with file.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="|"))


def codes(value):
    result = value.split("+")
    assert set(result) <= TASKS and len(result) == len(set(result))
    return set(result)


def load():
    files = [D / n for n in ("score.py", "observations.psv", "variables.jsonl", "pool/inputs.json")]
    files.append(B / "portfolios/v2/readlists.py")
    for name, value in json.loads(files[3].read_text()).items():
        assert checksum(R / name) == value, name
        files.append(R / name)
    priors = {}
    for batch, folder in BATCH.items():
        fp = folder / "prior.sha256"
        files.append(fp)
        for line in fp.read_text().splitlines():
            digest, name = line.split()
            assert checksum(D / name) == digest, name
            files.append(D / name)
        for row in psv(folder / "prior.psv"):
            assert row["sid"] not in priors
            for k in ["signal_only", "add_action"]:
                assert len(codes(row[k])) == 2 and "O" in codes(row[k])
            priors[row["sid"]] = dict(batch=batch, **row)
    rows = psv(D / "observations.psv")
    assert {x["sid"] for x in rows} == set(priors)
    assert len(rows) == len(set(r["key"] for r in rows))
    assert all(json.loads(s) for s in (D / "variables.jsonl").read_text().splitlines())
    files.append(I / "reestimated/matrix_vnext.csv")
    profiles = csvdata(files[-1])
    known = {family(d[key]) for f, key in [("gates", "sid"), ("language", "source")]
             for d in csvdata(I / f"base/{f}.csv")}
    assert not known & {family(s) for s in priors}
    sha.update({str(f.relative_to(R)): checksum(f) for f in files})
    return priors, rows, profiles


def build(priors, rows, profiles):
    evidence, units, matrix = [], [], []

    def locate(sid, key, anchors):
        body = docs[sid]["text"]
        for i, q in enumerate(anchors.split("~"), 1):
            assert body.count(q) == 1, (sid, key, q)
            a = body.index(q)
            evidence.append(dict(sid=sid, key=key, seq=i, start=a, end=a + len(q), quote=q))

    for sid, prior in priors.items():
        d = docs[sid]
        locate(sid, "prior", prior["material"])
        matches = [r for r in rows if r["sid"] == sid]
        linked = [r for r in matches if r["status"] == "linked"]
        assert len({(r["phase"], r["session"]) for r in linked}) == len(linked)
        units.append(dict(**prior, family=family(sid), source_sha=d["sha"],
                          text_sha256=sha256(d["text"].encode()).hexdigest(), chars=len(d["text"]),
                          comments=sum(r["thread_id"] == sid and r["kind"] == "comment" for r in docs.values()),
                          related=" ".join(sorted(x for x, r in docs.items() if x != sid and
                                                 r["kind"] == "article" and family(x) == family(sid))),
                          keys=" ".join(r["key"] for r in matches),
                          linked=len(linked), typed=sum(r["task"] != "U" for r in linked)))
    for obs in rows:
        sid = obs["sid"]
        locate(sid, obs["key"], obs["anchors"])
        p = priors[sid]
        b, a = p["signal_only"], p["add_action"]
        same = [r for r in profiles if r["sid"] == sid and r["phase"] == obs["phase"]]
        assert len(same) <= 1
        # Profile is a retrospective cross-reference, never used to choose either list.
        matrix.append(dict(batch=p["batch"], family=family(sid),
                           **{k:v for k,v in obs.items() if k != "anchors"},
                           profile=same[0]["profile"] if same else "",
                           carrier_prior=p["carrier"], base=b, action=a, changed=int(b != a)))
    return units, evidence, matrix


def score(r, tasks):
    b, a = codes(r["base"]), codes(r["action"])
    return len(tasks & b), len(tasks & a), len(tasks & a) - len(tasks & b)


def compare(matrix):
    exact, bounds = [], []
    sets = [set(c) for n in range(1,6) for c in itertools.combinations("OCMRL", n)]
    for r in matrix:
        if r["status"] != "linked":
            continue
        record = {k:r[k] for k in ("batch", "key", "sid", "family", "task", "base", "action", "changed")}
        if r["task"] != "U":
            t = codes(r["task"])
            b, a, d = score(r, t)
            exact.append(dict(**record, required=len(t), base_hits=b, action_hits=a, delta=d,
                              missed_base="+".join(sorted(t-codes(r["base"]))),
                              missed_action="+".join(sorted(t-codes(r["action"])))))
            options = [t]
        else:
            options = sets
        # The two lists always face the SAME set, including for unknown requirements.
        scores = [score(r, s) for s in options]
        bounds.append(dict(**record, possibilities=len(options),
                           **{k + suffix: fn(x[i] for x in scores)
                              for i,k in enumerate(("base","action","delta"))
                              for suffix,fn in [("_lo",min),("_hi",max)]}))
    return exact, bounds


def summary(units, exact, bounds):
    out = []
    for batch in BATCH:
        for changed in [False, True]:
            def select(rows):
                return [r for r in rows if r["batch"] == batch and (not changed or r["changed"])]
            u = [r for r in units if r["batch"] == batch and
                 (not changed or r["signal_only"] != r["add_action"])]
            x, z = select(exact), select(bounds)
            for weight in ["key", "family"]:
                def avg(rows, col):
                    if not rows:
                        return ""
                    return round(mean(mean(r[col] for r in rows if r[weight] == g)
                                      for g in sorted({r[weight] for r in rows})), 8)
                out.append(dict(batch=batch, subset="changed" if changed else "all", weight=weight,
                                sources=len(u), linked=len(z), typed=len(x), unknown=len(z)-len(x),
                                linked_families=len({r["family"] for r in z}),
                                typed_families=len({r["family"] for r in x}),
                                **{k:avg(x,k) for k in ("base_hits","action_hits","delta")},
                                **{"linked_"+k:avg(z,k) for k in ("delta_lo","delta_hi")}))
    return out


def alternatives(matrix):
    by_key = {r["key"]:r for r in matrix}
    cases = []
    for main, validation in itertools.product("OC", "RM"):
        tasks = main + "+" + validation
        b,a,d = score(by_key["V01"],codes(tasks))
        cases.append(dict(key="V01", condition="primary" if tasks=="O+R" else "alternate",
                          task=tasks, base_hits=b, action_hits=a, delta=d))
    for key, name in [("V04","assume_slides_match_course_code"), ("F01","third_party_answer_exposed")]:
        r = by_key[key]
        b,a,d = score(r,codes(r["task"]))
        cases.append(dict(key=key, condition=name, task=r["task"], base_hits=b, action_hits=a, delta=d))
    return cases


def main(out):
    priors, rows, profiles = load()
    units, evidence, matrix = build(priors, rows, profiles)
    exact, bounds = compare(matrix)
    (out / "relations").mkdir(exist_ok=True, parents=True)
    (out / "feedback_recompute").mkdir(exist_ok=True)
    write(out / "matrix_vnext.csv", matrix)
    write(out / "relations/sources.csv", units)
    write(out / "relations/evidence.csv", evidence)
    write(out / "relations/typed.csv", exact)
    write(out / "relations/ranges.csv", bounds)
    write(out / "relations/comparison.csv", summary(units, exact, bounds))
    write(out / "feedback_recompute/alternatives.csv", alternatives(matrix))
    (out / "relations/inputs.json").write_text(json.dumps(sha,sort_keys=True,indent=2)+"\n")
    print(len(units), "sources", len(evidence), "anchors", len(matrix), "reviews",
          len(bounds), "linked", len(exact), "typed", Counter(r["status"] for r in matrix))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True, help="Use an empty output directory.")
    target = parser.parse_args().out
    if target.exists() and any(target.iterdir()):
        parser.error("Use a fresh directory to keep saved results.")
    main(target)
