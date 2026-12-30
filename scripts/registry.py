#!/usr/bin/env python3
"""Manage the shared local Skills catalogue without executing imported code."""
from __future__ import annotations
import argparse
import contextlib
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from workstation import Problem, check_private_output, no_links

IDENTIFIER = re.compile(r"[a-z][a-z0-9-]{0,79}\Z")
TYPES = {"skill", "mcp", "cli", "plugin", "workflow", "agent", "web", "desktop"}


class RegistryError(ValueError):
    pass


def regular_path(path):
    try:
        no_links(Path(path).absolute())
    except Problem as exc:
        raise RegistryError(str(exc)) from None


def read_json(path):
    regular_path(path)
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, RecursionError) as exc:
        raise RegistryError(f"Cannot read JSON: {Path(path).name}: {type(exc).__name__}") from exc


def atomic_json(path, value):
    path = Path(path)
    regular_path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, temporary = tempfile.mkstemp(prefix=".pp-", suffix=".tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(value, handle, ensure_ascii=False, indent=2, allow_nan=False)
            handle.write("\n")
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


@contextlib.contextmanager
def locked(path):
    regular_path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    lock = path.with_name(path.name + ".lock")
    try:
        descriptor = os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    except FileExistsError as exc:
        raise RegistryError("Another catalogue writer is active; retry after it finishes") from exc
    try:
        os.close(descriptor)
        yield
    finally:
        lock.unlink(missing_ok=True)


def validate_card(card):
    if not isinstance(card, dict):
        raise RegistryError("Card must be an object")
    if not isinstance(card.get("id"), str) or not IDENTIFIER.fullmatch(card["id"]):
        raise RegistryError("Card id must contain lowercase letters, numbers or hyphens")
    for field in ("name", "description", "category"):
        if not isinstance(card.get(field), str) or not card[field].strip():
            raise RegistryError(f"Card requires {field}")
    if not isinstance(card.get("type"), str) or card["type"] not in TYPES:
        raise RegistryError("Invalid card type")
    if not isinstance(card.get("tags", []), list) or any(not isinstance(x, str) for x in card.get("tags", [])):
        raise RegistryError("tags must be an array of strings")
    path = card.get("path", "")
    if not isinstance(path, str) or (path and (
        re.search(r"[:\\\x00-\x1f]", path) or
        any(not part or part.startswith(".") or part.endswith((".", " ")) for part in path.split("/"))
    )):
        raise RegistryError("Use a relative public document path with forward slashes")
    actions = card.get("actions", [])
    if not isinstance(actions, list):
        raise RegistryError("actions must be an array")
    ids = set()
    for action in actions:
        if not isinstance(action, dict) or not isinstance(action.get("id"), str) or not IDENTIFIER.fullmatch(action["id"]):
            raise RegistryError("Action requires a valid id")
        if action["id"] in ids:
            raise RegistryError("Duplicate action id")
        ids.add(action["id"])
        for field in ("label", "description", "prompt"):
            if not isinstance(action.get(field), str) or not action[field].strip():
                raise RegistryError(f"Action requires {field}")
        command = action.get("command")
        if command is not None and (not isinstance(command, list) or not command or any(not isinstance(x, str) or "\x00" in x for x in command)):
            raise RegistryError("command must be an argument array")
    entries = card.get("entrypoints", {})
    if not isinstance(entries, dict) or any(not isinstance(v, str) for v in entries.values()):
        raise RegistryError("entrypoints must map names to strings")
    return card


def load_registry(path):
    data = read_json(path)
    if not isinstance(data, dict) or data.get("schema_version") != 1 or not isinstance(data.get("capabilities"), list):
        raise RegistryError("Unsupported catalogue format")
    seen = set()
    for card in data["capabilities"]:
        validate_card(card)
        if card["id"] in seen:
            raise RegistryError("Duplicate card id: " + card["id"])
        seen.add(card["id"])
    return data


def search_cards(data, query="", kind=None, category=None):
    words = query.casefold().split()
    ranked = []
    for card in data["capabilities"]:
        if kind and card["type"] != kind:
            continue
        if category and card["category"] != category:
            continue
        text = " ".join([card["id"], card["name"], card["description"], card["category"], *card.get("tags", [])]).casefold()
        if all(word in text for word in words):
            score = sum(3 if word in card["name"].casefold() else 1 for word in words)
            ranked.append((score, card))
    return [card for _, card in sorted(ranked, key=lambda item: (-item[0], item[1]["id"]))]


def register(path, card, replace=False):
    validate_card(card)
    with locked(path):
        data = load_registry(path)
        index = next((i for i, old in enumerate(data["capabilities"]) if old["id"] == card["id"]), None)
        if index is not None:
            if not replace:
                raise RegistryError("Card exists; use --replace for an intentional update")
            data["capabilities"][index] = card
        else:
            data["capabilities"].append(card)
        atomic_json(path, data)
    return {"id": card["id"], "status": "updated" if index is not None else "added"}


def inspect_skill(source):
    regular_path(source)
    source = source.resolve(strict=True)
    if source.is_file():
        if source.name != "SKILL.md":
            raise RegistryError("Select a skill folder or its SKILL.md")
        source = source.parent
    skill_file = source / "SKILL.md"
    regular_path(skill_file)
    if not skill_file.is_file():
        raise RegistryError("Skill requires a regular SKILL.md")
    text = skill_file.read_text(encoding="utf-8-sig")
    fields = {}
    if text.startswith("---\n") or text.startswith("---\r\n"):
        parts = text.split("---", 2)
        if len(parts) == 3:
            for line in parts[1].splitlines():
                match = re.match(r"^(name|description):\s*(.+?)\s*$", line)
                if match and match[2] not in ("|", ">", "|-", ">-"):
                    fields[match[1]] = match[2].strip("\"'")
    files = []

    def fail(exc):
        raise exc

    skip = {".git", "node_modules", ".venv", "__pycache__", ".local", ".state"}
    for folder, dirs, names in os.walk(source, onerror=fail):
        dirs[:] = sorted(d for d in dirs if d.casefold() not in skip)
        for name in dirs:
            regular_path(Path(folder) / name)
        for name in sorted(names):
            item = Path(folder) / name
            regular_path(item)
            if not item.is_file():
                raise RegistryError("Import regular files only")
            lower = name.casefold()
            if (lower in {".env", ".npmrc", ".netrc", "credentials.json", "id_rsa", "id_ed25519"}
                    or lower.startswith((".env.", "service-account"))
                    or lower.endswith((".pem", ".key", ".p12", ".pfx", "token.txt", "token.json"))):
                raise RegistryError("Remove credentials from the skill before importing")
            files.append(item)
    return source, fields, files


def import_skill(registry, source, skill_id=None):
    source, fields, files = inspect_skill(source)
    skill_id = skill_id or fields.get("name", source.name)
    if not IDENTIFIER.fullmatch(skill_id):
        raise RegistryError("Use --id with a lowercase skill identifier")
    root = registry.resolve().parent.parent
    target = root / "skills" / skill_id
    regular_path(target)
    card = {"id": skill_id, "name": fields.get("name", skill_id), "description": fields.get("description", "用户导入的本地 Skill"),
            "type": "skill", "category": "自有学习与技能", "tags": ["用户导入"], "path": f"skills/{skill_id}/SKILL.md",
            "actions": [{"id": "use", "label": "使用此技能", "description": "读取原始 Skill 再按任务使用", "prompt": f"先读取 skills/{skill_id}/SKILL.md，按我的当前任务应用此技能。"}],
            "entrypoints": {"human": f"skills/{skill_id}/SKILL.md", "agent": f"/{skill_id}"}}
    validate_card(card)
    with locked(registry):
        data = load_registry(registry)
        if any(old["id"] == skill_id for old in data["capabilities"]):
            raise RegistryError("Skill id already registered; edit the skill and use register --replace for metadata")
        if target.exists():
            raise RegistryError("Destination exists; no files were overwritten")
        target.parent.mkdir(parents=True, exist_ok=True)
        stage = Path(tempfile.mkdtemp(prefix=".pp-import-", dir=target.parent))
        moved = False
        try:
            for file in files:
                dest = stage / file.relative_to(source)
                dest.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(file, dest)
            stage.rename(target)
            moved = True
            data["capabilities"].append(card)
            atomic_json(registry, data)
        except BaseException:
            if moved:
                shutil.rmtree(target)
            raise
        finally:
            if stage.exists():
                shutil.rmtree(stage)
    return {"id": skill_id, "path": str(target), "status": "imported"}


def sync_skills(registry, target, destination):
    """Copy local Skills; preserve every user-edited destination file."""
    data = load_registry(registry)
    root = registry.resolve().parent.parent
    destination = destination.absolute()
    regular_path(destination)
    check_private_output(destination)
    destination.mkdir(parents=True, exist_ok=True)
    manifest = destination / ".personal-proxy-sync.json"
    with locked(manifest):
        old = read_json(manifest) if manifest.exists() else {"files": {}}
        if not isinstance(old, dict) or not isinstance(old.get("files"), dict):
            raise RegistryError("Invalid synchronization manifest")
        managed = dict(old["files"])
        copied, conflicts = [], []
        for card in data["capabilities"]:
            relative = card.get("path", "")
            if not relative.startswith("skills/") or not relative.endswith("/SKILL.md"):
                continue
            skill = root / relative
            if not skill.is_file():
                raise RegistryError("Missing skill: " + card["id"])
            source, _, files = inspect_skill(skill)
            for file in files:
                name = str(Path(card["id"]) / file.relative_to(source))
                dest = destination / name
                try:
                    regular_path(dest)
                except RegistryError:
                    conflicts.append(name)
                    continue
                body = file.read_bytes()
                digest = hashlib.sha256(body).hexdigest()
                if dest.exists():
                    if not dest.is_file():
                        conflicts.append(name)
                        continue
                    actual = hashlib.sha256(dest.read_bytes()).hexdigest()
                    if actual == digest:
                        # Matching content does not transfer ownership of an existing host file.
                        continue
                    if actual != managed.get(name):
                        conflicts.append(name)
                        continue
                dest.parent.mkdir(parents=True, exist_ok=True)
                descriptor, temporary = tempfile.mkstemp(prefix=".pp-", dir=dest.parent)
                try:
                    with os.fdopen(descriptor, "wb") as handle:
                        handle.write(body)
                    os.replace(temporary, dest)
                finally:
                    if os.path.exists(temporary):
                        os.unlink(temporary)
                managed[name] = digest
                copied.append(name)
        atomic_json(manifest, {"schema_version": 1, "target": target, "files": managed})
    return {"target": target, "destination": str(destination), "copied": copied, "conflicts": conflicts}


def markdown(data):
    lines = ["# Personal Proxy · Skills", "", "此目录由共享注册表导出。命令仅作为入口说明。", ""]
    for card in data["capabilities"]:
        lines.extend([f"## {card['name']} · {card['id']}", "", card["description"], "", f"类型：{card['type']}；用途：{card['category']}；路径：`{card.get('path', '')}`", ""])
        for action in card.get("actions", []):
            lines.append(f"- **{action['label']}**：{action['prompt']}")
        lines.append("")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, help="Explicit catalogue path, including intentional source edits")
    sub = parser.add_subparsers(dest="operation", required=True)
    imp = sub.add_parser("import-skill")
    imp.add_argument("source", type=Path)
    imp.add_argument("--id")
    reg = sub.add_parser("register")
    reg.add_argument("card", type=Path)
    reg.add_argument("--replace", action="store_true")
    exp = sub.add_parser("export")
    exp.add_argument("--format", choices=["json", "markdown"], default="json")
    search = sub.add_parser("search")
    search.add_argument("query", nargs="?", default="")
    search.add_argument("--type", choices=sorted(TYPES))
    search.add_argument("--category")
    sync = sub.add_parser("sync")
    sync.add_argument("--target", required=True, choices=["antigravity", "hermes", "generic"])
    sync.add_argument("--dest", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.registry is None:
            if args.operation in {"import-skill", "register"} and (ROOT / ".git").exists():
                raise RegistryError("请用已部署包 AIOS/workstation/scripts/registry.py 管理个人能力。"
                                    "有意编辑发布目录时显式传入 --registry 路径。")
            args.registry = ROOT / "catalogs/capabilities.json"
        if args.operation == "import-skill":
            result = import_skill(args.registry, args.source, args.id)
        elif args.operation == "register":
            result = register(args.registry, read_json(args.card), args.replace)
        elif args.operation == "sync":
            result = sync_skills(args.registry, args.target, args.dest)
        else:
            data = load_registry(args.registry)
            if args.operation == "search":
                result = search_cards(data, args.query, args.type, args.category)
            elif args.format == "markdown":
                print(markdown(data))
                return 0
            else:
                result = data
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 1 if isinstance(result, dict) and result.get("conflicts") else 0
    except (Problem, ValueError, OSError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
