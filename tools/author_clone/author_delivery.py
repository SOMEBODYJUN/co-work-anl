"""Verify, seal and restore portable copies of completed native author states."""
from __future__ import annotations

from datetime import date
import hashlib
import json
import os
import re
from pathlib import Path, PurePosixPath
import shutil
from tempfile import TemporaryDirectory
import zipfile
from urllib.parse import parse_qs, urlsplit

from author_study import LENSES, insight_text, observation, task_tag
from native_genagents import digest, parse_model_json, worker_receipts, write_json
from state_store import FILES, MANIFEST, snapshot_sha, validate_state


def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def file_sha(path):
    with Path(path).open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def within(root, name):
    root = Path(root).resolve()
    path = (root / name).resolve()
    if not path.is_relative_to(root):
        raise ValueError("Artifact path escaped its directory")
    return path


def portable_snapshot(state, articles):
    """Check that observations reconstruct every original file, byte for byte."""
    state = Path(state)
    data = validate_state(state)
    identity = read(state / MANIFEST)["identity"]
    expected = {a["id"]: a for a in articles}
    if len(expected) != len(articles) or identity["agent_config"]["article_hashes"] != {
            i: a["sha256"] for i, a in expected.items()}:
        raise ValueError("Snapshot article identities do not match the plan")
    by_id = {}
    parts = {i: [] for i in expected}
    nodes = data["memory_stream/nodes.json"]
    for node in nodes:
        if node["node_type"] != "observation":
            continue
        unit = observation(node["content"])
        aid = unit["article_id"]
        scheduled = expected.get(aid)
        if scheduled is None or unit["article_sha256"] != scheduled["sha256"]:
            raise ValueError("Observation is outside its assigned archive version")
        if unit["global_time"] != int(aid) * 100000 + unit["unit_index"] or node["created"] != unit["global_time"]:
            raise ValueError("Observation sequence differs from original")
        parts[aid].append(unit)
        by_id[node["node_id"]] = unit
    for aid, items in parts.items():
        items.sort(key=lambda u: u["unit_index"])
        row = expected[aid]
        if len(items) != row["unit_count"] or not items:
            raise ValueError(f"Missing original units for {aid}")
        original = bytearray()
        char_at = 0
        for index, unit in enumerate(items, 1):
            raw = unit["text"].encode("utf-8")
            if (unit["unit_index"] != index or unit["byte_start"] != len(original)
                    or unit["byte_end"] != len(original) + len(raw)
                    or unit["char_start"] != char_at or unit["char_end"] != char_at + len(unit["text"])):
                raise ValueError(f"Invalid source offsets for {aid}")
            original.extend(raw)
            char_at = unit["char_end"]
        if digest(original) != row["sha256"]:
            raise ValueError(f"Observation text does not reconstruct article {aid}")
    return identity, nodes, by_id, parts


def check_batch(state, receipt, articles, *, mode):
    identity, nodes, by_id, _ = portable_snapshot(state, articles)
    ids = [a["id"] for a in articles]
    assignments = receipt["worker_assignments"]
    first = {k: v for k, v in identity["agent_config"].items() if k not in ("time_basis", "article_hashes")}
    if (identity["mode"] != mode or receipt["mode"] != mode or receipt["stage"] != "batch_learned"
            or receipt["identity_sha256"] != identity["identity_sha256"]
            or receipt["snapshot_sha256"] != snapshot_sha(state)
            or receipt["source_ids"] != ids or receipt["observation_count"] != len(by_id)
            or not assignments or assignments[0] != first or set(receipt["tasks"]) != set(LENSES)):
        raise ValueError("Batch completion does not match the sealed state")
    found = {k: [] for k in LENSES}
    for node in nodes:
        if node["node_type"] != "reflection":
            continue
        key = task_tag(node["content"])
        pointers = node["pointer_id"]
        if key not in found or not pointers or any(p not in by_id for p in pointers):
            raise ValueError("Batch reflection has missing or invalid exact source pointers")
        found[key].append(node["node_id"])
    if found != receipt["tasks"] or not all(found.values()):
        raise ValueError("One of the scheduled learning tasks is incomplete")
    return identity


