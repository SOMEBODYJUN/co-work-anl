"""Freeze candidates for a transfer panel without requiring an explicit exit cue."""
import argparse
import csv
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "report_calibration"))
from screen import BIG_LIST, CUES, ROOT, checksum, read_inputs, write

EXCLUDE = (
    "naming_selection/locked/review.csv",
    "naming_transfer/locked/review_queue.csv",
    "naming_transfer/results/matrix.csv",
    "report_layers/locked/queue.csv",
    "report_calibration/locked/queue.csv",
    "started_within_entry/extension/measured/formal.csv",
)
OUTCOME = re.compile(r"未入营|没入营|入营|入围|初筛|初审|没过|通过|优营|淘汰|未入围|被拒|✅|❌|✔|×")
PERSON_LEDGER = re.compile(
    r"[投报申][了过][^。！\n]{0,28}(?:所|个|家|如下)|"
    r"(?:我的|本人|个人).{0,12}(?:申请|投递|报名|入围|入营)|"
    r"(?:入营并参营|学校\s+学院|院校\s+项目|入营未参营|未入营[:：]|通过初筛[:：])"
)
STAGE = re.compile(r"夏令营|夏营|预推免|预推|保研|推免")
REPORT_TITLE = re.compile(r"复盘|经验|经历|记录|总结|回忆|面经|纪实|分享")
SALT = "report-fourth-transfer-panel"
BUDGET = 30


def run(output):
    docs, ids, hashes, prior = read_inputs(ROOT)
    excluded = set()
    for relative in EXCLUDE:
        path = HERE.parent / relative
        hashes[str(path.relative_to(ROOT))] = checksum(path)
        with path.open(encoding="utf-8") as stream:
            excluded.update(row["family"] for row in csv.DictReader(stream))
    candidates = []
    for sid, doc in docs.items():
        family = ids[sid]["family"]
        if doc["kind"] != "article" or family in excluded:
            continue
        body = doc["text"]
        if not STAGE.search(doc["title"] + body):
            continue
        list_cues = [*CUES["list"].finditer(body), *BIG_LIST.finditer(body),
                     *PERSON_LEDGER.finditer(body)]
        result_lines = [line for line in body.splitlines()
                        if 5 <= len(line) <= 300 and OUTCOME.search(line)]
        local = max((len(OUTCOME.findall(body[cue.end():cue.end()+800]))
                     for cue in list_cues), default=0)
        explicit = local >= 2 and len(OUTCOME.findall(body)) >= 6
        compact = len(result_lines) >= 2 and REPORT_TITLE.search(doc["title"])
        if compact and len(OUTCOME.findall(body)) < 5:
            compact = False
        if not (explicit or compact):
            continue
        draw = sha256(f"{SALT}:{sid}".encode()).hexdigest()
        candidates.append(dict(source_id=sid, family=family, sha=doc["sha"], title=doc["title"],
                               local=len(list_cues), nearby_outcomes=local, result_lines=len(result_lines),
                               explicit=int(explicit), draw=draw,
                               prior="|".join(sorted(prior.get(family, [])))))
    candidates.sort(key=lambda row: (-row["explicit"], -min(row["result_lines"], 12), row["draw"]))
    families = {}
    for row in candidates:
        families.setdefault(row["family"], row)
    output.mkdir(parents=True, exist_ok=True)
    write(output / "queue.csv", [dict(rank=i, **r) for i, r in enumerate(list(families.values())[:BUDGET], 1)])
    metadata = dict(articles=sum(d["kind"] == "article" for d in docs.values()),
                    comments=sum(d["kind"] == "comment" for d in docs.values()),
                    qualifying_families=len(families), excluded_families=len(excluded),
                    budget=BUDGET, salt=SALT, inputs=hashes)
    (output / "screen.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    run(cli.parse_args().output)
