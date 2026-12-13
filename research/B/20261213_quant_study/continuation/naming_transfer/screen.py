"""Complement the count-first frame with partitions and explicit reporting choices."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path.insert(0, str(HERE.parent / "naming_selection"))
from frame import build, read_inputs, write

AMOUNT = r"(?:[0-9]{1,3}|[一二两三四五六七八九十]{1,5})"
STAGE = re.compile(r"保研|夏令营|参营|入营|推免|预推")
PATTERNS = {
    "not_written": re.compile(
        r"(?:没入营|未入营|被拒|被刷|没进|挂了|没过|被鸽|放弃|没去|未通过)"
        r"[^。！？\n]{0,26}(?:不写|不列|不赘述|不细说|略过|不展开|不提|不一一|就省略)|"
        r"(?:只写|只列|只说|只贴|只放|重点写|详细写)[^。！？\n]{0,20}(?:入营|通过|面试|被拒|录取|拿到|参加)"
    ),
    "bounded_list": re.compile(
        r"(?:只投|仅投|总共|一共|总计|都投了|报了的|投递情况|投递记录|所有投递|申请情况|报名情况|"
        r"申请结果汇总|入营情况|申请列表|申请总览|投递总览|投递一览|记录如下)"
        r"[^。！？\n]{0,58}(?:入营|未入|没进|被拒|拒信|进面|初筛|如下|[个所家项]|名单|[：:])"
    ),
    "partition": re.compile(
        rf"(?:{AMOUNT}\s*(?:所学校|所院校|个(?:项目|夏令营|学校|院校)|家单位)|"
        rf"(?:入营|入围|进面|通过|没进|被拒)\s*{AMOUNT}\s*[个所项家])"
        r"[^。！？\n]{0,50}(?:其中|全部|全都|均|都|剩|其余|另外|分别|只有|仅有)"
        r"[^。！？\n]{0,36}(?:入营|入围|进面|通过|被拒|被刷|没进|没入|全拒|石沉大海|全挂|全过)"
    ),
    "compact": re.compile(
        rf"{AMOUNT}\s*[投报申]\s*[，,、/;；， ]*\s*{AMOUNT}\s*(?:中|入|拒|过|进)|"
        rf"[投申报]\s*(?:了|递|请)?\s*{AMOUNT}\s*[，,、/;；， ]+\s*"
        rf"(?:中|入营|没入|进面|过初筛|拒|全拒)\s*(?:了)?\s*{AMOUNT}"
    ),
    "failure_total": re.compile(
        rf"(?:[投报]|投递|申请|报名)\s*(?:了)?\s*{AMOUNT}[^。！？\n]{{0,18}}"
        r"(?:全军覆没|全部被拒|全被拒|全拒|没一个|一个都没|一个也没|全挂|都被拒|全部没)"
    ),
}
SALT = "named-entry-selection-transfer-v1"
BUDGET = 55
DENOMINATOR = re.compile(
    rf"(?:只|仅|一共|总共|总计|海)?投(?:了|递了|递|的)?[：:共约大概将近接近超过\s]*"
    rf"{AMOUNT}\s*[多来余+＋]?(?:[个所家项份]|[，。；、,;])|{AMOUNT}\s*投\s*{AMOUNT}|"
    r"(?:总共|一共|合计|仅投|只投|海投)[^。？！\n]{0,36}(?:所学校|院校|个(?:学校|项目|营))"
)
OUTCOME = re.compile(r"入营|入围|初筛|进面|初审|拿到.{0,8}offer|全军覆没|被拒|被刷|石沉大海")


def main(output):
    depth_one, earlier_hashes = build()
    excluded = {row["family"] for row in depth_one}
    docs, ids, hashes, prior = read_inputs(ROOT)
    queue = []
    for sid, doc in docs.items():
        identity = ids[sid]
        if identity["family"] in excluded:
            continue
        thread = docs[doc["thread_id"]]
        if not STAGE.search(thread["title"] + thread["text"]):
            continue
        matches = {
            rule: list(pattern.finditer(doc["text"]))
            for rule, pattern in PATTERNS.items()
        }
        if OUTCOME.search(doc["text"]):
            matches["count_or_cutoff"] = list(DENOMINATOR.finditer(doc["text"]))
        cues = [rule for rule, hits in matches.items() if hits]
        if not cues:
            continue
        snippets = []
        for rule in cues:
            for hit in matches[rule][:3]:
                snippet = " ".join(doc["text"][max(0, hit.start()-35):hit.end()+45].split())
                snippets.append(f"{rule}: {snippet}")
        draw = hashlib.sha256(f"{SALT}:{sid}".encode()).hexdigest()
        queue.append(dict(
            source_id=sid, thread_id=doc["thread_id"], family=identity["family"],
            source_sha=doc["sha"], kind=doc["kind"], title=thread["title"],
            prior="|".join(sorted(prior.get(identity["family"], []))),
            priority=len(cues), draw=draw, cues="|".join(cues), fragments=" || ".join(snippets)
        ))
    queue.sort(key=lambda row: (-row["priority"], row["draw"]))
    unique = {}
    for row in queue:
        unique.setdefault(row["family"], row)

    output.mkdir(parents=True, exist_ok=False)
    write(output / "review_queue.csv", [
        dict(review_order=i + 1, **row) for i, row in enumerate(list(unique.values())[:BUDGET])
    ])
    info = dict(
        articles=sum(d["kind"] == "article" for d in docs.values()),
        comments=sum(d["kind"] == "comment" for d in docs.values()),
        excluded_previous_families=len(excluded), matched_sources=len(queue),
        matched_families=len(unique), review_budget=BUDGET, salt=SALT,
        patterns={**{name: value.pattern for name, value in PATTERNS.items()},
                  "count_or_cutoff": DENOMINATOR.pattern, "outcome": OUTCOME.pattern},
        inputs={**hashes, **earlier_hashes},
    )
    (output / "frame.json").write_text(json.dumps(info, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    main(parser.parse_args().output)
