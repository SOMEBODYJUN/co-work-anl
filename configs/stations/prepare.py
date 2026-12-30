"""Prepare station files outside source checkouts. Never run downloaded installers."""
import argparse
import base64
import binascii
import hashlib
import json
import os
import secrets
import stat
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, build_opener

HERE = Path(__file__).resolve().parent
INSTALLERS = json.loads((HERE / "windows-x64.json").read_text(encoding="utf-8"))


def regular(path):
    """Reject links including Windows junctions and broken symlinks."""
    for part in [path, *path.parents]:
        try:
            data = part.lstat()
        except FileNotFoundError:
            continue
        if stat.S_ISLNK(data.st_mode) or getattr(data, "st_file_attributes", 0) & 0x400:
            raise ValueError(f"不通过链接写入 {part.name}")
    return path


def init_file(path, template):
    regular(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.is_file():
        return
    with path.open("xb") as dest:
        dest.write((HERE / template).read_bytes())


def init_info(root):
    init_file(root / "config" / "config.yaml", "trendradar.yaml")
    init_file(root / "config" / "frequency_words.txt", "frequency_words.txt")
    regular(root / "output").mkdir(exist_ok=True)


def check_monica(root):
    # Otherwise the entrypoint may generate and log a replacement key.
    key = regular(root / "private" / "monica.key")
    if key.is_file() and key.stat().st_size == 51:
        encoded = key.read_bytes()
        try:
            if encoded.startswith(b"base64:") and len(base64.b64decode(encoded[7:], validate=True)) == 32:
                return
        except binascii.Error:
            pass
    raise ValueError("Monica 密钥缺失或格式错误，请从同一份备份恢复")


def init_monica(root, check_volume=False):
    private = regular(root / "private")
    key = regular(private / "monica.key")
    if private.exists():
        return check_monica(root)
    if check_volume:
        volumes = subprocess.run(
            ["docker", "volume", "ls", "--quiet", "--filter", "name=personal-monica_storage"],
            capture_output=True, timeout=30, check=True,
        )
        if b"personal-monica_storage" in volumes.stdout.splitlines():
            raise ValueError("已有 Monica 数据卷，请恢复相匹配的密钥")
    private.mkdir(mode=0o700)
    with key.open("xb") as stream:
        stream.write(b"base64:" + base64.b64encode(secrets.token_bytes(32)))
    # Compose mounts this file into a non-root Linux container. The enclosing
    # directory is private to its owner. On Windows check inherited NTFS ACLs.
    if os.name == "posix":
        key.chmod(0o444)


def init_bookkeeping(root):
    # Upstream init-db also migrates data. Only give it a new database.
    database = regular(root / "bookkeeping.db")
    for suffix in ("-wal", "-shm", "-journal"):
        if regular(database.with_name(database.name + suffix)).exists():
            raise ValueError("账本存在事务文件，请关闭使用它的程序并检查备份")
    if database.exists():
        if database.is_file() and database.stat().st_size:
            return
        raise ValueError("账本路径已被占用或为空，请先核对备份")
    with tempfile.TemporaryDirectory(dir=root) as stage:
        staged = Path(stage) / database.name
        script = regular(Path.cwd() / "scripts" / "bookkeeping.py")
        subprocess.run([sys.executable, "-I", "-X", "utf8", str(script),
                        "--db", str(staged), "init-db"], check=True, timeout=60)
        # Both operations refuse to replace a concurrently created file.
        if os.name == "nt":
            staged.rename(database)
        else:
            os.link(staged, database)


class OfficialRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        url = urlsplit(newurl)
        if url.scheme != "https" or url.hostname not in {
            "github.com", "release-assets.githubusercontent.com", "objects.githubusercontent.com",
            "hermes-assets.nousresearch.com",
        }:
            raise ValueError("安装包跳转目标不在允许范围")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def verify(path, asset):
    if asset["sha256"]:
        checksum = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                checksum.update(chunk)
        if checksum.hexdigest() != asset["sha256"]:
            raise ValueError("安装包 SHA-256 不匹配")
    elif path.suffix != ".msixbundle" or path.stat().st_size != asset["size"]:
        raise ValueError("安装包长度异常。MSIX 签名应另由系统核验")


def download(root, name):
    asset = INSTALLERS[name]
    url = urlsplit(asset["url"])
    if url.scheme != "https" or url.hostname not in {"github.com", "hermes-assets.nousresearch.com"}:
        raise ValueError("安装包来源不符合要求")
    target = regular(root / Path(url.path).name)
    if target.exists():
        verify(target, asset)
        return
    with tempfile.TemporaryDirectory(dir=root) as stage:
        temporary = Path(stage) / target.name
        with build_opener(OfficialRedirect()).open(asset["url"], timeout=90) as response:
            with temporary.open("xb") as out:
                for data in iter(lambda: response.read(1024 * 1024), b""):
                    out.write(data)
                    if out.tell() > asset.get("size", 1024**3):
                        raise ValueError("安装包超出预期大小")
        verify(temporary, asset)
        # This recipe is Windows-only. Windows rename refuses existing targets.
        if regular(target).exists():
            raise FileExistsError(target.name)
        temporary.rename(target)


def prepare(name, root, *, check_volume=False):
    regular(root).mkdir(parents=True, exist_ok=True)
    if name in INSTALLERS:
        download(root, name)
    elif name == "information":
        init_info(root)
    elif name == "monica-init":
        init_monica(root, check_volume)
    elif name == "monica-check":
        check_monica(root)
    elif name == "bookkeeping-init":
        init_bookkeeping(root)
    elif name == "genmedia":
        init_file(root / "storyboard.json", "genmedia.plan.json")
    elif name == "remotion":
        init_file(root / "package.json", "remotion.package.json")
    else:
        raise ValueError("未知准备步骤")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", choices=[*INSTALLERS, "information", "monica-init", "monica-check",
                                        "bookkeeping-init", "genmedia", "remotion"])
    parser.add_argument("state", type=Path)
    parser.add_argument("--check-volume", action="store_true", help="Check Docker volumes before creating a Monica key")
    args = parser.parse_args()
    prepare(args.name, args.state.absolute(), check_volume=args.check_volume)
