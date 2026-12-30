#!/usr/bin/env python3
"""Load methods at session start; refresh only knowledge and state periodically."""
import argparse
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import knowledge

METHODS = (
    Path("research/A_rolling/prompts/main_orchestrator.md"),
    Path("research/A_rolling/context/RESEARCH_GUIDE.md"),
    Path("research/A_rolling/prompts/common.md"),
    Path("research/knowledge_transfer/06_现实推断操作.md"),
    Path("research/knowledge_transfer/07_Claim判断传承.md"),
)
CANONICAL = METHODS  # Compatibility for offline provenance tooling.


def digest(path):
    data = path.read_bytes()
    return {"path": str(path.relative_to(ROOT)), "bytes": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def pending_runs(db, base):
    result = []
    for p in sorted((db.parent / "rounds").glob("*/input.json")):
        try:
            value = knowledge.load(p)
        except (OSError, ValueError):
            continue
        if value.get("base") == base and value.get("seq") == base + 1:
            result.append(str(p.parent))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", required=True, type=Path)
    parser.add_argument("--out", type=Path)
    parser.add_argument("--mode", choices=("startup", "periodic", "resume"))
    parser.add_argument("--reason", default="startup", help="Compatibility label; prefer --mode")
    parser.add_argument("--since", type=int, help="Show revisions after this committed round")
    args = parser.parse_args()
    mode = args.mode or ("periodic" if args.reason in {"periodic", "periodic_10_article_refresh"} else
                        "resume" if args.reason == "resume" else "startup")
    db = (args.db if args.db.is_absolute() else ROOT / args.db).resolve()
    with knowledge.connect(db) as c:
        status = knowledge.status(c)
        latest = status["last_round"]
        since = args.since if args.since is not None else max(-1, latest - 10)
        claims = knowledge.records(c, "SELECT id,version,title,report_id,report_version FROM current_claims ORDER BY id")
        categories = knowledge.category_index(c)
        recent = knowledge.records(c, "SELECT seq,kind,thread,changes FROM rounds WHERE seq>? ORDER BY seq", (since,))
        for row in recent:
            changes = json.loads(row.pop("changes"))
            row["changes"] = {key: changes.get(key, []) for key in ("categories", "claims", "reports", "semantic_records", "observations")}
    now = dt.datetime.now(dt.timezone.utc)
    out = args.out or db.parent / "refreshes" / f"K{latest:06d}_{now:%Y%m%dT%H%M%S%fZ}_{mode}.json"
    out = out if out.is_absolute() else ROOT / out
    reader = out.with_suffix(".md")
    metadata = {"schema": 3, "mode": mode, "reason": args.reason, "last_round": latest,
                "production_db": str(db), "status": status, "since": since,
                "pending_runs": pending_runs(db, latest), "current_index": claims,
                "current_categories": categories, "revisions": recent,
                "canonical_files": [digest(ROOT / p) for p in METHODS],
                "full_method_included": mode != "periodic", "assembled_at_utc": now.isoformat()}
    coverage = status["coverage"]
    lines = ["# Main当前工作", f"模式：{mode}；数据库：{db}",
             f"已提交K{latest}；新篇剩余{coverage['remaining_articles']}，复读剩余{coverage['remaining_revisits']}。",
             "未完成目录：" + ("、".join(metadata["pending_runs"]) or "无；按实际队列准备下一项。"),
             "## 此后知识变化"]
    for row in recent:
        changes = row["changes"]
        parts = []
        for key, value in changes.items():
            if value:
                parts.append(key + "=" + json.dumps(value, ensure_ascii=False, separators=(",", ":")))
        lines.append(f"- K{row['seq']} {row['kind']}：" + ("；".join(parts) or "无知识对象变动"))
    lines.extend(["## 现行观点路由", "| ID | 版本 | 题目 | 报告 |", "|---|---:|---|---|"])
    for x in claims:
        title = x["title"].replace("|", "／").replace("\n", " ")
        lines.append(f"| {x['id']} | {x['version']} | {title} | {x['report_id']}@{x['report_version']} |")
    lines.extend(["## 分类路由", *[f"- {x['id']}：{x.get('name','')}" for x in categories]])
    if mode != "periodic":
        for path in METHODS:
            lines.extend(["# " + path.name, (ROOT / path).read_text(encoding="utf-8")])
    else:
        lines.append("本次只更新知识与进度；现行方法继承自当前会话，重建会话时使用startup或resume。")
    out.parent.mkdir(parents=True, exist_ok=True)
    reader.write_text("\n\n".join(lines) + "\n", encoding="utf-8")
    metadata["reader"] = str(reader)
    metadata["reader_sha256"] = hashlib.sha256(reader.read_bytes()).hexdigest()
    knowledge.save(out, metadata)
    print(json.dumps({"out": str(out), "read_now": str(reader), "mode": mode,
                      "last_round": latest, "completed_articles": status["completed_articles"]}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
