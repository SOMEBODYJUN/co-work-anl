"""Verify, seal and restore portable copies of completed native author states."""
from __future__ import annotations

from datetime import date
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
from tempfile import TemporaryDirectory
import zipfile

from author_study import LENSES, observation, task_tag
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
    coverage = set()
    for node in nodes:
        if node["node_type"] != "reflection":
            continue
        key = task_tag(node["content"])
        pointers = node["pointer_id"]
        if key not in found or not pointers or any(p not in by_id for p in pointers):
            raise ValueError("Batch reflection has missing or invalid exact source pointers")
        found[key].append(node["node_id"])
        if key == "judgment":
            coverage.update(by_id[i]["article_id"] for i in pointers)
    if found != receipt["tasks"] or not all(found.values()) or coverage != set(ids):
        raise ValueError("One of the scheduled learning tasks is incomplete")
    return identity


def pack(output, state, manifest, transport_dir=None):
    output = Path(output)
    tmp = output.with_suffix(".zip.tmp")
    traces = {}
    if transport_dir:
        workers = {r["agent_id"]: r["model"] for r in (
            manifest["completion"]["worker_assignments"] if manifest["kind"] == "batch"
            else manifest["worker_assignments"])}
        for path in sorted(Path(transport_dir).glob("*.accepted.json")):
            response = read(path)
            request = path.with_name(path.name.replace(".accepted.json", ".request.json"))
            prompt = read(request)
            if (response["request_id"] != prompt["request_id"]
                    or prompt["requested_model"] != response["model"]
                    or workers.get(response["agent_id"]) != response["model"]
                    or digest(prompt["native_prompt"].encode()) != prompt["native_prompt_sha256"]):
                raise ValueError("Model response does not match the Work assignment or request")
            parse_model_json(response["text"])
            traces.update({f"responses/{p.name}": p for p in (request, path)})
        if not traces:
            raise ValueError("No accepted Work model responses in this artifact")
    manifest["trace_sha256"] = {name: file_sha(path) for name, path in traces.items()}
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as bundle:
        bundle.writestr("artifact.json", json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2))
        for name in (*FILES, MANIFEST):
            bundle.write(Path(state) / name, "native_state/" + name)
        for name, path in traces.items():
            bundle.write(path, name)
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
            if name not in required and (path.parent != PurePosixPath("responses") or
                    not path.name.endswith((".accepted.json", ".request.json"))):
                raise ValueError(f"Unexpected package member: {name}")
            target = within(destination, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            with bundle.open(name) as source, target.open("wb") as out:
                shutil.copyfileobj(source, out)
    manifest = read(destination / "artifact.json")
    traces = manifest.get("trace_sha256", {})
    if set(traces) != set(names) - required or any(
            file_sha(within(destination, name)) != sha for name, sha in traces.items()):
        raise ValueError("Restored model request or response differs from the sealed artifact")
    state = destination / "native_state"
    if manifest["snapshot_sha256"] != snapshot_sha(state):
        raise ValueError("Restored state differs from the artifact")
    portable_snapshot(state, manifest["articles"])
    return manifest, state


def check_run_batches(plan):
    articles = {item["id"]: item for item in plan["articles"]}
    ordered = [i for batch in plan["batches"].values() for i in batch]
    if len(set(ordered)) != len(ordered) or set(ordered) != set(articles):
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
        if {k: v for k, v in old.items() if k != "trace_sha256"} != artifact:
            raise ValueError("Batch is already sealed for a different state")
    else:
        pack(output, state, artifact, batch_dir / "requests")
    return output


def seal_profile(out, state, plan, packages, assignments):
    _, nodes, _, _ = portable_snapshot(state, plan["articles"])
    if not any(task_tag(n["content"]) == "profile" for n in nodes if n["node_type"] == "reflection"):
        raise ValueError("No finished cumulative profile")
    artifact = {
        "kind": "profile", "run_id": plan["run_id"], "archive_sha256": plan["archive_sha256"],
        "mode": plan["mode"], "articles": plan["articles"], "snapshot_sha256": snapshot_sha(state),
        "batch_packages": packages, "worker_assignments": assignments,
    }
    output = Path(out) / "profile.zip"
    if output.exists():
        with TemporaryDirectory(dir=out) as temp:
            old, _ = open_bundle(output, temp)
        if {k: v for k, v in old.items() if k != "trace_sha256"} != artifact:
            raise ValueError("Cumulative profile already sealed for another state")
    else:
        pack(output, state, artifact, Path(out) / "requests")
    return output


def accept_delivery(package, destination, *, received=None, provider_receipt=None):
    """Record byte-for-byte delivery or the actual host upload response."""
    package = Path(package)
    sha = file_sha(package)
    if (received is None) == (provider_receipt is None):
        raise ValueError("Supply exactly one durable copy or actual host upload receipt")
    if received is not None:
        location = Path(received).resolve(strict=True)
        if location == package.resolve() or file_sha(location) != sha:
            raise ValueError("Recipient copy must be separate and match the sealed bytes")
        delivery = {"provider": "filesystem", "path": str(location)}
    else:
        receipt = read(provider_receipt)
        file_id = receipt.get("library_file_id")
        if (not isinstance(file_id, str) or not file_id.startswith("libfile_")
                or receipt.get("package_sha256") != sha):
            raise ValueError("Host upload result lacks the returned file ID or matching package digest")
        if receipt.get("filename") and receipt["filename"] != package.name:
            raise ValueError("Host receipt names a different package")
        delivery = {"provider": "library", "library_file_id": file_id, "tool_result": receipt}
    result = {"package_sha256": sha, "filename": package.name, "delivery": delivery}
    destination = Path(destination)
    if destination.exists() and read(destination) != result:
        raise ValueError("Artifact delivery is already recorded")
    write_json(destination, result)
    return result


def delivered_batches(run, mode):
    run = Path(run).resolve()
    plan = read(run / "run.json")
    articles = check_run_batches(plan)
    if plan["mode"] != mode:
        raise ValueError("Test and formal runs have separate ledgers")
    paths, packages = [], {}
    for name, ids in plan["batches"].items():
        root = within(run / "batches", name)
        claim = read(root / "delivery.json")
        package = root / f"{name}.zip"
        if claim["package_sha256"] != file_sha(package):
            raise ValueError(f"Delivered bytes differ for {name}")
        sha = claim["package_sha256"]
        restored = run / "restored" / sha
        if not restored.exists():
            restored.parent.mkdir(exist_ok=True)
            with TemporaryDirectory(dir=restored.parent) as temp:
                stage = Path(temp) / "artifact"
                open_bundle(package, stage)
                stage.rename(restored)
        manifest, state = read(restored / "artifact.json"), restored / "native_state"
        rows = [articles[i] for i in ids]
        if (manifest["kind"] != "batch" or manifest["mode"] != mode or manifest["articles"] != rows
                or manifest["run_id"] != plan["run_id"] or manifest["batch"] != name
                or manifest["archive_sha256"] != plan["archive_sha256"]):
            raise ValueError(f"Artifact does not match planned batch {name}")
        check_batch(state, manifest["completion"], rows, mode=mode)
        packages[name] = sha
        paths.append(state)
    return paths, plan["articles"], packages
