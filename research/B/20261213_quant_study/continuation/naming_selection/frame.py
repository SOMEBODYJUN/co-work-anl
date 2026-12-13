"""Find new author reports with a potential independent submission denominator."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parents[1] / "portfolios" / "v3"))
from compare import read_inputs, csvdata, checksum, write

AMOUNT = r"(?:\d{1,3}|[一二两三四五六七八九十]{1,4})"
SCOPE = re.compile(r"保研|夏令营|推免|预推")
TOTAL = re.compile(
    rf"(?:申报|投了|报了|投递|申请|报名|海投)[：:了\s大概约就一共]*{AMOUNT}"
    rf"[几余多来+]*[个所家项份]|{AMOUNT}[投中拒](?={AMOUNT})"
)
RESULT = re.compile(r"入营|入围|初审|初筛|审核通过|考核资格|收到.{0,10}(?:通知|邀请)|没进|拒|石沉大海")
SALT = "denominator-naming-20261213-v2"


def build():
    docs, ids, hashes, prior = read_inputs(ROOT)
    more = {
        "portfolios/v3/results/families.csv": "source_id",
        "continuation/comment_evidence/locked/review_ids.csv": "doc_id",
    }
    for name, key in more.items():
        path = HERE.parents[1] / name
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        for row in csvdata(path):
            prior[ids[row[key]]["family"]].add(name)

    candidates = []
    for sid, doc in docs.items():
        thread = docs[doc["thread_id"]]
        if not SCOPE.search(thread["title"] + thread["text"]):
            continue
        text = doc["text"]
        hits = list(TOTAL.finditer(text))
        if not hits:
            continue
        close_result = any(RESULT.search(text[max(0, h.start()-30): h.end()+100]) for h in hits)
        priority = int(close_result) + int(any(
            re.search(r"我|本人|一共|只|总共|海投", text[max(0, h.start()-25):h.end()])
            for h in hits))
        draw = hashlib.sha256(f"{SALT}:{sid}".encode()).hexdigest()
        candidates.append(dict(source_id=sid, family=ids[sid]["family"], source_sha=doc["sha"],
                               priority=priority, draw=draw, kind=doc["kind"], thread_id=doc["thread_id"],
                               prior="|".join(sorted(prior.get(ids[sid]["family"], []))),
                               title=" ".join(thread["title"].split()),
                               body_chars=len(text), candidate_count=len(hits)))
    ranked = sorted(candidates, key=lambda row: (-row["priority"], row["draw"]))
    queue = [{**row, "review_order": i + 1} for i, row in enumerate(ranked)]
    return queue, hashes


def main(output):
    queue, hashes = build()
    output.mkdir(parents=True, exist_ok=False)
    write(output / "review.csv", queue)
    payload = dict(articles=2234, comments=6254, matched=len(queue), families=len({row["family"] for row in queue}),
                   salt=SALT, total_regex=TOTAL.pattern,
                   endpoint_cue=RESULT.pattern, hashes=hashes)
    (output / "frame.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
