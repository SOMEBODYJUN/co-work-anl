"""Surface time conflicts between potentially formal assessments without assigning outcomes."""
import argparse
import csv
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "joint_followup/options"))
from retrieve import corpus

TOPIC = re.compile(r"保研|推免|预推|夏令营|入营|九推")
ASSESSMENT = re.compile(r"考核|机试|笔试|面试|复试|线下|参营")
CONFLICT = re.compile(
    r"撞(?:了|车|期|上|时间)|(?:时间|面试|笔试|机试|考核).{0,5}冲突|"
    r"同一(?:时间|时段|天)|两边.{0,6}冲突|行程.{0,4}冲突|调(?:换|整).{0,6}(?:时间|顺序|场次)|"
    r"改(?:签|期|时间|场次)|赶不[及上]"
)
LEAD = re.compile(r'撞|冲突|赶场|同时|改期|调序|跨城|抢票|请假')
ACTION = re.compile(r"放弃|没去|未去|不去|参加|进了|飞|赶|改|退|没参加|请假")

def screen(out):
    docs, ids, fingerprints, prior = corpus()
    fields = ("source_id", "family", "thread_id", "kind", "prior_b", "hits",
              "first", "lane", "title", "context", "source_sha")
    with (out / "candidates.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        for key, doc in sorted(docs.items()):
            text = doc["text"]
            thread = docs[doc["thread_id"]]
            if not any(TOPIC.search(block) for block in (text, thread["title"], thread["text"])):
                continue
            matches = []
            for hit in CONFLICT.finditer(text):
                context = text[max(0, hit.start() - 65):hit.end() + 65]
                if ASSESSMENT.search(context) and ACTION.search(context):
                    matches.append((hit.start(), " ".join(context.split())))
            lane = "narrow"
            if not matches:
                lane = "additional"
                for hit in LEAD.finditer(text):
                    context = text[max(0, hit.start() - 40):hit.end() + 45]
                    if ASSESSMENT.search(context) and re.search(r"放弃|没去|未去|不去|迟到|赶完|退营|请假", context):
                        matches.append((hit.start(), " ".join(context.split())))
            if not matches:
                continue
            family = ids[key]["family"]
            writer.writerow(dict(source_id=key, family=family, kind=doc["kind"],
                                 thread_id=doc["thread_id"], prior_b=int(family in prior),
                                 hits=len(matches), first=matches[0][0], lane=lane, title=thread["title"],
                                 context=" || ".join(q for _, q in matches[:4]), source_sha=doc["sha"]))
    (out / "frame.json").write_text(json.dumps(dict(documents=len(docs), fingerprints=fingerprints),
                                                ensure_ascii=False, indent=2) + "\n")

if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("output", type=Path)
    output = cli.parse_args().output
    output.mkdir(parents=True, exist_ok=True)
    screen(output)
