"""Independent chat ownership; shared knowledge is read from Git snapshots."""
from contextlib import closing
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import tempfile
import os

LOCAL = ".project-local.json"


def load(root):
    path = Path(root) / LOCAL
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def identity(role):
    name = re.sub(r"\s+", "", role)
    for kind, pattern, label in (("rolling", r"(?:滚雪球|rolling-?)(\d+)", "滚雪球"),
                                  ("researcher", r"(?:研究者|researcher-?)(\d+)", "研究者")):
        match = re.fullmatch(pattern, name)
        if match and int(match[1]) > 0:
            return dict(kind=kind, number=int(match[1]), role=label + str(int(match[1])))
    if name in ("研究协调者", "协调者", "coordinator"):
        return dict(kind="coordinator", number=0, role="研究协调者")
    raise ValueError("身份为滚雪球N、研究者N或研究协调者")


def activate(root, role, researchers):
    profile = identity(role)
    if profile["kind"] == "researcher" and profile["number"] > researchers:
        raise ValueError("研究者编号超出配置")
    path = Path(root) / LOCAL
    old = load(root)
    if old is not None and old != profile:
        raise ValueError(f"此检出属于{old['role']}；其他身份使用自己的检出")
    path.write_text(json.dumps(profile, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return profile


def check_role(root, role):
    profile = load(root)
    if profile and profile != identity(role):
        raise ValueError(f"此检出属于{profile['role']}，请从本人入口接续")


def state_path(root):
    root = Path(root)
    profile = load(root)
    if not profile or profile["kind"] == "rolling":
        return root / "research/state.sqlite"
    stream = f"researcher-{profile['number']}" if profile["kind"] == "researcher" else "coordinator"
    return root / "research/streams" / stream / "state.sqlite"


def snapshots(root):
    root = Path(root)
    paths = [("research", root / "research/state.sqlite")]
    paths.extend(("research/" + p.parent.name, p) for p in sorted((root / "research/streams").glob("*/state.sqlite")))
    return [(name, path) for name, path in paths if path.is_file()]


def partition(root):
    profile = load(root)
    return profile if profile and profile["kind"] in ("researcher", "coordinator") else None


def owners(root, researchers):
    baseline = Path(root) / "research/state.sqlite"
    if not baseline.is_file():
        return {}
    with closing(sqlite3.connect(baseline.resolve().as_uri() + "?mode=ro", uri=True)) as db:
        if not db.execute("SELECT 1 FROM sqlite_master WHERE name='inputs'").fetchone():
            return {}
        return {ref: (task - 1) % researchers + 1 for task, ref in db.execute(
            "SELECT task,ref FROM inputs WHERE primary_batch=1")}


def owner(key, researchers, assigned):
    return assigned.get(key, int.from_bytes(hashlib.sha256(key.encode()).digest()[:8], "big") % researchers + 1)


def prepare_state(root):
    """Copy existing task histories into disjoint streams; keep the baseline intact."""
    root = Path(root)
    profile = partition(root)
    if profile is None:
        return
    target = state_path(root)
    if target.exists():
        return
    count = json.loads((root / "workspace.json").read_text())["researchers"]
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, name = tempfile.mkstemp(dir=target.parent, suffix=".sqlite")
    os.close(fd)
    try:
        with closing(sqlite3.connect(root / "research/state.sqlite")) as source, closing(sqlite3.connect(name)) as db:
            source.backup(db)
            with db:
                db.execute("PRAGMA foreign_keys=ON")
                keep = [row[0] for row in db.execute("SELECT id FROM task")
                        if profile["kind"] == "researcher" and (row[0] - 1) % count + 1 == profile["number"]]
                db.execute("CREATE TEMP TABLE keep(id INTEGER PRIMARY KEY)")
                db.executemany("INSERT INTO keep VALUES (?)", [(n,) for n in keep])
                if db.execute("SELECT 1 FROM sqlite_master WHERE name='feedback'").fetchone():
                    db.execute("DELETE FROM feedback WHERE trial IN (SELECT id FROM trial WHERE task NOT IN keep)")
                    db.execute("DELETE FROM trial WHERE task NOT IN keep")
                for table in ("publication", "event", "inputs"):
                    db.execute(f"DELETE FROM {table} WHERE task NOT IN keep")
                db.execute("DELETE FROM task WHERE id NOT IN keep")
                db.execute("CREATE TABLE project_partition(slot INTEGER NOT NULL, slots INTEGER NOT NULL)")
                db.execute("INSERT INTO project_partition VALUES (?,?)", (profile["number"], count))
            if db.execute("PRAGMA foreign_key_check").fetchall():
                raise ValueError("研究分库外键校验失败")
        # A simultaneous local bootstrap may have finished first.
        try:
            os.link(name, target)
        except FileExistsError:
            pass
    finally:
        Path(name).unlink(missing_ok=True)


def save_paths(root):
    profile = load(root)
    if not profile:
        return []
    root = Path(root).resolve()
    repo = next((p for p in root.parents if (p / ".git").exists()), None)
    prefix = root.relative_to(repo).as_posix() if repo else root.name
    if profile["kind"] == "rolling":
        return [f"{prefix}/lanes/rolling-{profile['number']}"]
    stream = f"researcher-{profile['number']}" if profile["kind"] == "researcher" else "coordinator"
    paths = [f"research/streams/{stream}", f"research/workspaces/{stream}"]
    return [f"{prefix}/{path}" for path in paths if (root/path).is_dir() and any(p.is_file() for p in (root/path).rglob("*"))]
