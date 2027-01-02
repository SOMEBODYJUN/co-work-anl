"""Isolated original work, explicit payload selection and conflict-checked integration."""
from __future__ import annotations

import io
import json
from pathlib import Path
import re

from ledger import DATA, PRIVATE, ROOT, digest, git, load, public, require, value
from reading import check_copy

RESULTS = DATA / "results"
TEXT = {".md", ".json", ".java", ".mcmeta", ".py", ".toml", ".mcfunction",
        ".properties", ".lang", ".csv", ".gradle", ".fsh", ".vsh", ".glsl"}
MEDIA = {".png", ".ogg", ".nbt"}
BLANK = re.compile(r"(pass|ok|done|todo|tbd|通过|完成|待补|占位|测试|未完成)[!！。\s]*", re.I)


def substantive(text):
    text = public(text)
    require(not BLANK.fullmatch(text.strip("#* \n-")) and any(c.isalnum() for c in text),
            "不能用状态词代替结果、观察或下一步")
    return text


def safe_path(name):
    path = Path(public(name))
    require(not path.is_absolute() and str(path) == name and path.parts
            and all(not part.startswith(".") for part in path.parts)
            and not re.search(r"[\\:\x00-\x1f]", name), "路径须为普通相对文件名")
    return path


def inside(base, name):
    path = base / safe_path(name)
    require(base.resolve().is_relative_to(ROOT) and path.resolve() == ROOT / path,
            "隔离区和目标不得经过符号链接")
    return path


def draft(job):
    return PRIVATE / "work" / job["id"] / job["lease"]["attempt"]


def file_digest(path):
    return digest(path.read_bytes()) if path.is_file() else None


def input_digest(name):
    path = inside(Path("."), name)
    require(str(path).startswith("minecraft/") and not path.is_relative_to(DATA),
            "项目参考须位于 minecraft/；工作成果用 --depends 引用")
    actual = file_digest(path)
    require(actual, "缺少参考文件 " + name)
    return actual


def target(name):
    path = inside(Path("."), name)
    require(name.startswith(("minecraft/mod/src/main/", "minecraft/tools/", "minecraft/tests/",
                             "minecraft/worlds/", "minecraft/assets/")),
            "仅整合 MC 源码、工具、测试、世界或自制资源")
    lock = load(Path("minecraft/design/research-expansion/model-freeze.json"))
    require(lock and name not in lock["files"], "冻结模型不可更改，或模型锁缺失")
    return path


def validate(data, ext, area, install=False):
    require(data and ext in (TEXT | MEDIA if install else {".md", ".json", ".png"}),
            "非允许格式、空文件或疑似原件")
    check_copy(area, data, ext in TEXT)
    if ext in TEXT:
        text = substantive(data.decode())
        if ext in (".json", ".mcmeta"):
            json.loads(text)
    elif ext == ".png":
        try:
            from PIL import Image
            with Image.open(io.BytesIO(data)) as image:
                require(image.format == "PNG", "非 PNG 数据")
                image.verify()
        except (ImportError, OSError, SyntaxError) as exc:
            raise ValueError("需要 Pillow 和可解码的 PNG") from exc
    elif ext == ".ogg":
        require(data.startswith(b"OggS"), "无效 OGG")
    elif ext == ".nbt":
        require(data.startswith((b"\x1f\x8b", b"\x0a")), "无效 NBT")


def package(job, args, partial=False):
    area = draft(job)
    folder = RESULTS / job["id"] / job["lease"]["attempt"]
    if partial:
        folder = folder / "progress" / str(len(job["history"]))
    changes, payload, install = {}, {}, {}
    report = safe_path(args.report)
    require(report.suffix.lower() == ".md", "正文应为独立撰写的 Markdown")
    files = [args.report, *args.evidence]
    if not partial:
        if job["kind"] == "build":
            require(args.install, "制作任务须附真实工程文件 --install")
        if job["kind"] == "play":
            require(any(f.lower().endswith(".png") for f in files), "试玩须附现场 PNG 及操作记录")
    for name in files + args.install:
        installing = name in args.install
        file = inside(area / "tree" if installing else area, name)
        require(file.is_file(), "草稿区缺文件 " + name)
        data = file.read_bytes()
        validate(data, file.suffix.lower(), area, installing)
        rel = "tree/" + name if installing else name
        require(installing or not rel.startswith(("tree/", "progress/")), "保留目录不能作普通附件")
        dest = inside(folder, rel)
        require(dest not in changes and not dest.exists(), "重复交付，不能改写原收据")
        if installing:
            target(name)
            base = job["lease"]["base"]
            prior = value("ls-tree", base, "--", name)
            previous = digest(git("show", f"{base}:{name}").stdout) if prior else None
            require(previous != digest(data), "工程文件和领取时相同 " + name)
            install[name] = dict(source=str(dest), previous=previous)
        changes[dest] = data
        payload[str(dest)] = digest(data)
    return changes, dict(report=str(folder / args.report), files=payload, install=install)


def integrity(receipt):
    for name, expected in receipt["files"].items():
        path = inside(Path("."), name)
        if not path.is_relative_to(RESULTS) or file_digest(path) != expected:
            return "工件缺失或内容已改变 " + name


def integrate(receipt):
    require(receipt["install"], "该结果没有待整合的工程文件")
    changes = {}
    for name, entry in receipt["install"].items():
        dest = target(name)
        previous = file_digest(dest)
        if previous == receipt["files"][entry["source"]]:
            continue
        require(previous == entry["previous"], "目标已改变，先重新合流并复测 " + name)
        data = Path(entry["source"]).read_bytes()
        require(digest(data) == receipt["files"][entry["source"]], "候选工件变动")
        changes[dest] = data
    return changes
