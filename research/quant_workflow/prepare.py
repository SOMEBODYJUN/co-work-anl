"""Prepare complete source threads for independent quantitative study. No model calls."""
import argparse
from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "A_rolling"))
import knowledge


def select_sources(conn, ids):
    claims, threads = [], set()
    for cid in dict.fromkeys(ids):
        claim = knowledge.head(conn, "claims", cid)
        if not claim:
            raise ValueError(f"找不到现行观点 {cid}")
        ref = f"{claim['report_id']}@{claim['report_version']}"
        trace = knowledge.trace(conn, ref)
        blocks = trace["original_blocks"]
        if not blocks:
            raise ValueError(f"{cid} 的报告 {ref} 没有可追溯的原文块")
        threads.update(b["thread"] for b in blocks)
        claims.append({"id": cid, "version": claim["version"], "report": ref,
                       "dependencies": trace["dependencies_including_root"], "blocks": blocks})
    return claims, sorted(threads)


def read_thread(conn, tid):
    parts = knowledge.get_thread(conn, tid)
    for part in parts:
        source = part["source"]
        for field in ("title", "text"):
            reconstructed = "".join(b["text"] for b in part["blocks"] if b["field"] == field)
            if reconstructed != source[field]:
                raise ValueError(f"{source['source_id']} 的 {field} 未能完整还原")
    text = knowledge.thread_markdown(tid, parts)
    sources = [p["source"]["source_id"] for p in parts]
    comments = sum(p["source"]["kind"] == "comment" for p in parts)
    return text, sources, comments


def prepare(db, ids, topic, out):
    if out.exists():
        raise FileExistsError(f"请保留已有材料，另选新目录 {out}")
    with closing(knowledge.connect(db, write=False)) as conn:
        conn.execute("BEGIN")
        claims, tids = select_sources(conn, ids)
        manifest = {"topic": topic, "last_round": knowledge.latest(conn),
                    "claims": claims, "threads": []}
        index = [f"# {topic}", "", "按所选观点的报告及其引用回溯原件。同一串只列一次，串数不代表独立人数。", ""]
        out.mkdir(parents=True)
        (out / "threads").mkdir()
        for number, tid in enumerate(tids, 1):
            text, sources, comments = read_thread(conn, tid)
            path = f"threads/{number:04d}.md"
            data = text.encode("utf-8")
            (out / path).write_bytes(data)
            manifest["threads"].append({"thread": tid, "file": path, "sources": sources,
                                        "comments": comments, "sha256": hashlib.sha256(data).hexdigest()})
            index.append(f"- [{tid}]({path}) · {comments} 条评论 · {len(text)} 字")
    reader = out / "INDEX.md"
    reader.write_text("\n".join(index) + "\n", encoding="utf-8")
    knowledge.save(out / "manifest.json", manifest)
    return {"read_now": str(reader.resolve()), "claims": len(claims), "threads": len(tids),
            "comments": sum(t["comments"] for t in manifest["threads"])}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True, help="只读 A 数据库")
    parser.add_argument("--claims", nargs="+", required=True, metavar="ID", help="当前观点 ID")
    parser.add_argument("--topic", default="正向信号或导师承诺如何成为可用备选，并改变后续选择？")
    parser.add_argument("--out", type=Path, required=True, help="新材料目录")
    args = parser.parse_args()
    try:
        result = prepare(args.db, args.claims, args.topic, args.out)
    except (ValueError, OSError, sqlite3.Error, KeyError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
