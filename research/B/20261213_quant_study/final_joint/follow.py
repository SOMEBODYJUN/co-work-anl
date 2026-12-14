"""Screen broader preparation and credential language for a follow-up sample."""
from collections import Counter
import csv
from hashlib import sha256
import json
import re
from pathlib import Path
import sys

from screen import HERE, ADMISSION, corpus, write

PATTERNS = [
    re.compile(r"(?:(?:收到|见到|看见|看到|得知|通知|初审|入围|入营|进面|初筛|出名单)"
               r"[^。！？\n]{0,28}(?:之后|以后|后|前|那天|次日|当天|才|第二天|时间))[^。！？\n]{0,22}"
               r"(?:突击|复习|刷题|备考|背稿|学了|练[习了]|准备|做了ppt|写了稿)"),
    re.compile(r"(?:复习|刷题|备考|练习|准备)[^。！？\n]{0,30}(?:仅剩|前[一两二三四五]天|不到[一两二三四五]天|"
               r"[一两二三四五]天时间|一个?星期|一两天|一晚上|一整晚|通宵|不够|不会考|没考|实际考|发现|被问)"),
    re.compile(r"(?:晚到|没出|未出|没下发|核发|压线|出了|刷掉|更换|改报|调剂)[^。！？\n]{0,20}"
               r"(?:论文|竞赛|六级|学位|通知|准备|名次|排名|证明|成绩|盖章|题型)"),
]


def run(out):
    docs, ids, _, prior = corpus()
    original = HERE / "locked/candidates.csv"
    with original.open(encoding="utf-8", newline="") as file:
        exclude = {r["source_id"] for r in csv.DictReader(file)}
    rows = []
    for sid, doc in sorted(docs.items()):
        if sid in exclude or doc["kind"] != "article" or not ADMISSION.search(doc["title"] + doc["text"]):
            continue
        hits = [sum(1 for _ in p.finditer(doc["text"])) for p in PATTERNS]
        if not any(hits) and sid != "ZH-AF5279C095":
            continue
        family = ids[sid]["family"]
        rows.append(dict(source_id=sid, family=family, sha=doc["sha"],
                         title=doc["title"].splitlines()[0], chars=len(doc["text"]),
                         prior="|".join(sorted(prior.get(family, ()))),
                         late=hits[0], gap=hits[1], change=hits[2], linked_agent=int(sid == "ZH-AF5279C095")))
    rows.sort(key=lambda r: (-r["late"], -r["gap"], -r["change"], r["source_id"]))
    out.mkdir()
    write(out / "candidates.csv", rows)
    stats = Counter("prior" if r["prior"] else "outside_prior" for r in rows)
    stats["families"] = len({r["family"] for r in rows})
    stats["initial_sources_excluded"] = len(exclude)
    (out / "frame.json").write_text(json.dumps({
        "counts": stats, "primary_frame_sha": sha256(original.read_bytes()).hexdigest(),
        "followup_sha": sha256((HERE / "FOLLOW.md").read_bytes()).hexdigest(),
        "code_sha": sha256(Path(__file__).read_bytes()).hexdigest()
    }, sort_keys=True, indent=2) + "\n")


if __name__ == "__main__":
    run(Path(sys.argv[1]))
