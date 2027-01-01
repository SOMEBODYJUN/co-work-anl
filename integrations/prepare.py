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
import wave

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


def world_files():
    """Keep composable world assets separate from the strict desktop-pet frames."""
    root = HERE / "pineapple-world"
    expected = {"room.png", "park.png", "actors.png", "overlays.png", "world.json", "bark.wav"}
    if root.is_symlink():
        raise ValueError("小世界资源目录不能是链接")
    actual = set()
    for path in root.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"小世界资源不能使用链接 {path}")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
    if actual != expected:
        raise ValueError(f"小世界资源应恰好包含 {', '.join(sorted(expected))}")
    if any((root / name).stat().st_size > 32 * 1024 * 1024 for name in expected):
        raise ValueError("小世界单件资源超出32MiB预算")
    if sum((root / name).stat().st_size for name in expected) > 64 * 1024 * 1024:
        raise ValueError("小世界资源超出64MiB预算")
    raw = {name: (root / name).read_bytes() for name in sorted(expected)}
    if len(raw["world.json"]) > 1024 * 1024:
        raise ValueError("小世界清单过大")
    manifest = json.loads(raw["world.json"])
    if (not isinstance(manifest, dict) or type(manifest.get("schemaVersion")) is not int
            or manifest["schemaVersion"] != 1 or manifest.get("width") != 1536
            or manifest.get("height") != 1024):
        raise ValueError("小世界清单版本或坐标尺寸无效")
    dimensions = {}
    for name in ("room.png", "park.png", "actors.png", "overlays.png"):
        data = raw[name]
        if (len(data) < 33 or data[:16] != bytes.fromhex("89504e470d0a1a0a0000000d49484452")
                or data[24] != 8 or data[25] not in (2, 6) or data[26:29] != b"\0\0\0"):
            raise ValueError(f"{name} 应为8位非交错RGB/RGBA PNG")
        width, height = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
        if not 1 <= width <= 8192 or not 1 <= height <= 8192:
            raise ValueError(f"{name} 尺寸无效")
        if name in ("room.png", "park.png") and (width, height) != (1536, 1024):
            raise ValueError(f"{name} 与场景坐标尺寸不符")
        if name in ("actors.png", "overlays.png") and data[25] != 6:
            raise ValueError(f"{name} 需要透明RGBA")
        dimensions[name] = (width, height)

    def finite(value, low, high):
        return type(value) in (int, float) and math.isfinite(value) and low <= value <= high

    def rectangle(frame, texture):
        if not isinstance(frame, dict):
            return False
        width, height = dimensions[texture]
        return (all(type(frame.get(key)) is int for key in ("x", "y", "w", "h"))
                and 0 <= frame["x"] < width and 0 <= frame["y"] < height
                and 1 <= frame["w"] <= width - frame["x"]
                and 1 <= frame["h"] <= height - frame["y"])

    actors = manifest.get("actors")
    if not isinstance(actors, dict) or set(actors) != {"owner", "dog", "cat"}:
        raise ValueError("小世界需要主人、菠萝与原创猫的图集")
    directional = {kind + direction for kind in ("idle", "walk")
                   for direction in ("Down", "Up", "Left", "Right")}
    required = {
        "owner": directional | {"sit", "read", "crouch", "cleanup", "reach"},
        "dog": directional | {"sniff", "bark", "drink", "sit", "sleep", "pee", "poop", "recall", "run"},
        "cat": {"walkLeft", "walkRight", "sit"},
    }
    for actor, clips in actors.items():
        if not isinstance(clips, dict) or required[actor] - set(clips):
            raise ValueError(f"{actor} 缺少方向或互动动作")
        for name, clip in clips.items():
            if not re.fullmatch(r"[A-Za-z][A-Za-z0-9]{0,47}", name) or not isinstance(clip, dict):
                raise ValueError("小世界动作标识或内容无效")
            frames = clip.get("frames")
            if not isinstance(frames, list) or not 1 <= len(frames) <= 64:
                raise ValueError(f"{actor}/{name} 帧数无效")
            if "fps" in clip and not finite(clip["fps"], 1, 30):
                raise ValueError(f"{actor}/{name} 帧率无效")
            for frame in frames:
                if not rectangle(frame, "actors.png"):
                    raise ValueError(f"{actor}/{name} 图集矩形越界")
                for key, maximum in (("ax", frame["w"]), ("ay", frame["h"]),
                                     ("leashX", frame["w"]), ("leashY", frame["h"])):
                    if actor != "cat" and not finite(frame.get(key), 0, maximum):
                        raise ValueError(f"{actor}/{name} 缺少有效足底或牵绳锚点")
    overlays = manifest.get("overlays")
    if not isinstance(overlays, dict) or not overlays:
        raise ValueError("小世界缺少家具遮挡资源")
    for name, frame in overlays.items():
        if (not re.fullmatch(r"[A-Za-z][A-Za-z0-9]{0,47}", name)
                or not rectangle(frame, "overlays.png")
                or not finite(frame.get("dx"), -1536, 1536)
                or not finite(frame.get("dy"), -1024, 1024)):
            raise ValueError(f"小世界遮挡层 {name} 无效")
    with wave.open(str(root / "bark.wav"), "rb") as sound:
        if (sound.getcomptype() != "NONE" or sound.getnchannels() != 1
                or sound.getsampwidth() != 2 or sound.getframerate() != 24000
                or not 0.1 <= sound.getnframes() / sound.getframerate() <= 5):
            raise ValueError("小世界叫声应为短小的24kHz单声道PCM16 WAV")
    return {"src/assets/world/" + name: data for name, data in raw.items()}


