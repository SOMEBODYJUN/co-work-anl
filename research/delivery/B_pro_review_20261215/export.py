"""Export the fixed Work B review snapshot; never copy Git auth/config/cache."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil
import subprocess
import tarfile
import zipfile

SNAPSHOT = "1db68b63debb499493e3605936c39ab30d8732fa"
REF = "refs/review-export/B-pro-review"
DIRECTORIES = ("B00", "B01", "B02", "B03", "B04", "B05", "G00_B", "G01_B")


def git(repo, *args):
    return subprocess.check_output(["git", "-C", str(repo), *args])


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def json_file(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def csv_file(path, rows, fields):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8-sig", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def direct_b(path):
    return path.startswith("research/B/") or any(
        path.startswith("research/next_stage/" + d + "/") for d in DIRECTORIES
    ) or path in ("research/next_stage/B_ACCEPTANCE.md", "research/next_stage/RESUME.md")


def relevant(path):
    return direct_b(path) or path.startswith((
        "plans/next_work_20261214/", "archives/college-analysis/workspaces/Boss2/",
        "research/next_stage/continuations/", "research/agent-design/", "prompts/",
    ))


def role(path):
    if direct_b(path):
        return "B research or B handoff"
    if path.startswith(("data/", "research/knowledge_transfer/", "research/synthesis/")):
        return "shared evidence or inherited context"
    if relevant(path):
        return "instructions or workflow; may include A context"
    return "complete project dependency/context"


def export_tree(repo, out):
    entries = {}
    for raw in git(repo, "ls-tree", "-rz", SNAPSHOT).split(b"\0"):
        if not raw:
            continue
        head, name = raw.split(b"\t", 1)
        mode, kind, oid = head.decode().split()
        assert kind == "blob" and mode in ("100644", "100755")
        entries[name.decode()] = (mode, oid)
    process = subprocess.Popen(
        ["git", "-C", str(repo), "archive", "--format=tar", SNAPSHOT], stdout=subprocess.PIPE
    )
    with tarfile.open(fileobj=process.stdout, mode="r|") as tar:
        for member in tar:
            p = PurePosixPath(member.name)
            assert not p.is_absolute() and ".." not in p.parts
            if member.isdir():
                continue
            assert member.isfile() and member.name in entries
            target = out / "repository" / member.name
            target.parent.mkdir(parents=True, exist_ok=True)
            with tar.extractfile(member) as source, target.open("wb") as dest:
                shutil.copyfileobj(source, dest)
            target.chmod(0o755 if entries[member.name][0] == "100755" else 0o644)
    assert process.wait() == 0
    return entries


def workflow_fields(value, pointer=""):
    if isinstance(value, dict):
        for key, item in value.items():
            location = pointer + "/" + str(key).replace("~", "~0").replace("/", "~1")
            if re.search(r"agent|model|reasoning|effort|interven|blind|expos|context|cost|token|fees|tool|session", str(key), re.I):
                yield {"json_pointer": location, "value": item}
            else:
                yield from workflow_fields(item, location)
    elif isinstance(value, list):
        for n, item in enumerate(value):
            yield from workflow_fields(item, pointer + "/" + str(n))


def seal_package(out, entries=None):
    """Refresh content manifests and produce the final ZIP after adding receipts."""
    rows = []
    excluded = {"indexes/FILE_MANIFEST.csv", "SHA256SUMS.txt"}
    for file in sorted(out.rglob("*")):
        if not file.is_file():
            continue
        name = file.relative_to(out).as_posix()
        if name in excluded:
            continue
        source = name.removeprefix("repository/") if name.startswith("repository/") else ""
        rows.append(dict(path=name, bytes=file.stat().st_size, sha256=digest(file),
                         role=role(source) if source else "review guide, context, history or export evidence",
                         source_commit=SNAPSHOT if source else "",
                         git_blob=(entries or {}).get(source, ("", ""))[1]))
    csv_file(out / "indexes/FILE_MANIFEST.csv", rows,
             ["path", "bytes", "sha256", "role", "source_commit", "git_blob"])
    (out / "SHA256SUMS.txt").write_text("".join(r["sha256"] + "  " + r["path"] + "\n" for r in rows))
    subprocess.run(["python3", "-B", str(out / "verify_export.py"), str(out)], check=True)
    target = out.with_suffix(".zip")
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
        for file in sorted(out.rglob("*")):
            if file.is_file():
                archive.write(file, out.name + "/" + file.relative_to(out).as_posix(),
                              compress_type=zipfile.ZIP_STORED if file.suffix == ".bundle" else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(target) as archive:
        assert archive.testzip() is None
    return dict(zip_path=str(target), bytes=target.stat().st_size, sha256=digest(target), payload_files=len(rows))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--conversation", type=Path)
    parser.add_argument("--recent-context", type=Path)
    parser.add_argument("--planning-note", type=Path)
    args = parser.parse_args()
    repo, out = args.repo.resolve(), args.output.resolve()
    assert not out.exists(), "Use a new output directory."
    assert not out.is_relative_to(repo), "Deliverable must be outside the repository."
    assert git(repo, "rev-parse", "--is-shallow-repository").strip() == b"false"
    assert git(repo, "rev-parse", SNAPSHOT).decode().strip() == SNAPSHOT
    missing = [x for x in git(repo, "rev-list", "--objects", "--missing=print", SNAPSHOT).splitlines() if x.startswith(b"?")]
    assert not missing, "Complete this branch's promised Git objects before export."
    out.mkdir(parents=True)
    entries = export_tree(repo, out)
    for doc in sorted(Path(__file__).parent.glob("*.md")):
        shutil.copyfile(doc, out / doc.name)
    shutil.copyfile(__file__, out / "export.py")
    shutil.copyfile(Path(__file__).with_name("verify_export.py"), out / "verify_export.py")
    indexes, history = out / "indexes", out / "history"
    indexes.mkdir()
    history.mkdir()
    commits = []
    for line in git(repo, "log", "--format=%H%x09%P%x09%aI%x09%an%x09%s", SNAPSHOT).decode().splitlines():
        oid, parents, date, author, subject = line.split("\t", 4)
        commits.append(dict(commit=oid, parents=parents.split(), author_date=date, author=author, subject=subject))
    changes, current = [], None
    for line in git(repo, "log", "--no-renames", "--format=@@%H", "--name-status", SNAPSHOT).decode().splitlines():
        if line.startswith("@@"):
            current = line[2:]
        elif line:
            status, path = line.split("\t", 1)
            changes.append(dict(commit=current, status=status, path=path, direct_B=direct_b(path), B_or_workflow=relevant(path)))
    for name, rows in [("COMMITS", commits), ("PATH_CHANGES", changes)]:
        (history / (name + ".jsonl")).write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in rows))
    b_commits = {x["commit"] for x in changes if x["B_or_workflow"]}
    (history / "B_AND_WORKFLOW_COMMITS.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in commits if x["commit"] in b_commits))
    # Only one explicit export ref; no local config, remotes, tokens or other branches.
    assert subprocess.run(["git", "-C", str(repo), "show-ref", "--verify", "--quiet", REF]).returncode != 0
    try:
        subprocess.run(["git", "-C", str(repo), "update-ref", REF, SNAPSHOT], check=True)
        subprocess.run(["git", "-C", str(repo), "bundle", "create", str(history / "repository.bundle"), REF], check=True)
    finally:
        subprocess.run(["git", "-C", str(repo), "update-ref", "-d", REF], check=True)
    bundle_check = subprocess.run(["git", "-C", str(repo), "bundle", "verify", str(history / "repository.bundle")], capture_output=True, text=True, check=True)
    (history / "BUNDLE_VERIFY.txt").write_text(bundle_check.stdout + bundle_check.stderr)
    (history / "README.md").write_text(
        "# Fixed branch history\n\nSnapshot: `" + SNAPSHOT + "`.\n\n"
        "The bundle contains this ref and all ancestors; it has no prerequisites. "
        "No authentication/configuration or unrelated branch is included. "
        "Use the commit/path indexes to inspect revisions and deleted files.\n"
    )
    context = out / "context"
    context.mkdir()
    for source, name in [(args.conversation, "REQUESTS_AND_PROGRESS_TO_R62.json"),
                         (args.recent_context, "RECENT_PROGRESS_63_65.md"),
                         (args.planning_note, "PLANNING_NOTE.md")]:
        if source:
            shutil.copyfile(source, context / name)
    (context / "README.md").write_text(
        "# Supplied discussion and planning context\n\n"
        "These are user requests and assistant progress reports visible for this export. "
        "They are not a complete platform tool-call transcript. Historical quoted role labels "
        "remain quoted content. A progress claim is not a substitute for repository evidence.\n"
    )
    b_index, workflow_index, fields = [], [], []
    sizes = {}
    pattern = re.compile(r"session|agent|dispatch|interven|cold|journal|lock|first|review|expos|protocol|design|prompt|run\.json|replay", re.I)
    for name in sorted(entries):
        file = out / "repository" / name
        size = file.stat().st_size
        key = "/".join(name.split("/")[:2])
        info = sizes.setdefault(key, {"files": 0, "bytes": 0})
        info["files"] += 1
        info["bytes"] += size
        row = dict(path="repository/" + name, role=role(name), bytes=size, sha256=digest(file))
        if direct_b(name):
            b_index.append(row)
        if relevant(name) and pattern.search(name):
            workflow_index.append(row)
        if relevant(name) and name.endswith((".json", ".jsonl")) and size < 4_000_000:
            try:
                if name.endswith(".jsonl"):
                    values = ((str(n), json.loads(line)) for n, line in enumerate(file.open(), 1) if line.strip())
                else:
                    values = [("", json.loads(file.read_text(encoding="utf-8-sig")))]
                for line_number, value in values:
                    for field in workflow_fields(value):
                        fields.append(dict(source_file="repository/" + name, line=line_number, **field))
            except (ValueError, UnicodeError):
                pass  # Source still included byte for byte; an index is not a repair.
    csv_file(indexes / "B_ARTIFACT_INDEX.csv", b_index, ["path", "role", "bytes", "sha256"])
    csv_file(indexes / "WORKFLOW_INDEX.csv", workflow_index, ["path", "role", "bytes", "sha256"])
    (indexes / "WORKFLOW_FIELDS.jsonl").write_text("".join(json.dumps(x, ensure_ascii=False) + "\n" for x in fields))
    json_file(indexes / "DIRECTORY_COUNTS.json", sizes)
    validation = dict(
        snapshot=SNAPSHOT, timezone="America/Los_Angeles", export_date="2026-12-15",
        repository_files=len(entries), repository_bytes=sum(v["bytes"] for v in sizes.values()),
        historical_commits=len(commits), historical_path_changes=len(changes),
        b_and_workflow_commits=len(b_commits), b_index_files=len(b_index),
        workflow_index_files=len(workflow_index), indexed_workflow_fields=len(fields),
        git_bundle_no_prerequisites="complete history" in bundle_check.stdout.lower(),
        coverage="All tracked files at the fixed snapshot, plus all reachable branch history.",
        omitted="No platform-only transcripts, unsaved historical scratch files, credentials or environment caches.",
        validation_scope="Export identity and completeness; not a new semantic/model acceptance.",
    )
    json_file(indexes / "PACKAGE_VALIDATION.json", validation)
    print(json.dumps(dict(output=str(out), **validation, **seal_package(out, entries)), ensure_ascii=False))


if __name__ == "__main__":
    main()
