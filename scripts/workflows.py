#!/usr/bin/env python3
"""Preserve exact source text and track explicit acceptance evidence. No model or network calls."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from registry import RegistryError, atomic_json, locked, read_json
from workstation import Problem, check_private_output, no_links

STATUSES = ("passed", "failed", "blocked", "pending-local")
GROUPS = {"messages": "M", "requirements": "R", "steps": "S", "records": "E"}


def check(condition, message):
    if not condition:
        raise RegistryError(message)


def text(value):
    return isinstance(value, str) and bool(value.strip())


def subset(values, members, empty_ok=False):
    return (isinstance(values, list) and (bool(values) or empty_ok)
            and all(text(k) and k in members for k in values) and len(values) == len(set(values)))


def index(data):
    """Validate all persisted links, even if the ledger was edited outside this tool."""
    check(isinstance(data, dict) and data.get("schema_version") == 1
          and text(data.get("title")), "无效的工作流记录")
    groups = {}
    for group, prefix in GROUPS.items():
        check(isinstance(data.get(group), list), "无效的记录列表")
        groups[group] = {}
        for i, row in enumerate(data[group], 1):
            key = f"{prefix}{i}"
            check(isinstance(row, dict) and row.get("id") == key, f"{key} 编号错误")
            groups[group][key] = row
    messages = groups["messages"]
    check(messages and all(text(m.get("text")) for m in messages.values()), "消息原文不能为空")
    active = set()
    for key, item in groups["requirements"].items():
        msg, quote = item.get("message"), item.get("quote")
        check(text(msg) and msg in messages, f"{key} 的消息不存在")
        check(text(quote) and quote in messages[msg]["text"], f"{key} 的引用必须是指定消息的原样子串")
        check(text(item.get("meaning")), f"{key} 缺少含义")
        supersedes = item.get("supersedes", [])
        check(subset(supersedes, active, True), f"{key} 只能替代已有生效需求")
        check(all(int(msg[1:]) > int(groups["requirements"][old]["message"][1:])
                  for old in supersedes), f"{key} 需要更新的消息才能取代旧需求")
        active.difference_update(supersedes)
        active.add(key)

    steps = groups["steps"]
    for key, item in steps.items():
        check(text(item.get("title")) and subset(item.get("requires"), groups["requirements"]),
              f"{key} 需要标题及已有需求编号")
    for key, item in groups["records"].items():
        step = item.get("step")
        check(text(step) and step in steps and subset(item.get("requires"), steps[step]["requires"]),
              f"{key} 应关联已有步骤及其对应需求")
        check(item.get("status") in STATUSES and text(item.get("evidence")), f"{key} 缺少状态或证据")
        check(text(item.get("version")) and item["version"] in messages, f"{key} 的消息版本错误")
    return groups, active


def verify(data):
    groups, active = index(data)
    version = data["messages"][-1]["id"]
    latest = {}
    for record in data["records"]:
        for key in record["requires"]:
            latest[record["step"], key] = record

    missing, passed = [], []
    for key in groups["requirements"]:
        if key not in active:
            continue
        related = [s["id"] for s in data["steps"] if key in s["requires"]]
        if not related:
            missing.append({"requirement": key, "status": "no-step"})
        for step in related:
            record = latest.get((step, key))
            link = {"requirement": key, "step": step}
            if not record:
                missing.append(dict(link, status="missing"))
            elif record["version"] != version:
                missing.append(dict(link, status="needs-review", record=record["id"],
                                    previous_status=record["status"]))
            elif record["status"] != "passed":
                missing.append(dict(link, status=record["status"], record=record["id"]))
            else:
                passed.append(dict(link, record=record["id"]))
    unmapped = [key for key in groups["messages"]
                if not any(r["message"] == key for r in data["requirements"])]
    complete = bool(active) and not missing and not unmapped
    return {"status": "complete" if complete else "incomplete", "complete": complete,
            "version": version, "active": [k for k in groups["requirements"] if k in active],
            "unmapped_messages": unmapped, "passed": passed, "unresolved": missing}


def append(data, group, **kwargs):
    item = dict(id=GROUPS[group] + str(len(data[group]) + 1), **kwargs)
    data[group].append(item)
    index(data)
    return item["id"]


def update(data, args):
    if args.action in ("init", "amend"):
        return append(data, "messages", text=args.text)
    groups, active = index(data)
    if args.action == "requirement":
        return append(data, "requirements", message=args.message, quote=args.quote, meaning=args.meaning,
                      supersedes=args.supersedes)
    if args.action == "step":
        check(subset(args.requires, active), "步骤只能关联生效需求，且编号不能重复")
        return append(data, "steps", title=args.title, requires=args.requires)
    step = groups["steps"].get(args.step)
    check(step is not None, "步骤编号不存在")
    required = args.requires or [k for k in step["requires"] if k in active]
    check(subset(required, active), "记录只能关联生效需求，且编号不能重复")
    return append(data, "records", step=args.step, requires=required, status=args.status,
                  evidence=args.evidence, version=data["messages"][-1]["id"])


def parser():
    p = argparse.ArgumentParser(description="保留原话、需求、执行步骤和验收证据")
    p.add_argument("--file", required=True, type=Path, help="本地工作流记录 JSON 路径")
    sub = p.add_subparsers(dest="action", required=True)
    start = sub.add_parser("init")
    start.add_argument("--text", required=True)
    start.add_argument("--title", required=True)
    sub.add_parser("amend").add_argument("--text", required=True)
    req = sub.add_parser("requirement")
    req.add_argument("--message", required=True)
    req.add_argument("--quote", required=True)
    req.add_argument("--meaning", required=True)
    req.add_argument("--supersedes", nargs="+", default=[])
    step = sub.add_parser("step")
    step.add_argument("--title", required=True)
    step.add_argument("--requires", nargs="+", required=True)
    record = sub.add_parser("record")
    record.add_argument("--step", required=True)
    record.add_argument("--status", choices=STATUSES, required=True)
    record.add_argument("--evidence", required=True)
    record.add_argument("--requires", nargs="+")
    sub.add_parser("verify")
    return p


def main(argv=None):
    args = parser().parse_args(argv)
    path = args.file.expanduser().absolute()
    try:
        no_links(path)
        if args.action == "verify":
            report = verify(read_json(path))
            print(json.dumps(report, ensure_ascii=False))
            return 0 if report["complete"] else 1
        check_private_output(path)
        with locked(path):
            if args.action == "init":
                check(not path.exists(), "指定文件已经存在，不能重复初始化")
                data = {"schema_version": 1, "title": args.title, **{k: [] for k in GROUPS}}
            else:
                data = read_json(path)
            key = update(data, args)
            atomic_json(path, data)
        response = {"id": key, "version": data["messages"][-1]["id"], "status": "saved"}
        print(json.dumps(response, ensure_ascii=False))
        return 0
    except (Problem, RegistryError, OSError) as exc:
        reason = str(exc) if isinstance(exc, (Problem, RegistryError)) else type(exc).__name__
        print(json.dumps({"status": "error", "error": reason}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