def neighborhood_files():
    """Append the custom neighborhood modules and authored source art to the pinned tree."""
    root = HERE / "pineapple-neighborhood"
    assets = root / "assets"
    if root.is_symlink() or assets.is_symlink() or not assets.is_dir():
        raise ValueError("五景资源目录无效")
    required = {
        "src/neighborhood/" + name for name in (
            "App.tsx", "catalog.ts", "state.ts", "map.ts", "actions.ts", "court.ts", "contest.ts",
            "simulation.ts", "render.ts", "presentation.ts", "session.ts", "neighborhood.css")
    } | {"tests/neighborhood.test.ts"}
    files = {}
    for directory in ("src", "tests"):
        path = root / directory
        if path.is_symlink():
            raise ValueError("五景源码目录不能是链接")
        for child in sorted(path.rglob("*")):
            if child.is_symlink():
                raise ValueError(f"五景源码不能是链接 {child}")
            if child.is_file():
                rel = child.relative_to(root).as_posix()
                if rel not in required or child.stat().st_size > 1024 * 1024:
                    raise ValueError(f"五景源码不在适配清单内 {rel}")
                files[rel] = child.read_bytes()
    if set(files) != required:
        raise ValueError(f"缺少五景源码 {sorted(required - set(files))}")

    dimensions = {}
    total = 0
    for path in sorted(assets.iterdir()):
        name = path.name
        if (path.is_symlink() or not path.is_file()
                or not re.fullmatch(r"atlas\.json|[a-zA-Z0-9_.-]+\.png", name)):
            raise ValueError(f"五景图集文件无效 {name}")
        size = path.stat().st_size
        total += size
        if size > 32 * 1024 * 1024 or total > 192 * 1024 * 1024:
            raise ValueError("五景资源超出预算")
        data = path.read_bytes()
        files["src/assets/neighborhood/" + name] = data
        if name.endswith(".png"):
            if (len(data) < 33 or data[:16] != bytes.fromhex("89504e470d0a1a0a0000000d49484452")
                    or data[24:29] != bytes.fromhex("0806000000")):
                raise ValueError(f"五景图集需要 8 位 RGBA PNG {name}")
            w, h = int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")
            if not 0 < w <= 8192 or not 0 < h <= 8192:
                raise ValueError(f"五景图集尺寸越界 {name}")
            dimensions[name] = (w, h)

    atlas = json.loads(files["src/assets/neighborhood/atlas.json"])
    if (not isinstance(atlas, dict) or atlas.get("version") != 2
            or not isinstance(atlas.get("frames"), dict) or not isinstance(atlas.get("clips"), dict)):
        raise ValueError("五景图集清单版本无效")
    if atlas.get("build", {}).get("partial") is not False:
        raise ValueError("不能打包仅供开发的部分美术清单")
    frames, clips = atlas["frames"], atlas["clips"]
    referenced = set()
    scenes = atlas.get("scenes")
    if not isinstance(scenes, dict):
        raise ValueError("缺少生成场景底图")
    for scene in ("W001", "W002", "W004", "W005", "S6-001"):
        if not isinstance(scenes.get(scene), list) or not scenes[scene]:
            raise ValueError(f"缺少生成场景 {scene}")
    for plates in scenes.values():
        for plate in plates:
            if not isinstance(plate, dict) or plate.get("file") not in dimensions:
                raise ValueError("场景底图引用无效")
            referenced.add(plate["file"])
            if plate.get("when") not in (None, "day", "night"):
                raise ValueError("场景昼夜条件无效")
            bounds = plate.get("worldBounds")
            if (not isinstance(bounds, list) or len(bounds) != 4
                    or not all(type(n) in (int, float) and math.isfinite(n) for n in bounds)
                    or bounds[2] <= bounds[0] or bounds[3] <= bounds[1]):
                raise ValueError("场景米制映射无效")
            rect = plate.get("sourceRect")
            if rect is not None:
                w, h = dimensions[plate["file"]]
                if (not isinstance(rect, list) or len(rect) != 4
                        or not all(type(v) is int for v in rect)
                        or min(rect) < 0 or rect[2] <= 0 or rect[3] <= 0
                        or rect[0]+rect[2] > w or rect[1]+rect[3] > h):
                    raise ValueError("场景采样矩形越界")
    for name, entry in frames.items():
        if not isinstance(entry, dict) or entry.get("file") not in dimensions:
            raise ValueError(f"五景帧引用无效 {name}")
        referenced.add(entry["file"])
        width, height = dimensions[entry["file"]]
        if not all(type(entry.get(k)) is int for k in ("x", "y", "w", "h", "ax", "ay")):
            raise ValueError(f"五景帧矩形无效 {name}")
        if (not 0 < entry["w"] <= width or not 0 < entry["h"] <= height
                or not 0 <= entry["x"] <= width - entry["w"]
                or not 0 <= entry["y"] <= height - entry["h"]
                or not -width <= entry["ax"] <= width * 2
                or not -height <= entry["ay"] <= height * 2):
            raise ValueError(f"五景帧越界 {name}")
        scale = entry.get("worldScale")
        if type(scale) not in (int, float) or not math.isfinite(scale) or not 0 < scale <= .1:
            raise ValueError(f"五景原图缺少物理尺寸 {name}")
    if referenced != set(dimensions):
        raise ValueError("五景图集包含未引用文件")
    for name, clip in clips.items():
        if (not isinstance(clip, dict) or not isinstance(clip.get("frames"), list)
                or not isinstance(clip.get("ms"), list) or len(clip["ms"]) != len(clip["frames"])
                or not 1 <= len(clip["frames"]) <= 120
                or any(f not in frames for f in clip["frames"])
                or any(type(ms) is not int or not 1 <= ms <= 10000 for ms in clip["ms"])):
            raise ValueError(f"五景动画时长或引用不完整 {name}")
    for actor, anchor in (("owner", "hand"), ("dog", "ring")):
        for direction in ("N", "NE", "E", "SE", "S", "SW", "W", "NW"):
            for pose in ("idle", "walk"):
                clip = clips[f"{actor}.{pose}.{direction}"]
                for key in clip["frames"]:
                    f = frames[key]
                    p = f.get(anchor)
                    if (not isinstance(p, list) or len(p) != 2
                            or not all(type(n) is int and 0 <= n <= limit
                                       for n, limit in zip(p, (f["w"], f["h"])))):
                        raise ValueError(f"五景接触锚点越界 {key}")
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
    second = b""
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
        files.update(world_files())
        files.update(neighborhood_files())
        second = (HERE / "patches/neighborhood.patch").read_text(encoding="utf-8").encode()
    identity = hashlib.sha256(patch + second)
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
            run(staging, "git", "apply", "--check", "-", data=second)
            run(staging, "git", "apply", "-", data=second)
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