def batch_notes(state, articles, batch):
    _, nodes, by_id, _ = portable_snapshot(state, articles)
    lines = [f"# {batch} 作者认识", "", "原文篇号：" + "、".join(a["id"] for a in articles), ""]
    for key, heading in (("judgment", "判断与取舍"), ("expression", "表达与语气")):
        lines.extend([f"## {heading}", ""])
        for node in nodes:
            if node["node_type"] != "reflection" or task_tag(node["content"]) != key:
                continue
            refs = [f'A{by_id[i]["article_id"]}-{by_id[i]["unit_index"]}' for i in node["pointer_id"]]
            lines.extend([insight_text(node["content"]), "", "原文段落：" + "、".join(refs), ""])
    return "\n".join(lines).encode()


PRODUCT_FILES = {"BATCH_NOTES.md", "RUN_PLAN.json", "AUTHOR_CONTEXT.md", "AUTHOR_CONTEXT.json"}
ACCOUNT_ID = "965bb571-cec1-41f1-b290-2a7506ea3c01"


def check_trace(request, response, workers):
    prompt, accepted = read(request), read(response)
    if (accepted["request_id"] != prompt["request_id"]
            or request.name != f'{prompt["request_id"]}.request.json'
            or prompt["requested_model"] != accepted["model"]
            or workers.get(accepted["agent_id"]) != accepted["model"]
            or digest(prompt["native_prompt"].encode()) != prompt["native_prompt_sha256"]):
        raise ValueError("Model response does not match the Work assignment or request")
    parse_model_json(accepted["text"])


def artifact_workers(manifest):
    assignments = (manifest["completion"]["worker_assignments"] if manifest["kind"] == "batch"
                   else manifest["worker_assignments"])
    workers = {r["agent_id"]: r["model"] for r in assignments}
    if not workers or len(workers) != len(assignments):
        raise ValueError("Missing or duplicate dispatch assignments")
    return workers


def pack(output, state, manifest, transport_dir=None, products=None):
    output = Path(output)
    tmp = output.with_suffix(".zip.tmp")
    traces = {}
    if transport_dir:
        workers = artifact_workers(manifest)
        for path in sorted(Path(transport_dir).glob("*.accepted.json")):
            request = path.with_name(path.name.replace(".accepted.json", ".request.json"))
            check_trace(request, path, workers)
            traces.update({f"responses/{p.name}": p for p in (request, path)})
        if not traces:
            raise ValueError("No accepted Work model responses in this artifact")
    products = products or {}
    manifest["trace_sha256"] = {name: file_sha(path) for name, path in traces.items()}
    if products:
        manifest["product_sha256"] = {name: digest(raw) for name, raw in products.items()}
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr("artifact.json", json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2))
        for name in (*FILES, MANIFEST):
            bundle.write(Path(state) / name, "native_state/" + name)
        for name, path in traces.items():
            bundle.write(path, name)
        for name, raw in products.items():
            bundle.writestr(name, raw)
    with tmp.open("rb") as stream:
        os.fsync(stream.fileno())
    os.replace(tmp, output)
    return file_sha(output)


