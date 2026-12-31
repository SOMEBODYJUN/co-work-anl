"""Build Personal Proxy overlays from pinned Git commits. Python 3.10+."""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
# A source lock upgrade also needs a review of its corresponding patch.
PINS = {
    "skill-dock": ("gjellerup1857/antigravity-skill-dock", "914e56617666b12a98cda1bd21b34da87297e9e6"),
    "harnesskit": ("RealZST/HarnessKit", "1573269b3e572d3891db726ab53fcc6bba2384d7"),
    "maodie": ("LiYuuuuy/maodie-desktop-pet", "4ce34b1ca20b10f1b20a3955a742a1c5d3381e0c"),
}
MARKER = ".git/pp-adapter.json"
PET_ACTIONS = ("sitting", "walking", "sleeping", "happy", "petting", "hissing")
PET_STYLES = ("pet", "pet-skins/realistic", "pet-skins/pixel")
PET_ICONS = ("32x32.png", "64x64.png", "128x128.png", "128x128@2x.png",
             "icon.png", "icon.ico", "icon.icns")
PET_MOTION_MANIFEST = "src/assets/pet-motion/manifest.json"
PET_MOTION_CLIPS = {
    "sitting": ("sit", "sit", "front"),
    "walking": ("right", "right", "right"),
    "walkingLeft": ("left", "left", "left"),
    "sleeping": ("sleep", "sleep", "front"),
    "happy": ("sit", "sit", "front"),
    "petting": ("sit", "sit", "front"),
    "hissing": ("sit", "sit", "front"),
    "sitStand": ("sit", "stand", "front"),
    "standSit": ("stand", "sit", "front"),
    "standRight": ("stand", "right", "right"),
    "rightStand": ("right", "stand", "right"),
    "standLeft": ("stand", "left", "left"),
    "leftStand": ("left", "stand", "left"),
    "sitSleep": ("sit", "sleep", "front"),
    "sleepSit": ("sleep", "sit", "front"),
}


def motion_files(root):
    """Validate the actual directed clips, including per-frame movement metadata."""
    manifest = json.loads((root / PET_MOTION_MANIFEST).read_text(encoding="utf-8"))
    styles = dict(zip(("illustrated", "realistic", "pixel"), PET_STYLES))
    if (not isinstance(manifest, dict) or type(manifest.get("schemaVersion")) is not int
            or manifest["schemaVersion"] != 1 or not isinstance(manifest.get("skins"), dict)
            or set(manifest["skins"]) != set(styles)):
        raise ValueError("桌宠动作清单版本或三套形象不完整")
    paths = set()

    def number(value, lower, upper):
        return (type(value) in (int, float) and math.isfinite(value)
                and lower <= value <= upper)

    for style, base in styles.items():
        clips = manifest["skins"][style]
        if not isinstance(clips, dict) or set(PET_MOTION_CLIPS) - set(clips):
            raise ValueError(f"{style} 缺少左右行走或连接片段")
        for name, clip in clips.items():
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]*", name) or not isinstance(clip, dict):
                raise ValueError(f"{style} 动作标识或内容无效")
            label = f"{style}/{name}"
            if name in PET_MOTION_CLIPS and tuple(clip.get(k) for k in ("from", "to", "direction")) != PET_MOTION_CLIPS[name]:
                raise ValueError(f"{label} 的入出姿态或方向不符")
            frames = clip.get("frames")
            fps, duration = clip.get("fps"), clip.get("durationMs")
            if not isinstance(frames, list) or not 2 <= len(frames) <= 120 or not number(fps, 1, 60):
                raise ValueError(f"{label} 帧数或帧率无效")
            if name in (*PET_ACTIONS, "walkingLeft") and len(frames) != 8:
                raise ValueError(f"{label} 应保留八帧行为循环")
            if (clip.get("from") not in ("sit", "stand", "sleep", "left", "right")
                    or clip.get("to") not in ("sit", "stand", "sleep", "left", "right")
                    or clip.get("direction") not in ("front", "left", "right")):
                raise ValueError(f"{label} 入出姿态或方向无效")
            if not number(duration, 1, 120000) or abs(duration - len(frames) * 1000 / fps) > 1:
                raise ValueError(f"{label} 时长与帧率不一致")
            for index, frame in enumerate(frames):
                if not isinstance(frame, dict):
                    raise ValueError(f"{label}/{index} 帧元数据无效")
                file = frame.get("file", "")
                if not isinstance(file, str) or not re.fullmatch(r"[A-Za-z0-9_/-]+\.png", file):
                    raise ValueError(f"{label}/{index} 资源路径无效")
                if not (file.startswith(base + "/") or file.startswith(f"pet-motion/{style}/")):
                    raise ValueError(f"{label}/{index} 引用了其他形象的资源")
                anchor = frame.get("anchor")
                if (not isinstance(anchor, list) or len(anchor) != 2
                        or not all(number(value, 0, 511) for value in anchor)):
                    raise ValueError(f"{label}/{index} 缺少有效支撑锚点")
                if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]{0,31}", str(frame.get("phase", ""))):
                    raise ValueError(f"{label}/{index} 缺少支撑相位")
                dx = frame.get("dx")
                if not number(dx, 0, 128) or (name not in ("walking", "walkingLeft") and dx != 0):
                    raise ValueError(f"{label}/{index} 移动距离无效")
                paths.add("src/assets/" + file)
            if name in ("walking", "walkingLeft"):
                if frames[0]["phase"] != "plant" or not any(frame["dx"] > 0 for frame in frames):
                    raise ValueError(f"{label} 缺少可收步相位或真实步长")
        right = {frame["file"] for frame in clips["walking"]["frames"]}
        left = {frame["file"] for frame in clips["walkingLeft"]["frames"]}
        if right & left:
            raise ValueError(f"{style} 左右行走必须使用独立分侧素材")
    return paths


