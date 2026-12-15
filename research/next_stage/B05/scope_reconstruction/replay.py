"""Replay the held-out research-action contrast on reconstructed report scopes."""

import argparse
import hashlib
import json
import math
import sys
from collections import defaultdict
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "denominator_followup"))
from compare import PRED, ROOT, SOURCES, points, read, write
from compare import __file__ as previous_replay

SCOPES = HERE / "scopes.psv"
EVIDENCE = HERE / "evidence.psv"
COMPARABLE = {"entry_comparable", "official_screen"}


def loss(k, n, p):
    return -(k * math.log(p) + (n - k) * math.log1p(-p)) / n


def score_case(scope, models):
    source, phase = scope["source_id"], scope["phase"]
    paired = models.get((source, phase))
    result = dict(**scope, paired=int(paired is not None))
    result.update(dict.fromkeys(("panel", "group", "archive_n", "archive_k", "archive_gain", "rate_lo",
                                "rate_hi", "gain_min", "gain_max", "verdict"), ""))
    if paired is None:
        return result | {"verdict": "no_saved_pair"}
    ref, alt = (paired[name] for name in ("profile", "actions"))
    assert all(ref[key] == alt[key] for key in ("fold", "group", "person", "panel", "n", "k"))
    p, q = float(ref["p"]), float(alt["p"])
    n, k = int(ref["n"]), int(ref["k"])
    archive_gain = loss(k, n, p) - loss(k, n, q)
    assert math.isclose(archive_gain, float(alt["gain"]), abs_tol=1e-9)
    result.update(panel=ref["panel"], group=ref["group"], archive_n=n, archive_k=k,
                  archive_gain=archive_gain)
    if scope["comparability"] not in COMPARABLE:
        return result | {"verdict": "not_compared"}
    n_lo, n_hi, k_lo, k_hi = (int(scope[key]) for key in
                             ("application_lo", "application_hi", "entry_lo", "entry_hi"))
    counts = [(n, k) for n in range(n_lo, n_hi + 1)
              for k in range(k_lo, min(n, k_hi) + 1)]
    assert counts and all(0 <= k <= n for n, k in counts)
    rates = [Fraction(k, n) for n, k in counts]
    gains = [loss(k, n, p) - loss(k, n, q) for n, k in counts]
    low, high = min(gains), max(gains)
    verdict = "favors_actions" if low > 0 else "favors_profile" if high < 0 else "not_identified"
    return result | dict(rate_lo=str(min(rates)), rate_hi=str(max(rates)), gain_min=low, gain_max=high,
                         verdict=verdict)


def main(out):
    scopes = read(SCOPES, "|")
    assert len({scope["case"] for scope in scopes}) == len(scopes)
    sources = {scope["source_id"] for scope in scopes}
    docs = {}
    with SOURCES.open(encoding="utf-8") as stream:
        for line in stream:
            doc = json.loads(line)
            if doc["source_id"] in sources:
                docs[doc["source_id"]] = doc
    evidence = defaultdict(list)
    for item in read(EVIDENCE, "|"):
        key = item["scope"]
        if key.endswith("*"):
            matches = [scope for scope in scopes if scope["case"].startswith(key[:-1])]
        else:
            matches = [scope for scope in scopes if scope["case"] == key]
        assert matches and len({scope["source_id"] for scope in matches}) == 1, key
        doc = docs[matches[0]["source_id"]]
        quote = item["anchor"]
        assert doc["text"].count(quote) == 1, key
        start = doc["text"].index(quote)
        for scope in matches:
            evidence[scope["case"]].append(dict(case=scope["case"], source_id=doc["source_id"],
                                                source_sha=doc["sha"], start=start, end=start + len(quote),
                                                quote=quote, interpretation=item["interpretation"]))
    assert all(evidence[scope["case"]] for scope in scopes)
    models = points()
    out.mkdir(parents=True, exist_ok=False)
    write(out / "scores.csv", [score_case(scope, models) for scope in scopes])
    write(out / "evidence.csv", [row for rows in evidence.values() for row in rows])
    inputs = {path.relative_to(ROOT).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
              for path in (SOURCES, PRED, SCOPES, EVIDENCE, Path(__file__).resolve(), Path(previous_replay))}
    (out / "inputs.json").write_text(json.dumps({"available_person_phase_pairs": len(models),
                                                 "inputs": inputs}, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
