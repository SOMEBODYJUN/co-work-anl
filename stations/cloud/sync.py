"""Selective exchange of small handoffs via the bundled rclone. Python 3.12 + stdlib."""
import argparse
from contextlib import contextmanager
from datetime import datetime
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import uuid


LIMIT = 256 * 1024
DRAFT = Path(__file__).with_name("handoff.md").read_text(encoding="utf-8-sig").strip()
# Allow only deliberate, flat, Windows-safe exports. No executable skill bundles.
EXPORT = re.compile(r"(?:task|note|method)-[\w\u3400-\u9fff][\w\u3400-\u9fff() -]{0,71}\.(?:md|txt)")
PRIVATE = re.compile(
    r"token|cookie|password|passwd|secret|credential|api[ _-]?key|oauth|private[ _-]?key|"
    r"\.env|id_rsa|venv|node_modules|(?:^|[- _])(?:build|dist|models?|weights)(?:[- _.]|$)|"
    r"密码|口令|密钥|令牌|凭据|验证码|身份证|银行卡|账单|病历|微信|K70[ _-]*PRO", re.I)
# Supplementary tripwire, not permission to export personal data.
SECRET = re.compile(
    r"(?i)-----BEGIN [ A-Z0-9-]*PRIVATE KEY-----|\b(?:bearer|basic)\s+[a-z0-9._+/=-]{8,}|"
    r"(?:password|passwd|token|secret|session(?:id)?|authorization|cookie|api[ _-]?key|"
    r"private[ _-]?key|密码|口令|密钥|令牌|凭据|验证码|身份证(?:号)?|银行卡(?:号)?)"
    r"""['"\s]*[:=：]|(?:https?|ftp)://[^/\s]+:[^/\s]+@|"""
    r"\b(?:gh[pousr]_|github_pat_|sk-|AKIA|AIza|ya29\.|1//|xox[baprs]-|eyJ)[\w./-]{10,}|"
    r"\b[a-z0-9_-]{36,}\b")
LABELS = {
    "upload": "上传", "download": "取回", "conflict": "两端保留，请合并",
    "missing": "单侧缺失，保留另一端", "foreign": "仅本机可选定发布，忽略云端孤本",
    "blocked": "不合规或疑似敏感，未传输",
}
REMOTE = "ppdrive:"


class Halt(Exception):
    """A message safe to display without file contents, raw rclone output or credentials."""


def now():
    return datetime.now().astimezone().isoformat(timespec="seconds")


def write(path, data):
    # Put the replacement on the same volume. A killed process cannot truncate a baseline.
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        tmp.write(json.dumps(data, ensure_ascii=False, indent=2).encode("utf-8"))
        tmp.flush()
        os.fsync(tmp.fileno())
    os.replace(tmp.name, path)


def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


@contextmanager
def lock(home):
    # OS-released lock also serializes manual invocations and Task Scheduler.
    with (home / "sync.lock").open("a+b") as stream:
        stream.seek(0)
        try:
            if os.name == "nt":
                import msvcrt
                msvcrt.locking(stream.fileno(), msvcrt.LK_NBLCK, 1)
            else:
                import fcntl
                fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise Halt("已有交接操作在进行。请稍后再试。") from None
        yield


def plain(path):
    """No scanning through aliases, junctions, the phone backup or vault parents."""
    if not path.is_absolute() or ".." in path.parts or str(path).startswith(("\\\\", "//")):
        raise Halt("使用本机绝对路径。")
    for part in (*reversed(path.parents), path):
        if part.name.casefold() in {"qrxnote", "k70 pro", ".obsidian", ".venv", "venv313"}:
            raise Halt("受保护目录不允许用作交接区。")
        if part.is_symlink() or part.is_junction():
            raise Halt("交接路径不允许链接或目录联接。")
    return path


def checked_root(path, create=False):
    if plain(path).name != "CloudExchange" or len(path.parts) < 3:
        raise Halt("只接受独立的 CloudExchange 目录。")
    if create:
        if path.exists() and next(path.iterdir(), None) is not None:
            raise Halt("首次配置需要独立的空交接目录，原有文件已保留。")
        path.mkdir(parents=True, exist_ok=True)
    if not path.is_dir() or (path / ".obsidian").exists():
        raise Halt("交接目录不存在或属于笔记库。请先核对路径。")
    return path


