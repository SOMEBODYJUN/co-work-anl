"""核验冻结的 K280 基库、历史决定与数据来源。全程只读。"""
import argparse
import hashlib
import json
from pathlib import Path
import sqlite3


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def inspect_archive(db, state):
    """库内已提交版本优先。K143 的存档与目录差异见 RECOVERY.md。"""
    rows = db.execute("SELECT seq,input,artifacts,changes,digest FROM rounds ORDER BY seq")
    empty, missing_first, missing_review = [], [], []
    count = 0
    for seq, prepared, saved, receipt, digest in rows:
        check(seq == count, f"K{count} 缺失")
        count += 1
        value = {"input": json.loads(prepared), "artifacts": json.loads(saved)}
        raw = json.dumps(value, sort_keys=True, ensure_ascii=False).encode()
        check(hashlib.sha256(raw).hexdigest() == digest, f"K{seq} 归档校验失败")
        if seq < 135:
            continue
        run = state / "rounds" / f"K{seq:06d}"
        check(load(run / "input.json") == value["input"], f"K{seq} 输入不符")
        check(load(run / "receipt.json") == json.loads(receipt), f"K{seq} 收据不符")
        for name, body in value["artifacts"].items():
            path = (run / name).resolve()
            check(path.is_relative_to(run.resolve()), f"K{seq} 归档越出轮目录")
            if seq == 143 and name == "decision.json":
                body = body.replace('  "phase": "formal",\n', '', 1)
            check(path.read_text(encoding="utf-8") == body, f"K{seq} {name} 内容不符")
        prefix = load(run / "research.checkpoint.json")["prefix_bytes"]
        research = (run / "research.md").read_bytes()[prefix:].strip()
        if research == b"<!-- research-complete -->":
            empty.append(seq)
        if not (run / "research.first.md").is_file():
            missing_first.append(seq)
        if not (run / "review.first.md").is_file():
            missing_review.append(seq)
    check(count == 281, "基库应当止于 K280")
    check(empty == [268, 269, 271, 272, 273, 274, 275, 276, 279], "历史占位稿范围变化")
    return {"rounds": count, "checkpoint_only": empty,
            "absent_research_first": len(missing_first), "absent_review_first": len(missing_review)}


def inspect_sources(db, repo):
    result = {}
    for kind in ("article", "comment"):
        source = repo / "data/sources" / (kind + "s.jsonl")
        rows = db.execute("SELECT id,raw FROM sources WHERE kind=? ORDER BY ordinal", (kind,))
        count = 0
        with source.open("rb") as file:
            for line in file:
                if not line.strip():
                    continue
                row = next(rows, None)
                count += 1
                check(row and json.loads(row[1]) == json.loads(line), f"{source.name} 第 {count} 条不符")
                fields = {"title": [], "text": []}
                for field, text in db.execute(
                    "SELECT field,text FROM blocks WHERE source=? ORDER BY ordinal", (row[0],)
                ):
                    fields[field].append(text)
                for field, chunks in fields.items():
                    check("".join(chunks) == json.loads(row[1])[field], f"{row[0]} {field} 未能还原")
        check(next(rows, None) is None, f"{source.name} 缺少数据")
        result[kind] = count
    return result


def verify(root):
    provenance = load(root / "SOURCE.json")
    path = root / provenance["baseline_db"]
    for name, digest in provenance["method_files"].items():
        check(hashlib.sha256((root / "rolling" / name).read_bytes()).hexdigest() == digest, name)
    db = sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)
    try:
        db.execute("BEGIN")
        check(db.execute("PRAGMA integrity_check").fetchall() == [("ok",)], "SQLite 完整性检查失败")
        check(not db.execute("PRAGMA foreign_key_check").fetchall(), "SQLite 外键检查失败")
        return {**inspect_archive(db, path.parent), **inspect_sources(db, root.parent)}
    finally:
        db.close()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    print(json.dumps(verify(parser.parse_args().root.resolve()), ensure_ascii=False, indent=2))
