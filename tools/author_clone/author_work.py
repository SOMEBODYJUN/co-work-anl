"""Coordinate Work workers and durable batches for the author simulation."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shlex
import shutil
import sys
from tempfile import TemporaryDirectory
import uuid

from author_delivery import (accept_delivery, check_batch, check_run_batches, file_sha,
                             open_bundle, read, seal_batch, within)
from native_genagents import HERE, prepare, run_lock, write_json, worker_receipts


MODELS = {"test": {"model": "gpt-6-sol", "reasoning_effort": "high"},
          "formal": {"model": "gpt-6-astra", "reasoning_effort": "max"}}


def initialize(args):
    run = Path(args.run).resolve()
    with run_lock(run):
        plan_path = run / "run.json"
        if plan_path.exists():
            raise ValueError("Use next to resume this run")
        manifest = prepare(args.archive, run / "input", args.batch_chars, args.unit_chars)
        plan = {
            "run_id": uuid.uuid4().hex, "mode": args.mode, "worker_config": MODELS[args.mode],
            "archive_sha256": manifest["archive_sha256"],
            "batch_chars": args.batch_chars, "unit_chars": args.unit_chars,
            "articles": [{k: item[k] for k in ("id", "filename", "sha256", "unit_count")}
                         for item in manifest["articles"]],
            "batches": {f"batch-{i:04}": ids for i, ids in enumerate(manifest["batches"], 1)},
        }
        if args.restore_plan:
            saved = read(args.restore_plan)
            plan["run_id"] = saved["run_id"]
            if plan != saved:
                raise ValueError("The original archive and plan parameters are required for recovery")
        check_run_batches(plan)
        write_json(plan_path, plan)
    return {"plan": str(plan_path), "article_count": len(plan["articles"]), "batches": len(plan["batches"])}


def job_dir(run, name):
    return run / "profile" if name == "profile" else within(run / "batches", name)


def task(run, plan, name, encoder, budget):
    root = job_dir(run, name)
    mode, config = plan["mode"], plan["worker_config"]
    worker = root / "worker.json"
    code = [sys.executable, str(HERE / "native_genagents.py")]
    if name == "profile":
        code += ["join-and-answer", "--run", str(run)]
    else:
        code += ["run-batch", "--manifest", str(run / "input/manifest.json"),
                 "--ids", ",".join(plan["batches"][name])]
    code += ["--output", str(root), "--model", config["model"], "--mode", mode,
             "--agent-receipt", str(worker), "--prompt-char-budget", str(budget)]
    if encoder:
        code += ["--bge-model-dir", str(Path(encoder).resolve())]
    runtime = HERE.parent.parent / ".runtime/author-clone"
    command = (f"PYTHONPATH={shlex.quote(str(runtime))} " if runtime.is_dir() else "") + shlex.join(code)
    package = root / f"{name}.zip"
    delivery = root / "delivery.json"
    if delivery.exists() and package.exists():
        # Verify the package when accepting, restoring or merging, not at
        # every dispatch across all already completed batches.
        return None
    if delivery.exists():
        stage = "recover_delivered_package"
    elif package.exists():
        stage = "deliver"
    elif (root / "execution.json").exists() and name != "profile":
        stage = "seal"
    elif worker.exists():
        stage = "resume_worker"
    else:
        stage = "spawn_worker"
    worker_info = (
        "执行 command，并循环处理输出中 waiting_for/retry_request 所指的 JSON。完整读取 native_prompt "
        "和 user_fidelity_instruction。由你实际生成响应，按请求格式返回，不能用规则编造。"
        "写入同名 .response.json，字段为 request_id、model、agent_id、text，"
        "text 是你生成的 JSON 对象序列化后的字符串。原子替换响应文件，遇到重试按错误修正。"
        "当前批次的两项反思均完成才结束，向主代理报告完成或实际阻塞。"
    )
    next_step = {
        "spawn_worker": f"Use Work spawn_agent with spawn_config, then author bind {name} with the actual agent identity.",
        "resume_worker": f"Continue the existing worker; if it stopped, spawn a replacement and author bind {name} --replace.",
        "seal": f"Run author seal {name}, then deliver the verified ZIP.",
        "deliver": f"Upload or copy the exact package, then run author accept {name} with its actual receipt.",
        "recover_delivered_package": f"Restore the exact package referenced by {delivery}.",
    }
    return {"next": stage, "job": name, "directory": str(root), "archive_sha256": plan["archive_sha256"],
            "spawn_config": config, "worker_receipt": str(worker),
            "article_ids": plan["batches"].get(name, []), "command": command, "package": str(package),
            "worker_instruction": worker_info, "action": next_step[stage]}


def next_task(run, plan, encoder, budget):
    for name in (*plan["batches"], "profile"):
        step = task(run, plan, name, encoder, budget)
        if step is not None:
            return step
    return {"next": "answer_or_evaluate", "profile": str(run / "profile/profile.zip"),
            "delivery": read(run / "profile/delivery.json")}


def bind(run, plan, args):
    current = next_task(run, plan, args.encoder, args.prompt_char_budget)
    if current.get("job") != args.job or current["next"] not in ("spawn_worker", "resume_worker"):
        raise ValueError("Bind the job selected by the run ledger")
    root = job_dir(run, args.job)
    with run_lock(root):
        if (root / "execution.json").exists() or (root / "delivery.json").exists() or (root / f"{args.job}.zip").exists():
            raise ValueError("This job finished; seal or deliver it")
        worker = root / "worker.json"
        assignments = read(worker)["assignments"] if worker.exists() else []
        if assignments and not args.replace:
            raise ValueError("An assignment already exists; use --replace after it has stopped")
        for name in (*plan["batches"], "profile"):
            other = job_dir(run, name) / "worker.json"
            if other.exists() and any(row["agent_id"] == args.agent_id for row in read(other)["assignments"]):
                raise ValueError("Each job needs a fresh Work agent")
        record = read(args.host_result)
        actual = record.get("agent_id") or record.get("path") or record.get("task_name")
        if actual != args.agent_id:
            raise ValueError("The supplied host result does not identify the assigned Work agent")
        config = plan["worker_config"]
        if (args.model, args.reasoning_effort) != (config["model"], config["reasoning_effort"]):
            raise ValueError("Work agent was dispatched with a different configuration")
        assignments.append(dict(config, agent_id=args.agent_id,
                                source="host_spawn_agent_result", run_id=f"{plan['run_id']}/{args.job}",
                                spawn_result_sha256=file_sha(args.host_result)))
        write_json(worker, {"assignments": assignments})
        worker_receipts(worker, config["model"], plan["mode"])
    return task(run, plan, args.job, args.encoder, args.prompt_char_budget)


def import_delivered(run, plan, args):
    if args.job == "profile":
        raise ValueError("Use restore-profile for an already delivered profile")
    root = job_dir(run, args.job)
    rows = {a["id"]: a for a in plan["articles"]}
    with run_lock(root), TemporaryDirectory(dir=root) as temp:
        manifest, state = open_bundle(args.package, temp)
        articles = [rows[i] for i in plan["batches"][args.job]]
        if (manifest["kind"] != "batch" or manifest["batch"] != args.job
                or manifest["run_id"] != plan["run_id"] or manifest["archive_sha256"] != plan["archive_sha256"]
                or manifest["articles"] != articles):
            raise ValueError("Recovered batch does not match the original run")
        check_batch(state, manifest["completion"], articles, mode=plan["mode"])
        sha = file_sha(args.package)
        prior = root / "delivery.json"
        if prior.exists() and read(prior)["package_sha256"] != sha:
            raise ValueError("Recovered package differs from recorded delivery")
        package = root / f"{args.job}.zip"
        if package.exists():
            if file_sha(package) != sha:
                raise ValueError("Job already has a different sealed package")
        elif Path(args.package).resolve() != package.resolve():
            staging = root / f"{args.job}.part"
            shutil.copyfile(args.package, staging)
            staging.rename(package)
        result = accept_delivery(package, prior, received=args.received, provider_receipt=args.provider_receipt)
        worker = root / "worker.json"
        assignments = {"assignments": manifest["completion"]["worker_assignments"]}
        if worker.exists() and read(worker) != assignments:
            raise ValueError("Recovered batch has different worker assignments")
        write_json(worker, assignments)
        return result


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", required=True, help="Folder for a single test or formal author run")
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("init")
    a.add_argument("--archive", required=True)
    a.add_argument("--mode", choices=MODELS, default="formal")
    a.add_argument("--batch-chars", type=int, default=60000)
    a.add_argument("--unit-chars", type=int, default=800)
    a.add_argument("--restore-plan")
    for command in ("next", "bind"):
        a = sub.add_parser(command)
        local_encoder = HERE.parent.parent / ".runtime/bge-small-zh"
        a.add_argument("--encoder", default=str(local_encoder) if local_encoder.is_dir() else None)
        a.add_argument("--prompt-char-budget", type=int, default=150000)
        if command == "bind":
            a.add_argument("job")
            a.add_argument("--agent-id", required=True)
            a.add_argument("--model", required=True)
            a.add_argument("--reasoning-effort", required=True)
            a.add_argument("--host-result", required=True)
            a.add_argument("--replace", action="store_true")
    a = sub.add_parser("seal")
    a.add_argument("job")
    for command in ("accept", "recover"):
        a = sub.add_parser(command)
        a.add_argument("job")
        receipt = a.add_mutually_exclusive_group(required=True)
        receipt.add_argument("--received")
        receipt.add_argument("--provider-receipt")
        if command == "recover":
            a.add_argument("--package", required=True)
    a = sub.add_parser("restore-profile")
    a.add_argument("--package", required=True)
    a.add_argument("--output", required=True)
    args = p.parse_args(argv)
    run = Path(args.run).resolve()
    if args.command == "init":
        result = initialize(args)
    elif args.command == "restore-profile":
        from persona_product import restore_profile
        result = restore_profile(args.package, args.output)
    else:
        plan = read(run / "run.json")
        check_run_batches(plan)
        if hasattr(args, "job") and args.job not in (*plan["batches"], "profile"):
            p.error("Unknown scheduled job")
        if args.command == "next":
            result = next_task(run, plan, args.encoder, args.prompt_char_budget)
        else:
            with run_lock(run):
                if args.command == "bind":
                    result = bind(run, plan, args)
                elif args.command == "seal":
                    with run_lock(job_dir(run, args.job)):
                        package = seal_batch(run, args.job)
                    result = {"package": str(package), "package_sha256": file_sha(package)}
                elif args.command == "recover":
                    result = import_delivered(run, plan, args)
                else:
                    root = job_dir(run, args.job)
                    with run_lock(root):
                        result = accept_delivery(root / f"{args.job}.zip", root / "delivery.json",
                                                 received=args.received, provider_receipt=args.provider_receipt)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
