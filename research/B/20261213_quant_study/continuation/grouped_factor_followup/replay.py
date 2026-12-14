"""Verify the sealed out-of-family retrieval study and score complete prefixes."""
import argparse
from collections import Counter
import csv
from hashlib import file_digest, sha256
from itertools import combinations, product
import json
from pathlib import Path
import sqlite3
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
LOCK = HERE / "locked"
METHODS = ("factor", "meta", "direct", "task")
BUDGETS = (("docs", 4), ("docs", 8), ("chars", 10000), ("chars", 20000))
HIRING = {"ZH-416977745B", "ZH-BE5EF511EF", "ZH-C856471D74"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    with path.open("rb") as f:
        return file_digest(f, "sha256").hexdigest()


def read(path, delimiter=","):
    with path.open(encoding="utf8", newline="") as f:
        return list(csv.DictReader(f, delimiter=delimiter))


def seal_check():
    for name in ("LOCK.sha256", "BLIND.sha256"):
        for line in (HERE / name).read_text().splitlines():
            expected, filename = line.split("  ", 1)
            require(digest(HERE / filename) == expected, filename)
    meta = json.loads((LOCK / "lock.json").read_text())
    legacy = HERE.parents[1] / "reporting/retrieval/locked/inputs.json"
    for files in (meta["inputs"], json.loads(legacy.read_text())["sha256"]):
        for path, expected in files.items():
            require(digest(ROOT / path) == expected, path)
    return meta


def refit():
    """Rebuild from the original upstream examples through the five saved outputs."""
    upstream = subprocess.check_output([sys.executable, "-B", HERE / "upstream.py"])
    require(upstream == (HERE / "upstream.json").read_bytes(), "upstream examples")
    with TemporaryDirectory(dir=HERE) as scratch:
        output = Path(scratch) / "rebuild"
        subprocess.run([sys.executable, "-B", HERE / "fit.py", output], check=True)
        expected = {p.name: digest(p) for p in LOCK.iterdir()}
        require({p.name: digest(p) for p in output.iterdir()} == expected, "refit")
    print("Upstream examples and all locked files matched byte for byte.")


def load(meta):
    with (ROOT / "data/sources/articles.jsonl").open(encoding="utf8") as f:
        docs = {r["source_id"]: r["text"] for r in map(json.loads, f)}
    db = (ROOT / "data/current/current_fusion.sqlite").as_uri()
    with sqlite3.connect(db + "?mode=ro&immutable=1", uri=True) as conn:
        sql = "SELECT source_id, text FROM source_documents WHERE kind='article'"
        require(dict(conn.execute(sql)) == docs and len(docs) == meta["corpus"], "corpus")

    training, frame = read(LOCK / "targets.csv"), read(LOCK / "frame.csv")
    family = {r["doc_id"]: r["family"] for r in frame}
    require(len(frame) == len(family) == meta["outside_train"], "outside frame")
    require(len(training) == meta["train"], "training")
    require(not {r["family"] for r in training} & set(family.values()), "family overlap")
    require(not {r["doc_id"] for r in training} & family.keys(), "document overlap")
    require(Counter(r["status"] for r in frame) == meta["status"], "status")
    eligible = [r for r in frame if r["status"] == "eligible"]
    require(len({r["family"] for r in eligible}) == meta["eligible_families"], "eligibility")
    require(all(len(docs[r["doc_id"]]) == int(r["corpus_chars"]) for r in frame), "length")

    ranks, orders = read(LOCK / "ranked.csv"), {}
    for model in METHODS:
        winners = {}
        for r in sorted(eligible, key=lambda x: (-float(x[model]), x["doc_id"])):
            winners.setdefault(r["family"], r)
        top = list(winners.values())[:8]
        sealed = [r for r in ranks if r["model"] == model]
        require(len(sealed) == len(top) == 8, "top eight")
        for i, (s, r) in enumerate(zip(sealed, top), 1):
            require(s == dict(model=model, position=str(i), doc_id=r["doc_id"],
                              family=r["family"], chars=r["corpus_chars"], score=r[model]),
                    (model, i))
        orders[model] = [r["doc_id"] for r in sealed]

    ids = sorted(set().union(*orders.values()))
    require(ids == [r["doc_id"] for r in read(LOCK / "review_ids.csv")], "neutral IDs")
    reviews = read(HERE / "blind.tsv", "\t")
    require(ids == [r["doc_id"] for r in reviews] and len(ids) == meta["review_union"], "reviews")
    require(len({family[d] for d in ids}) == meta["review_families"], "review families")
    for r in reviews:
        d = r["doc_id"]
        body = docs[d]
        require(r["work"] in ("0", "1", "?") and r["firsthand"] in ("0", "1"), d)
        require(r["firsthand"] == "0" or r["work"] == "1", d)
        r.update(family=family[d], chars=len(body), text_sha256=sha256(body.encode()).hexdigest(),
                 hiring_only=int(d in HIRING))
        for n in (1, 2):
            anchor = r[f"anchor{n}"]
            require(body.count(anchor) == 1, (d, n))
            r[f"start{n}"] = body.index(anchor)
        for m, order in orders.items():
            r[m + "_position"] = order.index(d) + 1 if d in order else ""
    return {r["doc_id"]: r for r in reviews}, orders


def prefixes(reviews, order):
    """A blocked document ends the prefix, including when the first is too long."""
    cost = 0
    result = [(0, ())]
    for n, doc in enumerate(order, 1):
        cost += reviews[doc]["chars"]
        result.append((cost, tuple(order[:n])))
    return result


def select(prefix, unit, cap):
    return next((cost, ids) for cost, ids in reversed(prefix)
                if (len(ids) if unit == "docs" else cost) <= cap)


def scenarios(reviews):
    unknown = [d for d, r in reviews.items() if r["work"] == "?"]
    known = {d for d, r in reviews.items() if r["work"] == "1"}
    return [(dict(zip(unknown, values)), known | {d for d, x in zip(unknown, values) if x})
            for values in product((0, 1), repeat=len(unknown))]


def score(reviews, orders):
    worlds = scenarios(reviews)
    hits = [yes for _, yes in worlds]
    first = {d for d, r in reviews.items() if r["firsthand"] == "1"}
    nonhiring = first - HIRING
    paths = {m: prefixes(reviews, order) for m, order in orders.items()}
    tables = {k: [] for k in ("prefixes", "budgets", "cases", "pairs", "frontier")}
    tables["evidence"] = list(reviews.values())

    def summary(ids):
        members = set(ids)
        counts = [len(members & h) for h in hits]
        return dict(work_low=min(counts), work_high=max(counts),
                    firsthand=len(members & first), firsthand_nonhiring=len(members & nonhiring))

    for m, path in paths.items():
        for cost, ids in path:
            tables["prefixes"].append(dict(model=m, docs=len(ids), chars=cost,
                                            last=ids[-1] if ids else "", **summary(ids)))

    for unit, cap in BUDGETS:
        key = dict(unit=unit, cap=cap)
        lists = {}
        for m, path in paths.items():
            cost, ids = select(path, unit, cap)
            lists[m] = set(ids)
            blocked = path[len(ids) + 1] if len(ids) + 1 < len(path) else None
            tables["budgets"].append(dict(
                **key, model=m, docs=len(ids), chars=cost, **summary(ids),
                next_id=blocked[1][-1] if blocked else "",
                next_prefix_chars=blocked[0] if blocked else "",
                ids=" ".join(ids)))
        for assignment, yes in worlds:
            tables["cases"].append(dict(**key, **assignment,
                                         **{m: len(ids & yes) for m, ids in lists.items()}))
        for a, b in combinations(orders, 2):
            left, right = lists[a], lists[b]
            lf = {reviews[d]["family"] for d in left}
            rf = {reviews[d]["family"] for d in right}

            def difference(yes, omit=None):
                def count(ids):
                    return sum(reviews[d]["family"] != omit for d in ids & yes)
                return count(left) - count(right)

            diffs = [difference(yes) for yes in hits]
            # Delete one family in the union wherever it occurs, without refilling.
            deleted = [difference(yes, f) for yes in hits for f in (lf | rf or {None})]
            deleted_first = [difference(first, f) for f in (lf | rf or {None})]
            tables["pairs"].append(dict(
                **key, left=a, right=b, shared_docs=len(left & right), shared_families=len(lf & rf),
                work_low=min(diffs), work_high=max(diffs), firsthand=difference(first),
                firsthand_nonhiring=difference(nonhiring),
                drop_family_work_low=min(deleted), drop_family_work_high=max(deleted),
                drop_family_firsthand_low=min(deleted_first), drop_family_firsthand_high=max(deleted_first),
                left_only=" ".join(sorted(left - right)), right_only=" ".join(sorted(right - left))))

    # Post-lock sensitivity, exactly constant between consecutive prefix costs.
    upper = max(cap for unit, cap in BUDGETS if unit == "chars")
    steps = sorted({cost for path in paths.values() for cost, _ in path if cost <= upper})
    for start, stop in zip(steps, steps[1:] + [upper + 1]):
        row = dict(from_chars=start, through_chars=stop - 1)
        for m, path in paths.items():
            _, ids = select(path, "chars", start)
            row.update({f"{m}_{k}": v for k, v in summary(ids).items()})
        tables["frontier"].append(row)
    return tables


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="fresh output directory")
    parser.add_argument("--refit", action="store_true", help="run frozen upstream.py and fit.py")
    args = parser.parse_args()
    meta = seal_check()
    if args.refit:
        refit()
    tables = score(*load(meta))
    args.output.mkdir(parents=True, exist_ok=False)
    for name, rows in tables.items():
        with (args.output / f"{name}.csv").open("w", encoding="utf8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
    print({name: len(rows) for name, rows in tables.items()})


if __name__ == "__main__":
    main()