def pineapple_files():
    """Stage all declared motion frames and icons; reject undeclared or missing assets."""
    root = HERE / "pineapple"
    frames = [f"src/assets/{style}/{action}/{i:02}.png"
              for style in PET_STYLES for action in PET_ACTIONS for i in range(8)]
    icons = ["src-tauri/icons/" + icon for icon in PET_ICONS]
    frames = sorted(set(frames) | motion_files(root))
    expected = set(frames + icons + [PET_MOTION_MANIFEST])
    actual = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"桌宠资源不能使用链接 {path}")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
    if expected - actual:
        raise ValueError(f"缺少桌宠资源 {min(expected - actual)} 等 {len(expected - actual)} 个文件")
    if actual - expected:
        raise ValueError(f"发现额外桌宠资源 {min(actual - expected)}")
    files = {}
    for relative in frames:
        data = (root / relative).read_bytes()
        if data[:29] != bytes.fromhex("89504e470d0a1a0a0000000d4948445200000200000002000806000000"):
            raise ValueError(f"{relative} 应为 512×512 的 8 位非交错 RGBA PNG")
        files[relative] = data
    # A clip can reuse an endpoint, reverse another directed clip, or hold a pose.
    # The manifest defines those references; byte uniqueness is not a frame count.
    files[PET_MOTION_MANIFEST] = (root / PET_MOTION_MANIFEST).read_bytes()
    for relative in icons:
        files[relative] = (root / relative).read_bytes()
    return files


def run(directory, *args, data=None, capture=False):
    executable = shutil.which(args[0])
    if not executable:
        raise ValueError(f"缺少构建命令 {args[0]}")
    env = {k: v for k, v in os.environ.items() if not re.search(
        r"(?i)^GIT_|TOKEN|PASSWORD|SECRET|CREDENTIAL|PRIVATE_KEY|API_?KEY|AUTH|PYTHON(PATH|HOME)", k)}
    env.update(GIT_TERMINAL_PROMPT="0", GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1",
               GIT_LFS_SKIP_SMUDGE="1", PUPPETEER_SKIP_DOWNLOAD="true")
    if args[0] == "git":
        env["GIT_ALLOW_PROTOCOL"] = "https:file"
        args = ("git", "-c", "core.hooksPath=" + os.devnull, "-c", "core.fsmonitor=false", *args[1:])
    if env.get("SSL_CERT_FILE"):
        env.setdefault("GIT_SSL_CAINFO", env["SSL_CERT_FILE"])
        env.setdefault("NODE_EXTRA_CA_CERTS", env["SSL_CERT_FILE"])
    result = subprocess.run([executable, *args[1:]], input=data, cwd=directory, env=env,
                            stdout=subprocess.PIPE if capture else None, check=True)
    return result.stdout.decode().strip() if capture else None


