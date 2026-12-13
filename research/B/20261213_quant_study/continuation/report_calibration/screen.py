"""Lock a new reporting panel by list cues and existing B coverage."""
import argparse
import csv
import json
import re
import sys
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "report_layers"))
from screen_sources import CUES, ROOT, read_inputs, checksum, write

EARLIER = (
    "naming_transfer/results/matrix.csv",
    "report_layers/locked/queue.csv",
    "naming_selection/results/scoped_totals.csv",
)
BIG_LIST = re.compile(
    r"(?im)^.{0,14}(?:投递|报名|申请|夏令营|预推免|投报).{0,12}(?:情况|汇总|一览|结果|名单|总结)[：:]?|"
    r"(?:我|本人|笔者).{0,8}(?:一共|共计|总共|总计).{0,6}(?:投|报)"
)
OUTCOME = re.compile(r"入营|未入|没入|入围|初审|拒|优营|没去|录取|复试")
LIST = re.compile(r"(?m)^(?:\s*\d{1,2}[\.、．)）]|\s*[•●*\-]|学校\s+学院|院校\s+|[\w]{2,9}\s{1,5}(?:未入|没入|入围|通过|优营))")
SALT = "admitted-detail-calibration-20261213"
BUDGET = 22


def main(output):
    docs, ids, hashes, prior = read_inputs(ROOT)
    excluded = set()
    for relative in EARLIER:
        path = HERE.parent / relative
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        with path.open(encoding="utf-8") as stream:
            excluded.update(row["family"] for row in csv.DictReader(stream))
    candidates = []
    scanned = {"articles": 0, "comments": 0}
    for sid, doc in docs.items():
        scanned[doc["kind"] + "s"] += 1
        family = ids[sid]["family"]
        if doc["kind"] != "article" or family in excluded:
            continue
        text = doc["text"]
        if not re.search(r"夏令营|推免|保研", doc["title"] + text):
            continue
        lists = list(CUES["list"].finditer(text)) + list(BIG_LIST.finditer(text))
        if not lists or len(list(OUTCOME.finditer(text))) < 4 or not CUES["stop"].search(text):
            continue
        local = 0
        for hit in lists:
            nearby = text[hit.end():hit.end()+550]
            local = max(local, min(3, len(LIST.findall(nearby))) + min(3, len(OUTCOME.findall(nearby))))
        if local < 2:
            continue
        draw = sha256(f"{SALT}:{sid}".encode()).hexdigest()
        candidates.append(dict(source_id=sid, family=family, sha=doc["sha"], title=doc["title"],
                               prior="|".join(sorted(prior.get(family, []))), local=local, draw=draw))
    candidates.sort(key=lambda row: (-row["local"], bool(row["prior"]), row["draw"]))
    families = {}
    for row in candidates:
        families.setdefault(row["family"], row)
    shortlist = list(families.values())[:BUDGET]
    output.mkdir(parents=True)
    write(output / "queue.csv", [dict(rank=i, **row) for i, row in enumerate(shortlist, 1)])
    (output / "screen.json").write_text(json.dumps(dict(**scanned, source_families=len(families), rules={"additional_list": BIG_LIST.pattern, "outcome": OUTCOME.pattern},
        excluded_prior_families=len(excluded), salt=SALT, budget=BUDGET, inputs=hashes),
        ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    main(cli.parse_args().output)
