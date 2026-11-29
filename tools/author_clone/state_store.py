"""Transactional storage for native genagents states.

Only the upstream agent saves and loads its native JSON.  This module checks
the resulting snapshot, binds its run provenance, and changes CURRENT only
after the upstream constructor has restored an identical memory stream.
"""
from __future__ import annotations

import copy
import hashlib
import json
import math
import os
from pathlib import Path
import re
import uuid


FILES = ("meta.json", "scratch.json", "memory_stream/nodes.json",
         "memory_stream/embeddings.json")
MANIFEST = "STATE_MANIFEST.json"
HEX = re.compile(r"[0-9a-f]{64}\Z")


def _sha(data):
    return hashlib.sha256(data).hexdigest()


def _file_sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True,
                      separators=(",", ":"), allow_nan=False).encode("utf-8")


def _unique_pairs(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError(f"Duplicate JSON key: {key}")
        out[key] = value
    return out


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"),
                      object_pairs_hook=_unique_pairs,
                      parse_constant=lambda value: (_ for _ in ()).throw(
                          ValueError(f"Non-finite JSON constant: {value}")))


def _check_finite(value):
    if isinstance(value, float) and not math.isfinite(value):
        raise ValueError("Non-finite number in native state")
    if isinstance(value, dict):
        for item in value.values():
            _check_finite(item)
    elif isinstance(value, list):
        for item in value:
            _check_finite(item)


def build_identity(*, run_id, mode, model, agent_config, input_sha256,
                   source_versions, embedding_fingerprint):
    """Seal observed run provenance; callers must supply actual agent config.

    A formal identity requires the selected Astra Max configuration.  Merely
    changing a mode string on a test snapshot never authorizes promotion.
    """
    if mode not in ("test", "formal"):
        raise ValueError("Unknown mode")
    if not isinstance(run_id, str) or not run_id.strip():
        raise ValueError("Missing immutable run_id")
    if not isinstance(agent_config, dict) or not agent_config.get("agent_id"):
        raise ValueError("Actual agent_id is required")
    if agent_config.get("model") != model:
        raise ValueError("Actual agent model differs from requested model")
    if mode == "test" and model != "gpt-6-sol":
        raise ValueError("Test requires gpt-6-sol")
    if mode == "formal" and (model != "gpt-6-astra" or
                             agent_config.get("reasoning_effort") != "max"):
        raise ValueError("Formal requires actual gpt-6-astra max agent")
    if not isinstance(input_sha256, str) or not HEX.fullmatch(input_sha256):
        raise ValueError("Missing input SHA-256")
    if not isinstance(source_versions, dict) or not source_versions or not all(
            isinstance(k, str) and isinstance(v, str) and v
            for k, v in source_versions.items()):
        raise ValueError("Missing pinned source versions")
    if not isinstance(embedding_fingerprint, str) or not embedding_fingerprint:
        raise ValueError("Missing embedding fingerprint")
    identity = dict(run_id=run_id, mode=mode, model=model,
                    agent_config=copy.deepcopy(agent_config),
                    input_sha256=input_sha256,
                    source_versions=copy.deepcopy(source_versions),
                    embedding_fingerprint=embedding_fingerprint)
    _check_finite(identity)
    identity["identity_sha256"] = _sha(_canonical(identity))
    return identity


def _identity_check(identity):
    if not isinstance(identity, dict):
        raise ValueError("Missing run identity")
    fields = {k: v for k, v in identity.items() if k != "identity_sha256"}
    rebuilt = build_identity(**fields)
    if rebuilt != identity:
        raise ValueError("Run identity seal is inconsistent")


