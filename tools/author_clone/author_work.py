"""Coordinate Work workers, visible delivery and recovery."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shlex
import shutil
import sys
from tempfile import TemporaryDirectory
import uuid

from author_delivery import (accept_delivery, batch_notes, check_run_batches, file_sha,
                             read, recorded_delivery, seal_batch, upload_record, valid_upload,
                             verify_batch_bundle, verify_profile_bundle, within)
from native_genagents import HERE, prepare, run_lock, runtime_source_versions, write_json, worker_receipts
from state_store import MANIFEST

MODELS = {"test": {"model": "gpt-6-sol", "reasoning_effort": "high"},
          "formal": {"model": "gpt-6-astra", "reasoning_effort": "max"}}
RUNTIME = HERE.parent.parent / ".runtime"
WORKER_INSTRUCTION = (
    "先启动 command。对每个 waiting_for 或 retry_request，读取 JSON 中完整的 native_prompt 和 "
    "user_fidelity_instruction。长请求按字符偏移连续分段读，逐段确认输出未截断，读到末尾再作答。"
    "响应格式以 user_fidelity_instruction 为准。由实际工作者完成本次请求，"
    "把模型生成的 JSON 对象序列化成 text 字符串，与 request_id、model、agent_id 一起原子写入"
    "相同编号的 .response.json。程序接受一项就立即保存。遇到格式错误按返回提示重写。"
    "持续处理到命令退出，向主控说明实际结果。"
)


def initialize(args):
    run = Path(args.run).resolve()
    with run_lock(run):
        plan_path = run / "run.json"
        if plan_path.exists():
            raise ValueError("Use next to resume this run")
        if args.restore_plan:
            saved = read(args.restore_plan)
            if file_sha(args.archive) != saved["archive_sha256"]:
                raise ValueError("Restoration requires the original article ZIP")
            args.mode = saved["mode"]
            args.batch_chars = saved["batch_chars"]
            args.unit_chars = saved["unit_chars"]
        manifest = prepare(args.archive, run / "input", args.batch_chars, args.unit_chars)
        plan = {
            "run_id": saved["run_id"] if args.restore_plan else uuid.uuid4().hex,
            "mode": args.mode, "worker_config": MODELS[args.mode],
            "archive_sha256": manifest["archive_sha256"],
            "batch_chars": args.batch_chars, "unit_chars": args.unit_chars,
            "articles": [{k: item[k] for k in ("id", "filename", "sha256", "unit_count")}
                         for item in manifest["articles"]],
            "batches": {f"batch-{i:04}": ids for i, ids in enumerate(manifest["batches"], 1)},
        }
        if args.restore_plan and plan != saved:
            raise ValueError("Restored input does not reproduce the original run plan")
        check_run_batches(plan)
        write_json(plan_path, plan)
    return {"plan": str(plan_path), "article_count": len(plan["articles"]), "batches": len(plan["batches"])}


def job_dir(run, name):
    return run / "profile" if name == "profile" else within(run / "batches", name)


def runtime_command(script, *args):
    code = shlex.join([sys.executable, str(HERE / script), *map(str, args)])
    dependencies = RUNTIME / "author-clone"
    return f"PYTHONPATH={shlex.quote(str(dependencies))} {code}" if dependencies.is_dir() else code


def task(run, plan, name, encoder, budget):
    root = job_dir(run, name)
    mode, config = plan["mode"], plan["worker_config"]
    worker = root / "worker.json"
    package = root / f"{name}.zip"
    delivery_path = root / "delivery.json"
    published = recorded_delivery(package, delivery_path, mode)
    known_delivery = published or recorded_delivery(package, delivery_path, mode, verify_bytes=False)
    if published and package.is_file():
        return None
    args = (["join-and-answer", "--run", str(run)] if name == "profile" else [
        "run-batch", "--manifest", str(run / "input/manifest.json"),
        "--ids", ",".join(plan["batches"][name])])
    args += ["--output", str(root), "--model", config["model"], "--mode", mode,
             "--agent-receipt", str(worker), "--prompt-char-budget", str(budget)]
    if encoder:
        args += ["--bge-model-dir", str(Path(encoder).resolve())]
    ids = plan["batches"].get(name, [row["id"] for row in plan["articles"]])
    article_range = f"{ids[0]}–{ids[-1]}"
    saved_upload = valid_upload(package, root / "upload.json", verify_bytes=False)
    upload = valid_upload(package, root / "upload.json") if package.is_file() and saved_upload else None
    if known_delivery or (saved_upload and not upload):
        stage = "recover_delivered_package"
        upload = known_delivery["delivery"] if known_delivery else saved_upload
        if "package_sha256" not in upload:
            upload = upload | {"package_sha256": known_delivery["package_sha256"]}
    elif package.is_file():
        stage = "announce" if upload else "deliver"
    elif (root / "execution.json").is_file() and name != "profile":
        stage, upload = "seal", None
    elif worker.is_file():
        binding = root / "requests/binding.json"
        if binding.is_file():
            original = read(binding)["source_versions"]
        else:
            store = root / "private/state_store"
            pointer = store / "CURRENT"
            original = None
            if pointer.is_file():
                snapshot = within(store / "versions", pointer.read_text(encoding="ascii").strip())
                original = read(snapshot / MANIFEST)["identity"]["source_versions"]
        stage = "resume_legacy_worker" if original is not None and original != runtime_source_versions() else "resume_worker"
        upload = None
    else:
        stage, upload = "spawn_worker", None
    actions = {
        "spawn_worker": "按 spawn_config 新建工作者，保存真实派工结果，再执行 bind。",
        "resume_worker": "接回现有工作者。已停止时新派工作者并 bind --replace。",
        "resume_legacy_worker": "此批断点由旧版写入。接回原工作者；如需替换，bind --replace 后执行原包的工作者命令。",
        "seal": "执行 seal，将已保存的本批结果封存为 ZIP。",
        "deliver": "上传这份 ZIP 并用 upload 保存真实回执。测试运行也可使用 accept --received。",
        "announce": "在当前用户对话立即发出 notice，再用 accept 记录这条已发出的消息。",
        "recover_delivered_package": "拿回已发布的原 ZIP，用 recover 放回当前运行。",
    }
    result = {"next": stage, "job": name, "directory": str(root), "plan": str(run / "run.json"),
              "spawn_config": config, "worker_receipt": str(worker), "article_ids": ids,
              "article_range": article_range, "command": runtime_command("native_genagents.py", *args),
              "package": str(package), "worker_instruction": WORKER_INSTRUCTION, "action": actions[stage]}
    if stage == "resume_legacy_worker":
        del result["command"]
    if package.is_file():
        result["package_sha256"] = file_sha(package)
    if upload:
        result["upload"] = upload
        if stage == "announce":
            result["notice"] = f'{name}（{article_range}）已完成。[{package.name}]({upload["download_url"]})'
    return result


def next_task(run, plan, encoder, budget):
    for name in (*plan["batches"], "profile"):
        step = task(run, plan, name, encoder, budget)
        if step is not None:
            return step
    return {"next": "ready_to_answer", "profile": str(run / "profile/profile.zip"),
            "delivery": read(run / "profile/delivery.json")}


def bind_worker(worker, args, config, run_id, other_workers=()):
    assignments = read(worker)["assignments"] if worker.exists() else []
    if assignments and not args.replace:
        raise ValueError("Existing worker assignment; --replace requires the previous worker to have stopped")
    if any(row["agent_id"] == args.agent_id for row in assignments) or any(
            path.is_file() and any(row["agent_id"] == args.agent_id for row in read(path)["assignments"])
            for path in other_workers):
        raise ValueError("Use a fresh Work agent for each new assignment")
    record = read(args.host_result)
    actual = record.get("agent_id") or record.get("path") or record.get("task_name")
    if actual != args.agent_id:
        raise ValueError("Supplied host result does not identify this Work agent")
    if (args.model, args.reasoning_effort) != (config["model"], config["reasoning_effort"]):
        raise ValueError("Work assignment uses a different model configuration")
    assignments.append(dict(config, agent_id=args.agent_id, source="host_spawn_agent_result",
                            run_id=run_id, spawn_result_sha256=file_sha(args.host_result)))
    write_json(worker, {"assignments": assignments})
    worker_receipts(worker, config["model"], "formal" if config == MODELS["formal"] else "test")


def bind(run, plan, args):
    current = next_task(run, plan, args.encoder, args.prompt_char_budget)
    if current.get("job") != args.job or current["next"] not in ("spawn_worker", "resume_worker", "resume_legacy_worker"):
        raise ValueError("Bind the job selected by next")
    if current["next"] == "resume_legacy_worker" and not args.replace:
        raise ValueError("Recover the existing legacy worker, or explicitly replace it after it stops")
    root = job_dir(run, args.job)
    with run_lock(root):
        other = [job_dir(run, name) / "worker.json" for name in (*plan["batches"], "profile") if name != args.job]
        bind_worker(root / "worker.json", args, plan["worker_config"], f"{plan['run_id']}/{args.job}", other)
    return task(run, plan, args.job, args.encoder, args.prompt_char_budget)


def verify_package(run, plan, name, package, dest):
    if name == "profile":
        manifest, state, identity = verify_profile_bundle(plan, package, dest)
        for batch, sha in manifest["batch_packages"].items():
            batch_root = job_dir(run, batch)
            claim = recorded_delivery(batch_root / f"{batch}.zip", batch_root / "delivery.json", plan["mode"])
            if not claim or not (batch_root / f"{batch}.zip").is_file() or claim["package_sha256"] != sha:
                raise ValueError(f"Profile was not formed from the delivered bytes of {batch}")
        worker = job_dir(run, name) / "worker.json"
        if worker.is_file() and read(worker)["assignments"] != manifest["worker_assignments"]:
            raise ValueError("Profile ZIP has different saved Work assignments")
        return manifest, state, identity
    return verify_batch_bundle(run, plan, name, package, dest)


def import_package(run, plan, args, root):
    package = root / f"{args.job}.zip"
    prior = recorded_delivery(package, root / "delivery.json", plan["mode"], verify_bytes=False)
    prior = prior or valid_upload(package, root / "upload.json", verify_bytes=False)
    source = Path(args.package).resolve(strict=True)
    with TemporaryDirectory(dir=root) as temp:
        staging = Path(temp) / package.name
        shutil.copyfile(source, staging)
        sha = file_sha(staging)
        if prior and prior["package_sha256"] != sha:
            raise ValueError("Recovered ZIP differs from the recorded delivery")
        if package.is_file() and file_sha(package) != sha:
            old = read(root / "delivery.json") if (root / "delivery.json").is_file() else {}
            if not prior and old.get("package_sha256") != sha:
                raise ValueError("This job already has a different ZIP")
        manifest, _, _ = verify_package(run, plan, args.job, staging, Path(temp) / "check")
        assignment = (manifest["worker_assignments"] if args.job == "profile"
                      else manifest["completion"]["worker_assignments"])
        worker = root / "worker.json"
        if not worker.exists():
            write_json(worker, {"assignments": assignment})
        if not package.is_file() or file_sha(package) != sha:
            os.replace(staging, package)
    return {"package": str(package), "package_sha256": sha,
            "next": next_task(run, plan, available_encoder(), 150000)["next"]}


def available_encoder():
    local = RUNTIME / "bge-small-zh"
    return str(local) if local.is_dir() else None


def assignment_arguments(parser):
    parser.add_argument("--agent-id", required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--reasoning-effort", required=True)
    parser.add_argument("--host-result", required=True)
    parser.add_argument("--replace", action="store_true")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--run", required=True, help="Folder for an independent test or formal author run")
    sub = p.add_subparsers(dest="command", required=True)
    a = sub.add_parser("init")
    a.add_argument("--archive", required=True)
    a.add_argument("--mode", choices=MODELS, default="formal")
    a.add_argument("--batch-chars", type=int, default=60000)
    a.add_argument("--unit-chars", type=int, default=800)
    a.add_argument("--restore-plan")
    for command in ("next", "bind"):
        a = sub.add_parser(command)
        a.add_argument("--encoder", default=available_encoder())
        a.add_argument("--prompt-char-budget", type=int, default=150000)
        if command == "bind":
            a.add_argument("job")
            assignment_arguments(a)
    for command in ("seal", "upload", "accept", "recover", "inspect"):
        a = sub.add_parser(command)
        a.add_argument("job")
        if command == "upload":
            a.add_argument("--provider-receipt", required=True)
        if command == "accept":
            how = a.add_mutually_exclusive_group(required=True)
            how.add_argument("--received")
            how.add_argument("--posted-link")
            a.add_argument("--notice")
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
        with run_lock(run):
            if args.command == "next":
                result = next_task(run, plan, args.encoder, args.prompt_char_budget)
            elif args.command == "bind":
                result = bind(run, plan, args)
            else:
                root = job_dir(run, args.job)
                with run_lock(root):
                    package = root / f"{args.job}.zip"
                    if args.command == "seal":
                        package = seal_batch(run, args.job)
                        result = {"package": str(package), "package_sha256": file_sha(package)}
                    elif args.command == "recover":
                        result = import_package(run, plan, args, root)
                    else:
                        with TemporaryDirectory(dir=root) as temp:
                            manifest, state, _ = verify_package(run, plan, args.job, package, temp)
                            if args.command == "inspect":
                                if manifest["kind"] != "batch":
                                    p.error("Use the context files inside profile.zip")
                                print(batch_notes(state, manifest["articles"], args.job).decode(), end="")
                                return 0
                            if args.command == "upload":
                                result = upload_record(package, root / "upload.json", args.provider_receipt)
                            else:
                                notice = args.notice
                                if args.posted_link:
                                    ids = plan["batches"].get(args.job) or [a["id"] for a in plan["articles"]]
                                    if not notice or any(value not in notice for value in (
                                            args.job, ids[0], ids[-1], args.posted_link)):
                                        raise ValueError("Notice must identify the batch, article range and exact link")
                                result = accept_delivery(package, root / "delivery.json", mode=plan["mode"],
                                                         received=args.received, posted_link=args.posted_link,
                                                         notice=notice)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