def open_bundle(package, destination):
    """Extract only known files into a fresh directory, then validate the snapshot."""
    destination = Path(destination)
    if destination.exists() and any(destination.iterdir()):
        raise ValueError("Choose an empty restore directory")
    destination.mkdir(parents=True, exist_ok=True)
    required = {"artifact.json", *("native_state/" + f for f in (*FILES, MANIFEST))}
    with zipfile.ZipFile(package) as bundle:
        names = bundle.namelist()
        if len(set(names)) != len(names) or not required <= set(names):
            raise ValueError("Artifact is incomplete or has duplicate files")
        for name in names:
            path = PurePosixPath(name)
            if name not in required | PRODUCT_FILES and (path.parent != PurePosixPath("responses") or
                    not path.name.endswith((".accepted.json", ".request.json"))):
                raise ValueError(f"Unexpected package member: {name}")
            target = within(destination, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(name) as source, target.open("wb") as out:
                shutil.copyfileobj(source, out)
    manifest = read(destination / "artifact.json")
    traces = manifest.get("trace_sha256", {})
    products = manifest.get("product_sha256", {})
    allowed_products = {"BATCH_NOTES.md", "RUN_PLAN.json"} if manifest.get("kind") == "batch" else {
        "AUTHOR_CONTEXT.md", "AUTHOR_CONTEXT.json"}
    if (not set(products) <= allowed_products or set(products) != set(names) & PRODUCT_FILES
            or set(traces) != set(names) - required - PRODUCT_FILES or any(
                file_sha(within(destination, name)) != sha for name, sha in (traces | products).items())):
        raise ValueError("Restored model request or response differs from the sealed artifact")
    if traces:
        workers = artifact_workers(manifest)
        requests = {name for name in traces if name.endswith(".request.json")}
        accepted = {name.removesuffix(".request.json") + ".accepted.json" for name in requests}
        if set(traces) != requests | accepted:
            raise ValueError("Artifact request/response pairs are incomplete")
        for name in requests:
            response = name.removesuffix(".request.json") + ".accepted.json"
            check_trace(destination / name, destination / response, workers)
    state = destination / "native_state"
    if manifest["snapshot_sha256"] != snapshot_sha(state):
        raise ValueError("Restored state differs from the artifact")
    portable_snapshot(state, manifest["articles"])
    return manifest, state


def check_run_batches(plan):
    articles = {item["id"]: item for item in plan["articles"]}
    ordered = [i for batch in plan["batches"].values() for i in batch]
    if len(articles) != len(plan["articles"]) or len(set(ordered)) != len(ordered) or set(ordered) != set(articles):
        raise ValueError("Run batches do not cover exactly the planned articles")
    return articles


def seal_batch(run, name):
    run = Path(run)
    plan = read(run / "run.json")
    articles = check_run_batches(plan)
    batch_dir = within(run / "batches", name)
    assignment = read(batch_dir / "worker.json")["assignments"]
    worker_receipts(batch_dir / "worker.json", plan["worker_config"]["model"], plan["mode"])
    completion = read(batch_dir / "execution.json")
    state = within(batch_dir, completion["native_state"])
    rows = [articles[i] for i in plan["batches"][name]]
    identity = check_batch(state, completion, rows, mode=plan["mode"])
    if (completion["archive_sha256"] != plan["archive_sha256"]
            or completion["worker_assignments"] != assignment
            or identity["run_id"] != f"{plan['run_id']}/{name}"):
        raise ValueError("Batch belongs to another Work dispatch")
    artifact = {
        "kind": "batch", "run_id": plan["run_id"], "batch": name, "archive_sha256": plan["archive_sha256"],
        "mode": plan["mode"], "articles": rows, "snapshot_sha256": snapshot_sha(state), "completion": completion,
    }
    output = batch_dir / f"{name}.zip"
    if output.exists():
        with TemporaryDirectory(dir=batch_dir) as temp:
            old, _ = open_bundle(output, temp)
        if {k: v for k, v in old.items() if k not in ("trace_sha256", "product_sha256")} != artifact:
            raise ValueError("Batch is already sealed for a different state")
    else:
        pack(output, state, artifact, batch_dir / "requests",
             {"BATCH_NOTES.md": batch_notes(state, rows, name),
              "RUN_PLAN.json": (run / "run.json").read_bytes()})
    return output


def seal_profile(out, state, plan, packages, assignments, source_versions):
    _, nodes, _, _ = portable_snapshot(state, plan["articles"])
    if not any(task_tag(n["content"]) == "profile" for n in nodes if n["node_type"] == "reflection"):
        raise ValueError("No finished cumulative profile")
    artifact = {
        "kind": "profile", "run_id": plan["run_id"], "archive_sha256": plan["archive_sha256"],
        "mode": plan["mode"], "articles": plan["articles"], "snapshot_sha256": snapshot_sha(state),
        "batch_packages": packages, "worker_assignments": assignments,
        "batch_article_ids": plan["batches"], "batch_source_versions": source_versions,
    }
    output = Path(out) / "profile.zip"
    if output.exists():
        with TemporaryDirectory(dir=out) as temp:
            old, _ = open_bundle(output, temp)
        if {k: v for k, v in old.items() if k not in ("trace_sha256", "product_sha256")} != artifact:
            raise ValueError("Cumulative profile already sealed for another state")
    else:
        from author_context import context_products
        pack(output, state, artifact, Path(out) / "requests", context_products(state, artifact))
    return output


def download_link(file_id):
    if not isinstance(file_id, str) or not file_id.startswith("libfile_") or not file_id[8:].isalnum():
        raise ValueError("Missing real uploaded file ID")
    return f"https://chatgpt.com/library?file_id={file_id}&account_id={ACCOUNT_ID}"


def check_link(link, file_id):
    url = urlsplit(link)
    query = parse_qs(url.query, strict_parsing=True)
    if (url.scheme, url.netloc, url.path, url.fragment) != ("https", "chatgpt.com", "/library", ""):
        raise ValueError("Use the uploaded file's ChatGPT download link")
    if query.get("file_id") != [file_id] or len(query.get("account_id", [])) != 1:
        raise ValueError("Download link does not identify the uploaded file")


def upload_record(package, path, receipt_path):
    """Bind the exact ZIP to a saved real host receipt before notifying the user."""
    package = Path(package)
    sha = file_sha(package)
    receipt = read(receipt_path)
    file_id = receipt["library_file_id"]
    canonical = download_link(file_id)
    link = receipt.get("download_url") or canonical
    check_link(link, file_id)
    if receipt.get("filename") != package.name or receipt.get("package_sha256") != sha:
        raise ValueError("Upload receipt does not match the package name and bytes")
    if not isinstance(receipt.get("upload_result"), (list, dict)) or (
            isinstance(receipt["upload_result"], dict) and receipt["upload_result"].get("isError")):
        raise ValueError("Include the original successful host upload response")

    def includes_file(value):
        if isinstance(value, list):
            return any(includes_file(item) for item in value)
        if isinstance(value, dict):
            if value.get("library_file_id") == file_id:
                return True
            return any(includes_file(item) for item in value.values())
        if isinstance(value, str) and value.lstrip().startswith(("{", "[")):
            try:
                return includes_file(json.loads(value))
            except json.JSONDecodeError:
                return False
        return False

    if not includes_file(receipt["upload_result"]):
        raise ValueError("Original upload response does not contain this file ID")
    result = {"package_sha256": sha, "filename": package.name, "provider": "library",
              "library_file_id": file_id, "download_url": link, "tool_result": receipt}
    if path.exists() and read(path) != result:
        raise ValueError("An upload is already recorded. Reuse its link when publishing.")
    write_json(path, result)
    return result


def package_stamp(package):
    stat = package.stat()
    return [stat.st_size, stat.st_mtime_ns, stat.st_ctime_ns, stat.st_ino, stat.st_dev]


def valid_upload(package, path, *, verify_bytes=True):
    if not path.is_file():
        return None
    claim = read(path)
    if (claim.get("provider") != "library" or claim.get("filename") != package.name
            or not re.fullmatch("[0-9a-f]{64}", claim.get("package_sha256", ""))):
        return None
    if verify_bytes and claim["package_sha256"] != file_sha(package):
        return None
    file_id = claim.get("library_file_id")
    download_link(file_id)
    check_link(claim["download_url"], file_id)
    return claim


def recorded_delivery(package, path, mode, *, verify_bytes=True):
    if not path.is_file():
        return None
    claim = read(path)
    provider = claim.get("delivery", {})
    if (not isinstance(provider, dict) or claim.get("filename") != package.name
            or not re.fullmatch("[0-9a-f]{64}", claim.get("package_sha256", ""))):
        return None
    if mode == "formal":
        notice = claim.get("same_conversation_notice")
        link = provider.get("download_url")
        if provider.get("provider") != "library" or not link or not isinstance(notice, str) or link not in notice:
            return None
        download_link(provider["library_file_id"])
        check_link(link, provider["library_file_id"])
    if verify_bytes and package.is_file() and (
            claim.get("package_stamp") != package_stamp(package) or mode == "test"):
        if claim["package_sha256"] != file_sha(package):
            return None
    return claim


def accept_delivery(package, destination, *, mode="test", received=None, posted_link=None, notice=None):
    """Confirm a visible host notice, or a local byte-for-byte copy in test mode."""
    package = Path(package)
    destination = Path(destination)
    sha = file_sha(package)
    result = {"package_sha256": sha, "filename": package.name, "package_stamp": package_stamp(package)}
    if received is not None:
        if mode != "test" or posted_link is not None or notice is not None:
            raise ValueError("Local delivery is for an independent test run only")
        location = Path(received).resolve(strict=True)
        if location == package.resolve() or file_sha(location) != sha:
            raise ValueError("Recipient copy must be separate and match the sealed bytes")
        result["delivery"] = {"provider": "filesystem", "path": str(location)}
    else:
        upload = valid_upload(package, destination.with_name("upload.json"))
        if not upload or posted_link != upload["download_url"] or not notice or posted_link not in notice:
            raise ValueError("Post the recorded download link in this conversation before confirming it")
        result["delivery"] = upload
        result["same_conversation_notice"] = notice
    prior = recorded_delivery(package, destination, mode)
    if prior:
        if {k: v for k, v in prior.items() if k != "package_stamp"} != {
                k: v for k, v in result.items() if k != "package_stamp"}:
            raise ValueError("Artifact delivery is already recorded")
        return prior
    write_json(destination, result)
    return result


def verify_batch_bundle(run, plan, name, package, dest):
    manifest, state = open_bundle(package, dest)
    articles = check_run_batches(plan)
    rows = [articles[i] for i in plan["batches"][name]]
    saved_plan = Path(dest) / "RUN_PLAN.json"
    if saved_plan.is_file() and read(saved_plan) != plan:
        raise ValueError("Embedded recovery plan does not match the current run")
    if not manifest.get("trace_sha256"):
        raise ValueError(f"Missing saved Work request/response pairs for {name}")
    if (manifest["kind"] != "batch" or manifest["mode"] != plan["mode"] or manifest["articles"] != rows
            or manifest["run_id"] != plan["run_id"] or manifest["batch"] != name
            or manifest["archive_sha256"] != plan["archive_sha256"]):
        raise ValueError(f"Artifact does not match planned batch {name}")
    completion = manifest["completion"]
    identity = check_batch(state, completion, rows, mode=plan["mode"])
    expected_run = f"{plan['run_id']}/{name}"
    if (completion["archive_sha256"] != plan["archive_sha256"] or identity["run_id"] != expected_run
            or identity["model"] != plan["worker_config"]["model"] or any(
                worker.get("run_id") != expected_run or worker.get("source") != "host_spawn_agent_result"
                or any(worker.get(k) != v for k, v in plan["worker_config"].items())
                for worker in completion["worker_assignments"])):
        raise ValueError(f"Artifact has mismatched Work assignments for {name}")
    assignments = {"assignments": completion["worker_assignments"]}
    worker = within(Path(run) / "batches", name) / "worker.json"
    if worker.exists() and read(worker) != assignments:
        raise ValueError(f"Artifact has different saved Work assignments for {name}")
    return manifest, state, identity


def verify_profile_bundle(plan, package, dest):
    manifest, state = open_bundle(package, dest)
    identity, nodes, _, _ = portable_snapshot(state, manifest["articles"])
    if (manifest["kind"] != "profile" or not manifest.get("trace_sha256")
            or manifest["run_id"] != plan["run_id"]
            or manifest["mode"] != plan["mode"] or manifest["articles"] != plan["articles"]
            or manifest["archive_sha256"] != plan["archive_sha256"]
            or set(manifest["batch_packages"]) != set(plan["batches"])
            or identity["run_id"] != f"{plan['run_id']}/profile"
            or identity["model"] != plan["worker_config"]["model"]
            or not any(task_tag(node["content"]) == "profile" for node in nodes)):
        raise ValueError("Artifact does not match the cumulative profile for this run")
    return manifest, state, identity


def delivered_batches(run, mode):
    run = Path(run).resolve()
    plan = read(run / "run.json")
    check_run_batches(plan)
    if plan["mode"] != mode:
        raise ValueError("Test and formal runs have separate ledgers")
    paths, packages, versions = [], {}, {}
    restore_root = run / "restored"
    restore_root.mkdir(exist_ok=True)
    for name in plan["batches"]:
        root = within(run / "batches", name)
        package = root / f"{name}.zip"
        claim = recorded_delivery(package, root / "delivery.json", mode, verify_bytes=False)
        if not claim or not package.is_file() or claim["package_sha256"] != file_sha(package):
            raise ValueError(f"Restore or finish delivery for {name} before merging")
        sha = claim["package_sha256"]
        restored = within(restore_root, sha)
        if not restored.exists():
            with TemporaryDirectory(dir=restore_root) as temp:
                stage = Path(temp) / "artifact"
                verify_batch_bundle(run, plan, name, package, stage)
                stage.rename(restored)
        manifest, state = read(restored / "artifact.json"), restored / "native_state"
        if (manifest["batch"] != name or manifest["run_id"] != plan["run_id"]
                or snapshot_sha(state) != manifest["snapshot_sha256"]):
            raise ValueError(f"Restored cache changed for {name}. Remove this cached extraction and retry.")
        identity = check_batch(state, manifest["completion"], manifest["articles"], mode=mode)
        packages[name] = sha
        versions[name] = identity["source_versions"]
        paths.append(state)
    return paths, plan["articles"], packages, versions