def validate_state(path, *, require_manifest=True):
    """Check every native file, pointer, vector and snapshot version hash."""
    path = Path(path)
    data = {name: _read_json(path / name) for name in FILES}
    for value in data.values():
        _check_finite(value)
    meta, scratch, nodes, embeddings = (data[name] for name in FILES)
    if not isinstance(meta, dict) or ("id" in meta and
                                     (not isinstance(meta["id"], str) or not meta["id"])):
        raise ValueError("Invalid native meta")
    if not isinstance(scratch, dict) or not isinstance(nodes, list) or not isinstance(embeddings, dict):
        raise ValueError("Invalid native state container")
    dimensions = set()
    for content, vector in embeddings.items():
        if not isinstance(content, str) or not isinstance(vector, list) or not vector:
            raise ValueError("Invalid embedding")
        if any(isinstance(x, bool) or not isinstance(x, (int, float)) for x in vector):
            raise ValueError("Embedding must contain finite numbers")
        dimensions.add(len(vector))
        if not any(x != 0 for x in vector):
            raise ValueError("Zero embedding vector")
    if len(dimensions) > 1:
        raise ValueError("Inconsistent embedding dimensions")
    for index, node in enumerate(nodes):
        if not isinstance(node, dict) or node.get("node_id") != index or isinstance(node.get("node_id"), bool):
            raise ValueError("Native node IDs must be contiguous and ordered")
        if node.get("node_type") not in ("observation", "reflection") or not isinstance(node.get("content"), str):
            raise ValueError("Invalid memory node")
        if node["content"] not in embeddings:
            raise ValueError("Memory has no embedding")
        for key in ("created", "last_retrieved", "importance"):
            val = node.get(key)
            if isinstance(val, bool) or not isinstance(val, (int, float)):
                raise ValueError(f"Invalid node {key}")
        pointers = node.get("pointer_id")
        if pointers is None:
            pointers = []
        elif isinstance(pointers, int) and not isinstance(pointers, bool):
            pointers = [pointers]
        elif not isinstance(pointers, list):
            raise ValueError("Invalid pointer")
        if any(type(p) is not int or p < 0 or p >= index for p in pointers):
            raise ValueError("Dangling or forward memory pointer")
    if set(embeddings) != {n["content"] for n in nodes}:
        raise ValueError("Orphan embedding in native state")
    if require_manifest:
        manifest = _read_json(path / MANIFEST)
        if manifest.get("schema") != 1 or manifest.get("file_sha256") != {
                name: _file_sha(path / name) for name in FILES}:
            raise ValueError("Native files are not the same committed version")
        _identity_check(manifest.get("identity"))
    return data


def _snapshot(agent):
    return (agent.scratch, [n.package() for n in agent.memory_stream.seq_nodes], agent.memory_stream.embeddings)


def _current(root):
    root = Path(root)
    pointer = root / "CURRENT"
    if not pointer.exists():
        return None
    name = pointer.read_text(encoding="ascii").strip()
    if not re.fullmatch(r"[0-9a-f]{32}", name):
        raise ValueError("Invalid CURRENT pointer")
    state = root / "versions" / name
    validate_state(state)
    return state


def current_path(root):
    return _current(root)


def snapshot_sha(path):
    return _sha((Path(path) / MANIFEST).read_bytes())


def load_current(root, Native, *, expected_identity=None):
    state = _current(root)
    if state is None:
        return None
    if expected_identity is not None:
        _identity_check(expected_identity)
        if _read_json(state / MANIFEST)["identity"] != expected_identity:
            raise ValueError("CURRENT belongs to another immutable run")
    agent = Native(str(state))
    if not hasattr(agent, "memory_stream"):
        raise ValueError("Upstream constructor failed to restore CURRENT")
    return agent


def _assert_restored(agent, data):
    if _snapshot(agent) != (data["scratch.json"], data["memory_stream/nodes.json"],
                            data["memory_stream/embeddings.json"]):
        raise ValueError("Upstream constructor did not restore the saved state")


