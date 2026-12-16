"""Reproduce this targeted body-text query using the frozen prior-source exclusion."""
import csv
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
QUESTION = re.compile(r"(?:问了|追问|提问|问到|问我)[^。；！？]{0,20}?(?:项目|实现|分工|论文|怎么做|做的|模型)")
SELECTED = {"ZH-1FB52A56B3", "ZH-1339832528", "ZH-4FFB2EF183"}

prior = set((HERE / "prior_ids.txt").read_text().splitlines())
assert not prior & SELECTED
candidates = []
with (ROOT / "data/sources/articles.jsonl").open(encoding="utf-8") as stream:
    for line in stream:
        doc = json.loads(line)
        sid = doc["source_id"]
        if sid not in prior and "面试" in doc["text"] and (hit := QUESTION.search(doc["text"])):
            candidates.append((sid, doc["sha"], len(doc["text"]), hit.start(), hit.end(),
                               hit.group(), int(sid in SELECTED)))
assert SELECTED <= {record[0] for record in candidates}
writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow(("source", "sha", "body_chars", "start", "end", "match", "selected"))
writer.writerows(sorted(candidates))