def source(key, sources):
    project, sha = PINS[key]
    if not sources:
        return "https://github.com/" + project + ".git"
    for name in (key, project.split("/")[-1]):
        for path in (sources / name / sha, sources / name):
            if (path / ".git").is_dir() or (path / ".git").is_file():
                return str(path.resolve())
    raise ValueError(f"{sources} 缺少 {key} 的 Git 仓库，请先 pp fetch {key}")


def verify_pins(targets):
    lock = json.loads((ROOT / "catalogs/sources.lock.json").read_text(encoding="utf-8-sig"))
    rows = {row["id"]: row for row in lock["sources"]}
    for key in targets:
        project, sha = PINS[key]
        row = rows.get(key, {})
        if row.get("revision") != sha or row.get("repo") != "https://github.com/" + project:
            raise ValueError(f"{key} 补丁与 sources.lock.json 不匹配，需要重新验证")


def record(path, stamp):
    stamp["tree"] = run(path, "git", "write-tree", capture=True)
    (path / MARKER).write_text(json.dumps(stamp), encoding="utf-8")


def prepare(key, dest, sources, root):
    project, sha = PINS[key]
    patch = (HERE / "patches" / (key + ".patch")).read_text(encoding="utf-8").encode()
    files = {}
    if key == "harnesskit":
        for name in ("cards.mjs", "cards.d.mts", "personal-proxy.tsx"):
            files["src/pages/" + name] = (HERE / "shared" / name).read_bytes()
        files["crates/hk-desktop/src/personal-proxy-root.txt"] = str(root).encode()
    elif key == "skill-dock":
        files["ui/src/cards.mjs"] = (HERE / "shared/cards.mjs").read_bytes()
        files["server/personal-proxy-root.json"] = json.dumps({"root": str(root)}).encode()
    elif key == "maodie":
        files = pineapple_files()
    identity = hashlib.sha256(patch)
    for name, data in files.items():
        identity.update(name.encode())
        identity.update(data)
    stamp = {"source": project, "revision": sha, "overlay": identity.hexdigest()}
    target = dest / key
    if target.is_symlink():
        raise ValueError(f"拒绝写入链接 {target}")
    if target.exists():
        marker = target / MARKER
        if not marker.is_file():
            raise ValueError(f"保留已有目录 {target}，请用 --dest 指定新目录")
        stamp["tree"] = run(target, "git", "write-tree", capture=True)
        if (json.loads(marker.read_text(encoding="utf-8")) != stamp
                or run(target, "git", "rev-parse", "HEAD", capture=True) != sha
                or run(target, "git", "diff", "--name-only", capture=True)
                or run(target, "git", "ls-files", "--others", "--exclude-standard", capture=True)):
            raise ValueError(f"{target} 有本地改动或适配版本/路径改变，请用 --dest 指定新目录")
        return target

    dest.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest, prefix="pp-") as tmp:
        staging = Path(tmp) / key
        staging.mkdir()
        run(staging, "git", "init", "-q")
        run(staging, "git", "config", "core.autocrlf", "false")
        run(staging, "git", "-c", "credential.helper=", "fetch", "-q", "--depth=1", "--no-tags",
            source(key, sources), sha)
        run(staging, "git", "checkout", "-q", "--detach", sha)
        if run(staging, "git", "rev-parse", "HEAD", capture=True) != sha:
            raise ValueError(f"{key} 上游校验失败")
        run(staging, "git", "apply", "--check", "-", data=patch)
        run(staging, "git", "apply", "-", data=patch)
        if key == "maodie":
            # Only in the newly staged pinned tree. Never delete from an existing checkout.
            for folder in ("src/assets/pet", "src-tauri/icons", "artifacts/asset-work/source-sheets",
                           "reference/picture"):
                shutil.rmtree(staging / folder)
        for name, data in files.items():
            (staging / name).parent.mkdir(parents=True, exist_ok=True)
            (staging / name).write_bytes(data)
        # Stage owned changes in this disposable checkout to detect later user edits.
        run(staging, "git", "add", "-A")
        record(staging, stamp)
        staging.rename(target)
    return target