def commit_state(agent, Native, root, identity):
    """Save to a fresh version, validate/reload, atomically replace CURRENT."""
    _identity_check(identity)
    root = Path(root)
    prior = _current(root)
    if prior and _read_json(prior / MANIFEST)["identity"] != identity:
        raise ValueError("Cannot overwrite CURRENT from a different run")
    version = uuid.uuid4().hex
    state = root / "versions" / version
    state.mkdir(parents=True, exist_ok=False)
    try:
        before = _snapshot(agent)
        agent.save(str(state))  # Use the original native serializer.
        data = validate_state(state, require_manifest=False)
        if before != (data["scratch.json"], data["memory_stream/nodes.json"],
                      data["memory_stream/embeddings.json"]):
            raise ValueError("Native save changed memory content")
        restored = Native(str(state))  # Use the original native constructor.
        if not hasattr(restored, "memory_stream"):
            raise ValueError("Upstream constructor failed")
        _assert_restored(restored, data)
        manifest = {"schema": 1, "identity": identity,
                    "file_sha256": {name: _file_sha(state / name) for name in FILES}}
        del data, restored, before
        (state / MANIFEST).write_bytes(_canonical(manifest))
        for name in (*FILES, MANIFEST):
            with (state / name).open("rb") as saved:
                os.fsync(saved.fileno())
        for directory in (state / "memory_stream", state, state.parent):
            fd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY)
            try:
                os.fsync(fd)
            finally:
                os.close(fd)
        tmp = root / (".CURRENT-" + uuid.uuid4().hex)
        with tmp.open("w", encoding="ascii") as stream:
            stream.write(version + "\n")
            stream.flush()
            os.fsync(stream.fileno())
        os.replace(tmp, root / "CURRENT")
        fd = os.open(root, os.O_RDONLY | os.O_DIRECTORY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)
        return state
    except Exception:
        # An incomplete version is deliberately not installed as CURRENT.
        raise


def _fingerprint(node, pointer_fingerprints):
    body = {k: v for k, v in node.items() if k not in ("node_id", "pointer_id")}
    pointer = node["pointer_id"]
    body["pointer_id"] = ([pointer_fingerprints[x] for x in pointer]
                          if isinstance(pointer, list) else
                          pointer_fingerprints[pointer] if pointer is not None else None)
    return _sha(_canonical(body))