def approved(name):
    return bool(EXPORT.fullmatch(name) and not PRIVATE.search(name))


def permitted(data):
    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return False
    return (0 < len(data) <= LIMIT and bool(text.strip()) and "\x00" not in text
            and text.replace("\r\n", "\n").strip() != DRAFT and not SECRET.search(text))


def digest(data):
    # Drive exposes md5 for ordinary files. Used for change detection only.
    return hashlib.md5(data, usedforsecurity=False).hexdigest()


def content(path):
    plain(path)
    file = path.lstat()
    if not stat.S_ISREG(file.st_mode) or file.st_nlink != 1 or not 0 < file.st_size <= LIMIT:
        return None
    with path.open("rb") as stream:
        if not os.path.samestat(file, os.fstat(stream.fileno())):
            raise Halt("读取时文件被替换。请重新预览。")
        data = stream.read(LIMIT + 1)
    return data if permitted(data) else None


def local_listing(root, only=None):
    checked_root(root)
    files = {}
    skipped = 0
    for path in root.iterdir():
        if (only and path.name.casefold() != only.casefold()) or not approved(path.name):
            skipped += 1
            continue
        if path.is_symlink() or path.is_junction():
            files[path.name] = None
            continue
        data = content(path)
        files[path.name] = digest(data) if data else None
    return files, skipped


class Rclone:
    def __init__(self, program, conf=None, folder=None):
        if not program.is_absolute() or not program.is_file():
            raise Halt("请使用装配好的 rclone 绝对路径。")
        # Rclone documents an empty config as memory-only on every platform.
        # Python's lower-case Windows "nul" is not Go's case-sensitive "NUL".
        self.argv = [str(program), "--config", str(conf) if conf else "",
                     "--ask-password=false", "--retries=1", "--timeout=45s",
                     "--contimeout=15s", "--drive-skip-shortcuts", "--drive-skip-gdocs",
                     "--log-level=ERROR"]
        if folder:
            if not re.fullmatch(r"[A-Za-z0-9_-]{8,160}", folder):
                raise Halt("请检查绑定的 Drive 目录。")
            self.argv += ["--drive-root-folder-id", folder]

    def __call__(self, *args, timeout=180):
        # Do not inherit arbitrary remotes, filters, logs, RC endpoints or link options.
        env = {k: v for k, v in os.environ.items() if not k.upper().startswith("RCLONE_")}
        result = subprocess.run([*self.argv, *map(str, args)], env=env, timeout=timeout,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.DEVNULL, check=False)
        if result.returncode:
            raise Halt(f"rclone {args[0]} 失败（{result.returncode}）。检查网络、授权、空间和目录后重试。")
        return result.stdout

    def listing(self, base):
        entries = json.loads(self("lsjson", base, "--max-depth=1", "--hash-type=md5",
                                  "--no-mimetype", "--no-modtime"))
        files = {}
        skipped = 0
        for entry in entries:
            name = entry["Path"]
            if not approved(name):
                skipped += 1
                continue
            if name in files:
                raise Halt("Drive 有同名副本。请先在原生网页核对并改名。")
            value = entry.get("Hashes", {}).get("md5")
            files[name] = (value if not entry["IsDir"] and 0 < entry["Size"] <= LIMIT
                           and value and re.fullmatch(r"[0-9a-f]{32}", value) else None)
        return files, skipped


def setup(args):
    old = read(args.config) if args.config.exists() else None
    local = args.local
    peer = args.peer
    if not local or local == peer:
        raise Halt("请指定本机专用交接目录。")
    roots = [local, peer] if peer else [local]
    for path in roots:
        plain(path)
        if args.config.is_relative_to(path) or path.is_relative_to(args.config.parent):
            raise Halt("状态与交接区须独立存放。")
    if peer and (peer.is_relative_to(local) or local.is_relative_to(peer)):
        raise Halt("两个交接区不能重叠。")
    pair = {"local": str(local), "peer": str(peer) if peer else None}
    if old and any(old[k] != v for k, v in pair.items()):
        raise Halt("已绑定其他交接目录。此次装配不会改变白名单。")
    for path in roots:
        checked_root(path, create=not old)
    cfg = old or {**pair, "id": uuid.uuid4().hex, "folder": None}
    cfg.update(python=sys.executable, rclone=str(args.rclone))
    tool = Rclone(args.rclone)
    if tool("version").splitlines()[:1] != [b"rclone v1.76.1"]:
        raise Halt("请使用发行中的 rclone 1.76.1。")
    write(args.config, cfg)
    print("已配置隔离测试端。" if peer else "交接区就绪。" +
          ("已绑定 Drive。" if cfg["folder"] else "待本人授权 Drive。"))