def build(key, path, level):
    if level == "none":
        return
    if key == "maodie":
        run(path, "pnpm", "install", "--frozen-lockfile", "--ignore-scripts")
        run(path, "pnpm", *(["tauri", "build"] if level == "native" else ["build"]))
        return
    run(path, "npm", "ci", "--ignore-scripts", "--no-audit", "--no-fund")
    if key == "harnesskit" and level == "native":
        run(path, "cargo", "tauri", "build")
    else:
        run(path, "npm", "run", "build")
    if key == "skill-dock":
        run(path, "git", "add", "dist", "scripts/session-check.mjs", "scripts/track-workspace.mjs")
        record(path, json.loads((path / MARKER).read_text(encoding="utf-8")))


def install_dock(path, home):
    """Install the upstream runtime layout only, never overwrite an existing plugin."""
    target = home / ".gemini/config/plugins/skill-dock"
    if target.exists() or target.is_symlink():
        raise ValueError(f"保留已有插件 {target}，请先将旧版移到插件目录之外备份")
    node = shutil.which("node")
    if not node or b"pp_catalog" not in (path / "dist/server.mjs").read_bytes():
        raise ValueError("需要 Node 和已构建的 Skill Dock 适配版")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmp:
        stage = Path(tmp) / "skill-dock"
        stage.mkdir()
        for name in ("dist", "scripts", "assets", "skills"):
            shutil.copytree(path / name, stage / name)
        for name in ("plugin.json", "hooks.json", "package.json", "README.md", "LICENSE"):
            shutil.copy2(path / name, stage / name)
        config = json.loads((path / "mcp_config.json").read_text(encoding="utf-8"))
        config["mcpServers"]["skill-dock-server"]["command"] = node
        (stage / "mcp_config.json").write_text(json.dumps(config, indent=2), encoding="utf-8")
        stage.rename(target)
    return target


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", choices=(*PINS, "all"))
    parser.add_argument("--tools-root", type=Path, default=Path("D:/Tools") if os.name == "nt"
                        else Path.home() / ".local/state/personal-proxy/Tools")
    parser.add_argument("--dest", type=Path, help="改造源码的父目录，默认 Tools/packages/desktop")
    parser.add_argument("--sources", type=Path, help="指定已有 Git 源码的父目录，支持 id/revision 或仓库名")
    parser.add_argument("--workstation", type=Path, default=ROOT, help="含 catalogs/ 的工作站根目录")
    parser.add_argument("--build", choices=("none", "frontend", "native"), default="none")
    parser.add_argument("--install-dock", action="store_true", help="构建并安装到当前用户的空插件位置")
    args = parser.parse_args(argv)
    targets = tuple(PINS) if args.target == "all" else (args.target,)
    if args.install_dock and ("skill-dock" not in targets or args.build == "none"):
        parser.error("--install-dock 需要 skill-dock 或 all，且显式指定 --build frontend 或 native")
    dest = (args.dest or args.tools_root / "packages/desktop").resolve()
    root = args.workstation.resolve()
    verify_pins(targets)
    if targets != ("maodie",) and not (root / "catalogs/capabilities.json").is_file():
        raise ValueError(f"{root} 不含 catalogs/capabilities.json，请先初始化工作站")
    for key in targets:
        path = prepare(key, dest, args.sources, root)
        print(f"{key} 源码已准备在 {path}", flush=True)
        build(key, path, args.build)
        if key == "skill-dock" and args.install_dock:
            print("已安装", install_dock(path, Path.home()))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as error:
        sys.exit(f"适配中止：{error}")