def merge_states(paths, Native, target_root, identity, *, time_offsets=None, compatible_author_batches=False):
    """Merge committed snapshots, preserving global time and exact state.

    `time_offsets` are explicit per-input offsets when batches used local time;
    they apply to both time fields before fingerprinting.  The caller must
    derive those offsets from the actual batch timeline, never file order.
    """
    _identity_check(identity)
    paths = list(paths)
    if not paths:
        raise ValueError("No source states")
    if time_offsets is None:
        time_offsets = [0] * len(paths)
    if len(time_offsets) != len(paths) or any(type(t) is not int or t < 0 for t in time_offsets):
        raise ValueError("Invalid global time offsets")
    nodes, embeddings, fingerprints, origins = [], {}, {}, {}
    baseline = None
    agent = None
    article_hashes = {}
    article_observations = {}
    time_basis = identity["agent_config"].get("time_basis")
    if time_basis not in ("global_date_ordinal", "archive_article_order"):
        raise ValueError("Target lacks a supported global time basis")
    for path, offset in zip(paths, time_offsets):
        path = Path(path)
        source = _current(path) if (path / "CURRENT").exists() else path
        data = validate_state(source)
        provenance = _read_json(source / MANIFEST)["identity"]
        if provenance["mode"] != identity["mode"]:
            raise ValueError("Test and formal states cannot be relabeled or merged")
        source_versions = provenance["source_versions"]
        target_versions = identity["source_versions"]
        compatible = source_versions == target_versions
        if compatible_author_batches:
            compatible = (
                time_basis == "archive_article_order"
                and source_versions.get("genagents") is not None
                and source_versions["genagents"] == target_versions.get("genagents")
            )
        if (not compatible or provenance["model"] != identity["model"]
                or provenance["embedding_fingerprint"] != identity["embedding_fingerprint"]):
            raise ValueError("Incompatible model, source, or embedding version")
        source_time_basis = provenance["agent_config"].get("time_basis")
        if source_time_basis != time_basis:
            raise ValueError("Source lacks the matching verified global time basis")
        article_map = provenance["agent_config"].get("article_hashes")
        if not isinstance(article_map, dict) or not article_map:
            raise ValueError("Source lacks article SHA-256 provenance")
        for article_id, sha in article_map.items():
            if not isinstance(article_id, str) or not isinstance(sha, str) or not HEX.fullmatch(sha):
                raise ValueError("Invalid article SHA-256 provenance")
            if article_id in article_hashes and article_hashes[article_id] != sha:
                raise ValueError("Same article ID has different input content")
            article_hashes[article_id] = sha
        original = Native(str(source))
        _assert_restored(original, data)
        if baseline is None:
            baseline = data["scratch.json"]
            agent = original
        elif data["scratch.json"] != baseline:
            raise ValueError("Incompatible agent scratch memory")
        local = {}
        local_fingerprints = {}
        local_observations = {article_id: [] for article_id in article_map}
        seen_units = set()
        for node in data["memory_stream/nodes.json"]:
            row = copy.deepcopy(node)
            row["created"] += offset
            row["last_retrieved"] += offset
            fp = _fingerprint(row, local_fingerprints)
            old_id = row["node_id"]
            if row["node_type"] == "observation":
                if source_time_basis == "archive_article_order":
                    match = re.match(
                        r"\[source=(\d+) unit=(\d+) date=[^\]\n]* time=(\d+) "
                        r"sha256=([0-9a-f]{64}) chars=\d+:\d+ bytes=\d+:\d+\]\n",
                        row["content"])
                    if not match:
                        raise ValueError("Observation lacks exact unit provenance")
                    article_id, unit, global_time, article_sha = match.groups()
                    if (article_id not in article_map or article_map[article_id] != article_sha
                            or int(global_time) != int(article_id) * 100000 + int(unit)
                            or row["created"] != int(global_time)):
                        raise ValueError("Observation unit time or article SHA-256 differs")
                    key = (article_id, int(unit))
                    if key in seen_units:
                        raise ValueError("Duplicate article unit in one native state")
                    seen_units.add(key)
                else:
                    match = re.match(r"\[原文 ([^\]|\s]+) \|", row["content"])
                    if not match or match.group(1) not in article_map:
                        raise ValueError("Observation has no matching article provenance")
                    article_id = match.group(1)
                local_observations[article_id].append(fp)
            if fp in fingerprints:
                new_id = fingerprints[fp]
            else:
                new_id = len(nodes)
                row["node_id"] = new_id
                pointer = row["pointer_id"]
                row["pointer_id"] = ([local[p] for p in pointer] if isinstance(pointer, list)
                                     else local[pointer] if pointer is not None else None)
                nodes.append(row)
                fingerprints[fp] = new_id
            local[old_id], local_fingerprints[old_id] = new_id, fp
            origins.setdefault(str(new_id), []).append({"state": str(source), "node_id": old_id})
        for content, vector in data["memory_stream/embeddings.json"].items():
            if content in embeddings and embeddings[content] != vector:
                raise ValueError("Conflicting vector for identical memory content")
            embeddings[content] = vector
        for article_id, parts in local_observations.items():
            if not parts:
                raise ValueError("Declared article has no observation")
            signature = sorted(parts)
            if article_id in article_observations and article_observations[article_id] != signature:
                raise ValueError("Same article has different immutable learned state")
            article_observations[article_id] = signature
    if identity["agent_config"].get("article_hashes") != article_hashes:
        raise ValueError("Target identity must include exactly the merged article SHA-256 union")
    agent.memory_stream = type(agent.memory_stream)(nodes, embeddings)
    state = commit_state(agent, Native, target_root, identity)
    return state, origins