def credential(cfg):
    if not re.fullmatch("[0-9a-f]{32}", cfg["id"]):
        raise Halt("请检查本机交接配置。")
    return plain(Path(os.environ["LOCALAPPDATA"]) / "rclone" / f'pp-{cfg["id"]}.conf')


def authorize(args, cfg):
    """A user-owned Desktop client. drive.file cannot read web-created handoffs."""
    if cfg["peer"] or not args.client_json:
        raise Halt("请在本机选择 Google OAuth 桌面客户端 JSON。")
    client = read(args.client_json)["installed"]
    key, secret = client["client_id"], client["client_secret"]
    if (not re.fullmatch(r"[a-zA-Z0-9_-]+\.apps\.googleusercontent\.com", key)
            or not re.fullmatch(r"[A-Za-z0-9_-]{8,256}", secret)):
        raise Halt("请选择有效的 Google OAuth 桌面客户端文件。")
    conf = credential(cfg)
    conf.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=conf.parent) as work:
        draft = Path(work) / "rclone.conf"
        with draft.open("x", encoding="utf-8") as out:
            out.write(f"[ppdrive]\ntype = drive\nscope = drive\nclient_id = {key}\nclient_secret = {secret}\n")
        rc = Rclone(args.rclone, draft)
        print("请核对本人账户。Drive 网页新增文件需要 drive 整盘权限。授权后自动启用每日交接。", flush=True)
        rc("config", "update", "ppdrive", "config_refresh_token=true", "config_is_local=true",
           "--no-output", timeout=600)
        if not cfg["folder"]:
            rc("mkdir", REMOTE + "CloudExchange-" + cfg["id"][:12])
        cfg["folder"] = verify_folder(rc, cfg)
        # Persistently confine this native remote too, including manual rclone use.
        rc("config", "update", "ppdrive", "root_folder_id=" + cfg["folder"],
           "config_refresh_token=false", "--no-output")
        Rclone(args.rclone, draft, cfg["folder"]).listing(REMOTE)
        os.replace(draft, conf)
        write(args.config, cfg)
    print("专用目录 https://drive.google.com/drive/folders/" + cfg["folder"])


def verify_folder(rc, cfg):
    # Server-side exact name and parent filter; never enumerate My Drive.
    folder = "CloudExchange-" + cfg["id"][:12]
    query = (f"name = '{folder}' and 'root' in parents and 'me' in owners "
             "and trashed = false and mimeType = 'application/vnd.google-apps.folder'")
    items = json.loads(rc("backend", "query", REMOTE, query)) or []
    if (len(items) != 1 or items[0]["name"] != folder
            or not re.fullmatch(r"[A-Za-z0-9_-]{8,160}", items[0]["id"])
            or (cfg["folder"] and items[0]["id"] != cfg["folder"])):
        raise Halt("交接目录缺失、重名或绑定变更。请核对账户并恢复原目录名称和位置。")
    return items[0]["id"]


def decide(name, local, peer, base):
    if local == peer:
        return "same"
    if not local or not peer:
        if base:
            return "missing"
        if local:
            return "upload"
        return "download" if name.startswith("task-") else "foreign"
    if peer == base:
        return "upload"
    if local == base and name.startswith("task-"):
        return "download"
    return "conflict"


