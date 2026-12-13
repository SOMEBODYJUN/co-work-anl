"""Verify the six held-out exact school-program-stage matches in the broader scope."""
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

import pandas as pd

NEEDLES = {
    "M01-A-v0.2:XH-202B7AFE17:A004": ("夏令营情况：", "武大-湖北国家应用数学中心-数据科学-优营"),
    "M01-A-v0.2:XH-202B7AFE17:A029": ("预推免情况：", "武大-湖北国家应用数学中心-数据科学"),
    "M01-A-v0.2:ZH-2515DC369B:A018": ("武汉大学湖北应用数学中心-数据科学", "主包夏令营没有入，但是预推免入了"),
    "M01-A-v0.2:ZH-2515DC369B:A019": ("武汉大学湖北应用数学中心-数据科学", "主包夏令营没有入，但是预推免入了"),
    "V8:E0038": ("笔试环节", "考试内容只有数学分析和高等代数题目"),
    "V8:E0039": ("第一天", "在南方科技大学数学系参加夏令营"),
}


def check(db_path, out):
    data = pd.read_csv(out / "activity_heldout.csv")
    matched = data[data.n_program_stage.gt(0)]
    if set(matched.application_id) != set(NEEDLES):
        raise ValueError("source review coverage changed")
    records = []
    with sqlite3.connect(db_path.resolve().as_uri() + "?mode=ro&immutable=1", uri=True) as db:
        for row in matched.itertuples():
            sid, = json.loads(row.source_docs)
            title, year, sha, body = db.execute(
                "SELECT title,year,sha,text FROM source_documents WHERE source_id=?", (sid,)).fetchone()
            start, needle = NEEDLES[row.application_id]
            i = body.index(start)
            j = body.index(needle, i)
            records.append([row.application_id, sid, title, year, sha, hashlib.sha256(body.encode()).hexdigest(),
                            i, start, j, j+len(needle), needle, row.include, row.y])
    pd.DataFrame(records, columns=["application_id","source_id","title","doc_year","db_sha",
                                  "body_utf8_sha256","anchor_start","anchor","start","end","quote",
                                  "include_admission","entry"]).to_csv(out / "source_checks.csv", index=False)
    (out / "database.sha256").write_text(hashlib.sha256(db_path.read_bytes()).hexdigest() + "  " + db_path.name + "\n")


if __name__ == "__main__":
    check(Path(sys.argv[1]), Path(sys.argv[2]))
