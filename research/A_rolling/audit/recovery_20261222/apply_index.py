"""Replay versioned editorial annotations on the K134 snapshot. Never change original decisions."""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import knowledge as k


def apply(db):
    data = k.load(Path(__file__).with_name("editorial_index.json"))
    with k.connect(db, True) as c:
        c.execute("BEGIN IMMEDIATE")
        if k.latest(c) != data["reading_plan"]["after"]:
            raise ValueError("This one-time index is tied to the K134 snapshot")
        for key, annotation in data["semantic_annotations"].items():
            seq, rid = key.split(":", 1)
            k.semantic_detail(c, rid, int(seq))
            links = k.semantic_references(c, int(seq), "", {"categories": annotation["categories"]}, {})
            k.write_semantic_links(c, int(seq), rid, links)
            for category in annotation["categories"]:
                hits=k.find(c, "", "semantic", category, limit=500)
                if not any(row["seq"]==int(seq) and row["record_id"]==rid for row in hits):
                    raise ValueError(f"Unresolved index {key}: {category}")
        for claim in data["reading_questions"]:
            k.version(c, "claims", claim)
        for key, value in data.items():
            c.execute("INSERT OR REPLACE INTO meta VALUES(?,?)", (key, json.dumps(value, ensure_ascii=False)))
        print(k.dump(k.status(c)))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--db", required=True)
    apply(parser.parse_args().db)