class Exchange:
    """Keep only the last agreed digest. A deleted copy is never inferred to be a new one."""
    def __init__(self, args, cfg):
        self.cfg = cfg
        self.args = args
        self.home = args.config.parent
        self.local = checked_root(Path(cfg["local"]))
        self.peer = checked_root(Path(cfg["peer"])) if cfg["peer"] else None
        if not self.peer and not cfg["folder"]:
            raise Halt("尚未绑定 Drive，请先执行 Authorize。")
        self.rc = Rclone(args.rclone, None if self.peer else credential(cfg), cfg["folder"])
        self.state = self.home / "state.json"
        self.data = read(self.state) if self.state.exists() else {
            "id": cfg["id"], "base": {}, "merge": {}, "last": None}
        if self.data["id"] != cfg["id"]:
            raise Halt("交接区绑定已变化。请核对原本机配置。")
        self.base = self.data["base"]
        self.merge = self.data["merge"]
        self.preview = args.action == "preview"

    def location(self, side, name):
        root = self.local if side == "local" else self.peer
        return plain(root / name) if root else REMOTE + name

    def listing(self, side, only=None):
        root = self.local if side == "local" else self.peer
        return local_listing(root, only) if root else self.rc.listing(REMOTE)

    def check(self, side, name, expected):
        listing, _ = self.listing(side, name)
        if listing.get(name, "") != expected or any(
                n != name and name.casefold() == n.casefold() for n in listing):
            raise Halt("文件在操作期间变化，已停止。请重新预览。")

    def fetch(self, side, name, expected):
        path = self.location(side, name)
        if side == "peer":
            # Limit reads even when a listed file was replaced by a large one.
            data = self.rc("cat", path, "--count", LIMIT + 1, "--max-depth=1")
        else:
            data = content(path)
        if not data or digest(data) != expected:
            raise Halt("来源已改变。请重新预览。")
        return data if permitted(data) else None

    def remember(self, name, value):
        self.base[name] = value
        self.merge.pop(name, None)

    def recover(self):
        job = self.data.get("pending")
        if not job:
            return
        dest, name, old, new = (job[k] for k in ("dest", "name", "old", "new"))
        if not approved(name) or dest not in ("local", "peer") or not re.fullmatch(
                r"\.history/[0-9a-f]{32}", job["backup"]):
            raise Halt("未完成的交接记录异常，未继续写入。")
        backup = self.location(dest, job["backup"])
        actual = self.listing(dest, name)[0].get(name, "")
        if actual != old and old and actual in ("", new):
            # copyto may have moved the previous file to its native backup before interruption.
            if self.rc.listing(backup)[0].get(name) != old:
                raise Halt(f'目标写入时有并发修改，请检查{LABELS["conflict"]}：{job["backup"]}。')
        if actual == new:
            self.remember(name, new)
        elif not actual and old:
            print("前次交接中断，原件仍在目标端", job["backup"])
            if not self.preview:
                self.rc("copyto", self.location(dest, job["backup"] + "/" + name),
                        self.location(dest, name), "--checksum", "--immutable", "--max-depth=1")
                self.check(dest, name, old)
        elif actual != old:
            print("交接中断后目标发生变化，保留两端并重新核对。")
        if not self.preview:
            del self.data["pending"]
            write(self.state, self.data)

    def transfer(self, name, action, data, before, after):
        src, dst = ("local", "peer") if action == "upload" else ("peer", "local")
        backup = ".history/" + uuid.uuid4().hex
        flags = ["--checksum", "--max-depth=1"]
        if before:
            flags += ["--backup-dir", self.location(dst, backup)]
        else:
            flags += ["--immutable"]
        # Only a bounded, screened snapshot is ever passed to rclone for upload.
        with tempfile.TemporaryDirectory(dir=self.home) as work:
            snapshot = Path(work) / name
            snapshot.write_bytes(data)
            self.check(src, name, after)
            self.check(dst, name, before)
            self.data["pending"] = dict(name=name, dest=dst, old=before, new=after, backup=backup)
            write(self.state, self.data)
            self.rc("copyto", snapshot, self.location(dst, name), *flags)
        self.recover()
        if self.base.get(name) != after:
            raise Halt("未能确认交接结果。请检查目标权限后重试。")
        self.check(src, name, after)

    def execute(self):
        today = now()[:10]
        if (self.args.action == "due" and self.data["last"] == today
                and not self.data.get("pending")):
            print("今日已完成，跳过重复触发。")
            return 0
        if not self.peer:
            verify_folder(self.rc, self.cfg)
        self.recover()
        left, ignored = self.listing("local")
        right, more = self.listing("peer")
        names = sorted(left.keys() | right.keys() | self.base.keys())
        if len(set(n.casefold() for n in names)) != len(names):
            raise Halt("两端文件名仅大小写不同，已停止。请先核对并改名。")
        if any(not approved(n) for n in self.base) or len(names) > 200:
            raise Halt("清单异常或超过 200 个交接文件。请核对并按需归档。")
        specific = self.args.action in {"merge", "restore"}
        if specific:
            if self.args.name not in names:
                raise Halt("请指定预览中的一个完整交接文件名。")
            names = [self.args.name]
        counts = {label: 0 for label in LABELS}
        for name in names:
            a, b = left.get(name, ""), right.get(name, "")
            if None in (a, b):
                action = "blocked"
            else:
                action = decide(name, a, b, self.base.get(name))
            if self.args.action == "merge":
                if action != "conflict" or self.merge.get(name) != b:
                    raise Halt("请先 Run 取回当前冲突副本，核对并合并到本机后再发布。")
                action = "upload"
            elif self.args.action == "restore":
                if action != "missing" or (not a and not name.startswith("task-")):
                    raise Halt("只能补回缺失的任务交接，或从本机重新发布已选摘要与方法。")
                action = "upload" if a else "download"

            if action == "same":
                if a:
                    self.remember(name, a)
                else:
                    self.base.pop(name, None)
                    self.merge.pop(name, None)
                continue
            if action in {"upload", "download", "conflict"}:
                outgoing = action == "upload"
                before, after = (b, a) if outgoing else (a, b)
                data = self.fetch("local" if outgoing else "peer", name, after)
                if data is None:
                    action = "blocked"
                elif not self.preview:
                    if action == "conflict":
                        copy = plain(self.local / ".merge" / b / name)
                        copy.parent.mkdir(parents=True, exist_ok=True)
                        if not copy.exists():
                            with copy.open("xb") as f:
                                f.write(data)
                        if content(copy) != data:
                            raise Halt("已有合并副本发生变化。请保留副本并核对。")
                        self.merge[name] = b
                        print("云端副本", copy)
                    else:
                        self.transfer(name, action, data, before, after)
            counts[action] += 1
            print(LABELS[action], name if action != "blocked" else "")
        if not self.preview:
            if not specific:
                self.data["last"] = today
            write(self.state, self.data)
            write(self.home / "last.json", {"time": now(), "action": self.args.action,
                                           "counts": counts, "excluded": ignored + more})
        print("预览" if self.preview else "已检查", f"上传 {counts['upload']}，取回 {counts['download']}，"
              f"等待合并 {counts['conflict']}，单侧缺失 {counts['missing']}，"
              f"拦截 {counts['blocked']}，白名单外 {ignored + more}。")
        return 2 if counts["conflict"] or counts["blocked"] else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--rclone", type=Path, required=True)
    parser.add_argument("action", choices=("setup", "authorize", "status", "validate", "quota", "preview",
                                           "run", "due", "merge", "restore"))
    parser.add_argument("--local", type=Path)
    parser.add_argument("--peer", type=Path, help="Isolated second local CloudExchange for tests")
    parser.add_argument("--client-json", type=Path)
    parser.add_argument("--name")
    args = parser.parse_args()
    home = plain(args.config).parent
    if args.action == "setup":
        home.mkdir(parents=True, exist_ok=True)
    with lock(home):
        if args.action == "setup":
            setup(args)
            return 0
        cfg = read(args.config)
        if args.action == "validate":
            checked_root(Path(cfg["local"]))
            return 0
        if args.action == "authorize":
            authorize(args, cfg)
            return 0
        if args.action == "status":
            print("本机交接区", cfg["local"])
            print("隔离测试端" if cfg["peer"] else (
                  "https://drive.google.com/drive/folders/" + cfg["folder"] if cfg["folder"]
                  else "尚未绑定 Drive。"))
            receipt = home / "last.json"
            if receipt.exists():
                print(receipt.read_text(encoding="utf-8"))
            else:
                print("没有实际交接记录。")
            return 0
        exchange = Exchange(args, cfg)
        if args.action == "quota":
            print(exchange.rc("about", exchange.peer or REMOTE).decode("utf-8"))
            return 0
        try:
            return exchange.execute()
        except (Halt, OSError, ValueError, subprocess.TimeoutExpired):
            if args.action != "preview":
                write(home / "last.json", {"time": now(), "action": args.action,
                                           "error": "交接中断，请运行 Preview 检查后重试。"})
            raise


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Halt as exc:
        sys.exit(str(exc))
    except (OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):
        sys.exit("交接失败。请检查专用目录权限、配置格式、授权及网络。未输出私人错误详情。")
