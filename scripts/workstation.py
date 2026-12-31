"""Personal Proxy bootstrap, source verification and recipe runner. Python 3.10+."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import os
import platform
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
HOST = {"Windows": "windows", "Darwin": "darwin", "Linux": "linux"}.get(platform.system(), "other")
TABLES = {"sources": "catalogs/sources.lock.json", "stations": "catalogs/stations.json",
          "recipes": "configs/recipes.json"}
ROOT_NAMES = {"personal": "Personal", "aios": "AIOS", "tools": "Tools", "sandbox": "Sandbox"}
VARS = {"TOOLS_ROOT", "PERSONAL_ROOT", "AIOS_ROOT", "SOURCE_DIR", "REPO_ROOT", "STATION_DATA", "PYTHON"}
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,95}")
REPO = re.compile(r"https://github\.com/[\w-]+/[\w.-]+", re.ASCII)
SECRET = re.compile(r"(?i)\b(?:github_pat_|gh[pousr]_|sk-(?:proj-)?)[A-Za-z0-9_-]{18,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")


class Problem(Exception):
    """A user-correctable error with no subprocess output or confidential values."""


def check(test, message):
    if not test:
        raise Problem(message)


def read_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8-sig"))
    except (OSError, ValueError, RecursionError):
        raise Problem(f"无法读取或解析 {path.name}") from None


def text(value):
    return isinstance(value, str) and bool(value.strip()) and not re.search(r"[\x00-\x1f]", value)


def strings(items):
    return isinstance(items, list) and all(map(text, items))


def safe_id(value):
    return (text(value) and ID.fullmatch(value) and ".." not in value and not value.endswith(".")
            and not re.fullmatch(r"(?i:CON|AUX|PRN|NUL|COM[0-9]|LPT[0-9])", value.split(".")[0]))


def safe_rel(value):
    return value == "." or (text(value) and all(safe_id(part) for part in value.split("/")))


def checked_url(value):
    if not text(value):
        return False
    try:
        url = urlsplit(value)
        return url.scheme == "https" and bool(url.hostname) and "@" not in url.netloc
    except ValueError:
        return False


def load_tables():
    data = {}
    for kind, filename in TABLES.items():
        block = read_json(ROOT / filename)
        check(isinstance(block, dict) and block.get("schema_version") == 1
              and isinstance(block.get(kind), list), f"{filename} 格式或版本不正确")
        rows = data[kind] = {}
        for n, row in enumerate(block[kind], 1):
            tag = f"{filename} 第 {n} 项"
            check(isinstance(row, dict) and safe_id(row.get("id")), f"{tag} 的 id 无效")
            check(row["id"].lower() not in {k.lower() for k in rows}, f"{tag} 的 id 重复")
            check(not SECRET.search(json.dumps(row)), f"{tag} 疑似含有凭据")
            rows[row["id"]] = row
    for key, row in data["sources"].items():
        repo = row.get("repo")
        check(text(row.get("name")) and text(repo) and REPO.fullmatch(repo)
              and not repo.endswith(("/.", "/..")), f"{key} 的名称或 GitHub 来源无效")
        check(text(row.get("revision")) and re.fullmatch(r"[0-9a-f]{40}", row["revision"])
              and row["revision"] != "0" * 40, f"{key} 需要锁定完整的 Git 提交")
        check(text(row.get("license")) and row.get("proof_urls")
              and strings(row["proof_urls"]) and all(map(checked_url, row["proof_urls"])),
              f"{key} 缺少许可说明或 HTTPS 依据")
    for key, row in data["stations"].items():
        check(all(text(row.get(k)) for k in ("name", "category", "status"))
              and row.get("profile") in ("core", "optional"), f"{key} 的工作站信息无效")
        check(strings(row.get("source_ids")) and set(row["source_ids"]) <= data["sources"].keys(),
              f"{key} 引用了未知源码")
        check(isinstance(row.get("entrypoints"), dict)
              and all(text(row["entrypoints"].get(k)) for k in ("human", "agent"))
              and row.get("local_acceptance") and strings(row["local_acceptance"]),
              f"{key} 缺少人工入口、AI 入口或本机验收")
    for key, row in data["recipes"].items():
        check(safe_id(row.get("source_id")) and row["source_id"] in data["sources"],
              f"{key} 的配方引用了未知源码")
        check(strings(row.get("platforms")) and row["platforms"]
              and set(row["platforms"]) <= {"windows", "linux", "darwin"}
              and safe_rel(row.get("cwd", ".")), f"{key} 的平台或目录不合法")
        check(strings(row.get("requires")) and all(safe_id(s) for s in row["requires"]),
              f"{key} 的前置命令不合法")
        commands = row.get("commands")
        check(isinstance(commands, list) and commands, f"{key} 缺少命令")
        for argv in commands:
            check(strings(argv) and argv, f"{key} 需要非空的命令参数数组")
            check(all(set(re.findall(r"\$\{([^}]*)\}", arg)) <= VARS for arg in argv),
                  f"{key} 含有未知占位符")
    return data


def validate():
    data = load_tables()
    summary = {"status": "valid", **{k: len(rows) for k, rows in data.items()}}
    cards = ROOT / "catalogs/capabilities.json"
    registry = ROOT / "scripts/registry.py"
    no_links(registry)
    check(registry.is_file() and cards.is_file(), "缺少能力注册脚本或能力目录")
    spec = importlib.util.spec_from_file_location("pp_registry", registry)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    try:
        items = module.load_registry(cards)["capabilities"]
    except module.RegistryError:
        raise Problem("能力目录格式不合法或含重复 ID") from None
    for card in items:
        source = card.get("source_id")
        check(source is None or (safe_id(source) and source in data["sources"]),
              f"能力 {card['id']} 引用了未知源码")
        if card.get("path"):
            file = ROOT / card["path"]
            no_links(file)
            check(file.is_file() and file.resolve().is_relative_to(ROOT),
                  f"找不到能力 {card['id']} 引用的本地文件")
    summary["capabilities"] = len(items)
    return summary


def no_links(path):
    """Reject symlinks and Windows reparse points before accessing managed files."""
    for p in (path, *path.parents):
        try:
            st = p.lstat()
        except FileNotFoundError:
            continue
        check(not stat.S_ISLNK(st.st_mode)
              and not getattr(st, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
              f"拒绝通过链接或重解析点访问 {p.name}")


def roots_for(args):
    details = ROOT / ".pp-roots.json"
    if not args.state_root and not any(getattr(args, k + "_root") for k in ROOT_NAMES) and details.exists():
        no_links(details)
        roots = read_json(details)
        check(isinstance(roots, dict) and set(roots) == ROOT_NAMES.keys()
              and all(text(v) and Path(v).is_absolute() for v in roots.values()), "已安装路径记录损坏")
        roots = {k: Path(v) for k, v in roots.items()}
        check(roots["aios"] / "workstation" == ROOT, "工作站位置改变，请从原始检出目录重新初始化")
    else:
        defaults = Path("D:/") if os.name == "nt" else Path.home() / ".local/state/personal-proxy"
        base = Path(args.state_root).expanduser() if args.state_root else defaults
        explicit = [getattr(args, k + "_root") for k in ("personal", "aios", "tools")]
        if not args.state_root and any(explicit):
            check(all(explicit), "请同时指定 personal、aios 和 tools 三个根，或使用 --state-root")
            base = Path(args.aios_root).expanduser().parent
        roots = {k: Path(os.path.abspath(Path(getattr(args, k + "_root") or base / folder).expanduser()))
                 for k, folder in ROOT_NAMES.items()}
    for key, path in roots.items():
        check(path not in (ROOT, path.parent) and not any(path.is_relative_to(other) for k, other in roots.items()
                                                if key != k), "各根目录必须独立，且不能是盘符根目录")
        no_links(path)
        check(not path.exists() or path.is_dir(), f"{key} 已有同名文件")
        check_private_output(path)
    return roots


def check_private_output(path):
    """Keep state out of the distributable checkout, including when called via installed scripts."""
    path = Path(os.path.abspath(path))
    for parent in (path, *path.parents):
        if ((parent / ".git").exists() and (parent / "scripts/workstation.py").is_file()
                and (parent / "catalogs/sources.lock.json").is_file()):
            check(path.relative_to(parent).parts[:1] in {(".state",), (".local",)},
                  "请将个人数据放在工作站仓库外，或使用已忽略的 .state、.local 目录")


PERSONAL = """
Inbox Cognition Projects Study/Courses Study/SelfStudy/Mathematics Study/SelfStudy/Statistics
Study/SelfStudy/AI-ML Study/SelfStudy/Finance Library/Books Library/Papers Library/Datasets
Library/References Library/Templates Life/Health Life/Finance Life/Identity Life/Media
Life/Possessions Life/Devices Life/Records
""".split()
SHARED = "skills plugins mcp workflows agents scripts adapters handbook inventory audits logs".split()
INCLUDE = set(SHARED[:7] + ["catalogs", "configs", "docs", "workstation", "integrations", "patches",
                             "templates", "handbook"])
SKIP_DIRS = {"__pycache__", "node_modules", "dist", "target", "build"}
EXTENSIONS = set(".py .js .mjs .cjs .mts .ts .tsx .jsx .json .md .yaml .yml .ps1 .sh .cmd .bat .toml .html "
                 ".css .svg .rs .lock .patch .diff .example .ini .sql .txt .xml .vue .svelte".split())


def package_files(roots):
    excluded = set(roots.values())
    for name in ("README.md", "AGENTS.md", "WORK_LOG.md", "LICENSE", "pyproject.toml"):
        if (ROOT / name).is_file():
            yield ROOT / name
    for entry in sorted(INCLUDE):
        folder = ROOT / entry
        if not folder.is_dir() or folder in excluded:
            continue
        no_links(folder)
        for path, subdirs, files in os.walk(folder):
            here = Path(path)
            subdirs[:] = sorted(d for d in subdirs if not d.startswith(".") and d not in SKIP_DIRS
                                and here / d not in excluded)
            for subdir in subdirs:
                no_links(here / subdir)
            for name in sorted(files):
                if name.startswith(".") or re.search(r"(?i)token|password|credentials|\.local\.", name):
                    continue
                suffix = Path(name).suffix.lower()
                pet_asset = (here.is_relative_to(ROOT / "integrations/pineapple")
                             and suffix in {".png", ".ico", ".icns"})
                if suffix in EXTENSIONS or pet_asset:
                    yield here / name


def windows_launchers(py, entry):
    # Keep the exact interpreter and entry paths, including separate volumes.
    # Windows PowerShell 5.1 needs a BOM to recognize UTF-8 script literals.
    bootstrap = ROOT / "scripts/bootstrap.ps1"
    no_links(bootstrap)
    _, marker, native = bootstrap.read_text(encoding="utf-8-sig").partition("# Native Python invocation")
    check(marker and native.strip(), "缺少 PowerShell 参数转发脚本")
    ps = ('$ErrorActionPreference = "Stop"\n'
          + "$python = '" + py.replace("'", "''") + "'\n"
          + "$entry = '" + str(entry).replace("'", "''") + "'\n"
          + marker + native)
    yield "tools", "bin/pp.ps1", ps.encode("utf-8-sig")

    # A noninteractive cmd.exe may have no console for chcp. Keep Unicode
    # installation paths out of batch source, using the Unicode %~dp0 instead.
    target = str(entry).replace("%", "%%")
    if not target.isascii():
        relay = f"import runpy\nrunpy.run_path({ascii(str(entry))}, run_name='__main__')\n"
        yield "tools", "bin/pp-entry.py", relay.encode("ascii")
        target = r"%~dp0pp-entry.py"
    batch = '@echo off\r\nsetlocal DisableDelayedExpansion\r\n'
    if not py.isascii():
        batch += ('set "pp_cp="\r\n'
                  'for /f "tokens=2 delims=:" %%i in (\'chcp\') do set "pp_cp=%%i"\r\n'
                  'if defined pp_cp chcp 65001 >nul\r\n')
    batch += f'"{py.replace("%", "%%")}" -I -X utf8 "{target}" %*\r\n'
    batch += 'set "pp_result=%errorlevel%"\r\n'
    if not py.isascii():
        batch += 'if defined pp_cp chcp %pp_cp% >nul\r\n'
    batch += 'exit /b %pp_result%\r\n'
    yield "tools", "bin/pp.cmd", batch.encode("utf-8")


def payload(roots):
    entry = roots["aios"] / "workstation/scripts/workstation.py"
    py = sys.executable
    if os.name == "nt":
        yield from windows_launchers(py, entry)
    else:
        wrapper = f'#!/bin/sh\nexec {shlex.quote(py)} -I -X utf8 {shlex.quote(str(entry))} "$@"\n'
        yield "tools", "bin/pp", wrapper.encode()
    yield "aios", "workstation/.pp-roots.json", json.dumps(roots, default=str).encode()
    for file in package_files(roots):
        no_links(file)
        rel = file.relative_to(ROOT)
        check(file.is_file(), f"不支持特殊文件 {rel}")
        b = file.read_bytes()
        check(not SECRET.search(b.decode("utf-8", errors="ignore")), f"包内文件疑似含有凭据 {rel}")
        yield "aios", f"workstation/{rel.as_posix()}", b
        if rel.parts[0] == "skills" and len(rel.parts) >= 3 and rel.parts[1].startswith("pp-"):
            yield "aios", rel.as_posix(), b
        elif rel.as_posix() == "adapters/pp_mcp.py":
            # Resolve catalogue and imports from the installed package.
            yield "aios", rel.as_posix(), (
                'import runpy\nfrom pathlib import Path\n'
                'target = Path(__file__).resolve().parents[1] / "workstation/adapters/pp_mcp.py"\n'
                'runpy.run_path(str(target), run_name="__main__")\n').encode()
        elif rel.parts[0] in {"workflows", "agents", "adapters", "handbook", "plugins", "mcp"}:
            yield "aios", rel.as_posix(), b
        elif rel.as_posix() == "docs/installation.md":
            yield "aios", "handbook/pp-installation.md", b


def atomic_write(dest, content, executable=False):
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=dest.parent, delete=False) as out:
        tmp = Path(out.name)
        try:
            out.write(content)
            out.close()
            if executable:
                tmp.chmod(0o755)
            tmp.replace(dest)
        finally:
            tmp.unlink(missing_ok=True)


def init(roots):
    folders = ([roots["personal"] / d for d in PERSONAL] + [roots["aios"] / d for d in SHARED]
               + [roots["tools"] / d for d in ("bin", "packages")] + [roots["sandbox"]])
    ledger = roots["aios"] / "inventory/pp-managed-v1.json"
    no_links(ledger)
    manifest = read_json(ledger) if ledger.exists() else {"version": 1, "files": {}}
    check(isinstance(manifest, dict) and manifest.get("version") == 1
          and isinstance(manifest.get("files"), dict), "受管文件清单损坏，未继续部署")
    owned = manifest["files"]
    changed, conflicts, seen = [], [], set()
    for folder in folders:
        no_links(folder)
        check(not folder.exists() or folder.is_dir(), f"目录被文件占用 {folder.name}")
    for root, rel, content in payload(roots):
        key = root + "/" + rel
        check(key.casefold() not in seen, f"包内路径重复 {rel}")
        seen.add(key.casefold())
        dest = roots[root] / rel
        no_links(dest)
        new = hashlib.sha256(content).hexdigest()
        if dest.exists():
            if not dest.is_file() or key not in owned:
                conflicts.append(key)
                continue
            current = hashlib.sha256(dest.read_bytes()).hexdigest()
            if current != owned[key]:
                conflicts.append(key)
                continue
            if current == new:
                continue
        changed.append((dest, content, key, new))
    for folder in folders:
        folder.mkdir(parents=True, exist_ok=True)
    for dest, content, key, new in changed:
        atomic_write(dest, content, key == "tools/bin/pp" or key.endswith(".sh"))
        owned[key] = new
    if changed or not ledger.exists():
        atomic_write(ledger, json.dumps(manifest, indent=2, sort_keys=True).encode())
    entry = roots["aios"] / "workstation/scripts/workstation.py"
    return {"status": "conflict" if conflicts else "ready", "entry": str(entry),
            "argv": [sys.executable, "-I", "-X", "utf8", str(entry)], "roots": roots,
            "written": len(changed), "preserved": conflicts, "manifest": str(ledger)}


def environment():
    # Never forward an ambient repository context or application secrets to downloaded builds.
    env = {k: v for k, v in os.environ.items() if not re.search(
        r"(?i)^GIT_|TOKEN|PASSWORD|SECRET|CREDENTIAL|PRIVATE_KEY|API_?KEY|AUTH|PYTHON(PATH|HOME)|^NPM_CONFIG_", k)}
    env.update(GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0",
               GIT_LFS_SKIP_SMUDGE="1", PYTHONNOUSERSITE="1")
    if env.get("SSL_CERT_FILE"):
        env["GIT_SSL_CAINFO"] = env["SSL_CERT_FILE"]
    return env


def git(path, *argv):
    cmd = [executable("git") or "git", "-c", "core.hooksPath=" + os.devnull, "-c", "core.fsmonitor=false", *argv]
    p = subprocess.run(cmd, cwd=path, env=dict(environment(), GIT_ALLOW_PROTOCOL="https"),
                       stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=600)
    check(p.returncode == 0, f"git {argv[0]} 失败，退出码 {p.returncode}。请检查网络、版本和目录权限")
    return p.stdout.decode(errors="replace").strip()


def verify_checkout(path, row):
    key = row["id"]
    no_links(path / ".git")
    check((path / ".git").is_dir(), f"{key} 路径被其他文件或文件夹占用")
    check(git(path, "remote", "get-url", "origin") == row["repo"], f"{key} 的来源地址不同")
    check(git(path, "rev-parse", "--verify", "HEAD") == row["revision"], f"{key} 本地版本与锁不符")
    check(not git(path, "status", "--porcelain=v1", "--untracked-files=all"),
          f"{key} 含有本地修改或未跟踪文件，已保留现场")


def fetch(roots, row):
    key, revision = row["id"], row["revision"]
    target = roots["tools"] / "packages" / key
    no_links(target)
    if target.exists():
        verify_checkout(target, row)
        status = "verified"
    else:
        target.parent.mkdir(parents=True, exist_ok=True)
        with tempfile.TemporaryDirectory(prefix=f".{key}-", dir=target.parent) as tmp:
            stage = Path(tmp) / "checkout"
            stage.mkdir()
            git(stage, "init", "--quiet")
            git(stage, "remote", "add", "origin", row["repo"])
            git(stage, "fetch", "--depth=1", "--no-tags", "origin", revision)
            check(git(stage, "rev-parse", "--verify", "FETCH_HEAD^{commit}") == revision,
                  f"{key} 远端返回的提交与锁不符")
            git(stage, "checkout", "--quiet", "--detach", revision)
            verify_checkout(stage, row)
            check(not target.exists(), f"{key} 目录已被其他进程占用")
            stage.rename(target)
        status = "fetched"
    return {"status": status, "id": key, "revision": revision, "path": target}


def executable(name):
    if name in {"python", "python3"}:
        return sys.executable
    if os.name == "nt":
        local = Path(os.getenv("LOCALAPPDATA", Path.home() / "AppData/Local"))
        pf = Path(os.getenv("ProgramFiles", "C:/Program Files"))
        native = {"node": pf / "nodejs/node.exe", "npm": pf / "nodejs/npm.cmd",
                  "git": pf / "Git/cmd/git.exe", "agy": local / "agy/bin/agy.exe",
                  "adb": local / "Android/Sdk/platform-tools/adb.exe",
                  "uv": Path.home() / ".local/bin/uv.exe"}
        if name in native and native[name].is_file():
            return str(native[name])
    return shutil.which(name)


def run_recipe(roots, row, source, apply):
    key = source["id"]
    path = roots["tools"] / "packages" / key
    cwd = path / row.get("cwd", ".")
    state = roots["aios"] / "state" / key
    values = dict(TOOLS_ROOT=roots["tools"], PERSONAL_ROOT=roots["personal"], AIOS_ROOT=roots["aios"],
                  PYTHON=sys.executable, SOURCE_DIR=path, REPO_ROOT=ROOT, STATION_DATA=state)

    def expand(arg):
        return re.sub(r"\$\{([^}]+)\}", lambda m: str(values[m[1]]), arg)

    commands = [[expand(arg) for arg in argv] for argv in row["commands"]]
    missing = [v for v in dict.fromkeys(["git", *row["requires"]]) if not executable(v)]
    supported = HOST in row["platforms"]
    result = {"id": row["id"], "status": "preview", "source": key, "revision": source["revision"],
              "platforms": row["platforms"], "supported": supported, "requires": row["requires"],
              "missing": missing, "cwd": cwd, "data": state, "commands": commands, "notes": row.get("notes")}
    if not apply:
        return result
    check(supported, f"当前平台 {HOST} 不适用，未执行")
    check(not missing, "缺少前置命令 " + ", ".join(missing))
    no_links(state)
    fetch(roots, source)
    no_links(cwd)
    check(cwd.is_dir() and cwd.resolve().is_relative_to(path.resolve()), "源码工作目录不存在或越界")
    state.mkdir(parents=True, exist_ok=True)
    for step, argv in enumerate(commands, 1):
        command = argv[0]
        if "/" in command or "\\" in command:
            exe = Path(command)
            if not exe.is_absolute():
                exe = cwd / exe
            check(exe.is_file(), f"第 {step} 步找不到指定程序")
        else:
            exe = executable(command)
            check(exe, f"第 {step} 步缺少命令 {command}")
        p = subprocess.run([str(exe), *argv[1:]], cwd=cwd, env=environment(), shell=False, timeout=1800,
                           stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        check(p.returncode == 0, f"{row['id']} 第 {step} 步失败，退出码 {p.returncode}，其余步骤未执行")
    result.update(status="executed", steps=len(commands), local_acceptance="pending")
    return result


def doctor(roots):
    commands = ("git gh node npm pnpm uv python pwsh winget wsl docker agy adb rclone gcloud gwscli "
                "cargo rustc ffmpeg").split()
    result = {"host": HOST, "python_version": platform.python_version(),
              "roots": {k: {"path": v, "exists": v.is_dir()} for k, v in roots.items()},
              "tools": {k: executable(k) for k in commands},
              "not_checked": ["账号及权益", "外网连接", "设备授权", "原生桌面界面"]}
    if os.name == "nt":
        result["host_python314"] = Path("C:/Python314/python.exe").is_file()
    return result


def catalog(data, query="", profile="all"):
    items = []
    for station in data["stations"].values():
        if profile == "core" and station["profile"] != profile:
            continue
        ids = station["source_ids"]
        recipes = [{"id": r["id"], "platforms": r["platforms"], "requires": r["requires"]}
                   for r in data["recipes"].values() if r["source_id"] in ids]
        record = dict(station, recipes=recipes)
        haystack = json.dumps(record, ensure_ascii=False).casefold() + " ".join(
            data["sources"][s]["name"].casefold() for s in ids)
        if all(term in haystack for term in query.casefold().split()):
            items.append(record)
    return items


def parser():
    p = argparse.ArgumentParser(description="Personal Proxy · 工作站部署与验证")
    sub = p.add_subparsers(dest="action", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--json", action="store_true", help="输出机器可读 JSON")
    common.add_argument("--state-root", help="四个根目录的上级路径")
    for key in ROOT_NAMES:
        common.add_argument(f"--{key}-root")
    for action in ("validate", "init", "doctor", "catalog", "search", "plan", "fetch", "run-recipe"):
        cmd = sub.add_parser(action, parents=[common])
        if action == "plan":
            cmd.add_argument("--profile", choices=["core", "all"], default="core")
        if action == "search":
            cmd.add_argument("query", nargs="+")
        if action in {"fetch", "run-recipe"}:
            cmd.add_argument("id")
        if action == "run-recipe":
            cmd.add_argument("--apply", action="store_true", help="按锁拉取源码并实际执行")
    return p


def execute(args):
    action = args.action
    if action == "doctor":
        return doctor(roots_for(args))
    if action == "init":
        required = [*TABLES.values(), "catalogs/capabilities.json", "scripts/registry.py"]
        missing = [f for f in required if not (ROOT / f).is_file()]
        if missing:
            return {"status": "partial", "missing": missing, "written": 0}
        validate()
        return init(roots_for(args))
    if action == "validate":
        return validate()
    data = load_tables()
    if action in ("catalog", "search", "plan"):
        profile = getattr(args, "profile", "all")
        items = catalog(data, " ".join(getattr(args, "query", [])), profile)
        return {"profile": profile, "stations": items, "count": len(items)}
    if action == "fetch":
        check(args.id in data["sources"], "未找到对应源码 ID")
        return fetch(roots_for(args), data["sources"][args.id])
    check(args.id in data["recipes"], "未找到对应配方 ID")
    row = data["recipes"][args.id]
    return run_recipe(roots_for(args), row, data["sources"][row["source_id"]], args.apply)


def main():
    args = parser().parse_args()
    try:
        result = execute(args)
    except (Problem, OSError, subprocess.TimeoutExpired) as exc:
        msg = str(exc) if isinstance(exc, Problem) else f"操作失败 {type(exc).__name__}"
        print(json.dumps({"status": "error", "error": msg}, ensure_ascii=False) if args.json else msg,
              file=sys.stdout if args.json else sys.stderr)
        return 1
    if args.json or args.action not in ("catalog", "search", "plan"):
        print(json.dumps(result, ensure_ascii=False, default=str, indent=None if args.json else 2))
    else:
        for s in result["stations"]:
            print(f"{s['id']} · {s['name']} [{s['profile']}] {s['status']}")
            print(f"  人工  {s['entrypoints']['human']}\n  AI    {s['entrypoints']['agent']}")
            if args.action == "plan":
                print("  源码 ", ", ".join(s["source_ids"]) or "无需拉取")
                print("  配方 ", ", ".join(r["id"] for r in s["recipes"]) or "使用原生入口")
                print("  验收 ", " / ".join(s["local_acceptance"]))
        print(f"共 {result['count']} 项")
    return 2 if result.get("status") in {"conflict", "partial"} else 0


if __name__ == "__main__":
    raise SystemExit(main())
