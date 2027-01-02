"""Small, allow-listed first-play packet. Never render a job or an author's report."""
from pathlib import Path
import re

from ledger import digest, encode, git, load, public, require
from results import file_digest, inside

ENVIRONMENT = Path("minecraft/locks/environment.lock.json")
LAUNCHER = 'python workstation.py --state-dir "${MC_STATE:?}" '
AUDIO = 'python minecraft/tools/audio_capture.py --state-dir "${MC_STATE:?}" '
WORLDS = {
    "new": "进入单人游戏，另建隔离世界。",
    "copy": LAUNCHER + 'restore-world "${MC_BACKUP:?}" "${MC_WORLD:?}"',
    "demo": LAUNCHER + "demo",
}


def entrance(text):
    """Only a normal spawn, an entrance coordinate or a short in-game setup command."""
    text = public(text)
    require(re.fullmatch(r"spawn|-?\d{1,8},-?\d{1,4},-?\d{1,8}|"
                         r"/[a-z][a-z0-9_:-]{0,31}(?: [a-z0-9_-]{1,24}){0,3}", text),
            "仅填 spawn、x,y,z 或已审查的简短入口命令，不写过程和解法")
    return text


def checked_guide(spec):
    """Read only the exact player page reviewed by the coordinator, never links."""
    path = inside(Path("."), spec["path"])
    require(path.is_relative_to("minecraft/worlds") and path.suffix.lower() == ".md",
            "玩家说明须是 minecraft/worlds 下的原创 Markdown")
    require(path.is_file(), "玩家说明未检出或已丢失")
    data = path.read_bytes()
    require(digest(data) == spec["sha256"], "玩家说明与审查版本不符")
    committed = git("cat-file", "blob", f"HEAD:{path}", check=False)
    require(not committed.returncode and committed.stdout == data,
            "玩家说明必须已提交，且当前字节与 HEAD 一致")
    text = data.decode("utf-8")
    public(text)
    require(not private_state(data) and "\x00" not in text, "玩家说明包含本机状态或无效文本")
    require(not re.search(r"agent-system/START\.md|agent_work\.py[^\n]*\bstart\b|"
                          r"runtime/(?:jobs|results)/", text, re.I),
            "玩家说明不得引向普通任务入口或作者记录")
    require(spec["setup"] in {"once", "ready"}, "请明确是否需要一次性准备")
    return text


def snapshot(board, job):
    """Bind actual installed content, the code to be built and launcher/lock bytes."""
    dependencies = []
    for key in sorted(board.ancestors(job["id"]) - {job["id"]}):
        dep = board.job(key)
        require(board.status(dep, (job["id"],))[0] == "recorded", "依赖尚未核验")
        result = dep["result"]
        dependencies.append(dict(version=dep["version"], receipt=digest(encode(result))))
    installed, _ = board.installation(job)
    require(installed, "盲评需要已核验且合入当前检出的制作依赖")
    # Hash working bytes, including new files, not just the last Git commit.
    files = dict(installed)
    for pattern in ("workstation.py", "minecraft/tools/*.py", "minecraft/locks/*.json",
                    "minecraft/mod/*.gradle", "minecraft/mod/gradle.properties",
                    "minecraft/mod/gradle/**/*", "minecraft/mod/src/main/**/*"):
        for path in Path().glob(pattern):
            require(not path.is_symlink(), "构建输入不应经过符号链接")
            if path.is_file():
                files[str(path)] = file_digest(inside(Path("."), str(path)))
    require({"workstation.py", "minecraft/tools/workstation.py", "minecraft/mod/build.gradle",
             str(ENVIRONMENT)} <= files.keys(), "缺少工作站、版本锁或构建文件")
    if job["player"]["mix"]:
        require("minecraft/tools/audio_capture.py" in files, "缺少混音工具")
    if job["player"].get("effects"):
        require("minecraft/locks/effects.lock.json" in files, "缺少基础音效版本锁")
    guide = job["player"].get("guide")
    if guide:
        checked_guide(guide)
        files[guide["path"]] = guide["sha256"]
    if job["player"]["world"] == "demo":
        sample = "experiments/cloud-game-route/deliverables/pineapple-cloud-probe.mrpack"
        files[sample] = file_digest(inside(Path("."), sample))
        require(files[sample], "示例存档没有检出")
    env = load(ENVIRONMENT)
    versions = dict(minecraft=env["minecraft"], neoForge=env["neoForge"],
                    jdk=env["toolchain"]["jdk"]["version"], gradle=env["toolchain"]["gradle"]["version"])
    require(all(re.fullmatch(r"[0-9][0-9.+-]{0,39}", v) for v in versions.values()), "版本格式无效")
    return dict(versions=versions, dependencies=dependencies, installed_sha256=digest(encode(installed)),
                worktree_sha256=digest(encode(files)))


def private_state(data):
    return re.search(rb"(?i)(?:\.state[/\\]|--state-dir[=\s]|MC_STATE=)", data)


def packet(job, head, *, rejoin=False):
    """Explicit projection. Never pass through arbitrary coordinator-supplied fields."""
    settings = job["player"]
    mix = settings["mix"]
    play = LAUNCHER + "play" + (" --effects" if settings.get("effects") else "")
    launch = dict(prepare=[LAUNCHER + cmd for cmd in ("bootstrap", "doctor --graphics", "build")],
                  world=WORLDS[settings["world"]],
                  play=play + (' --mix "${MC_MIX:?}"' if mix else ""),
                  focus=LAUNCHER + """ui '{"action":"focus"}'""",
                  coordination="先确认客户端、构建和存档独占。状态目录、备份和占用情况仅在本机交接。",
                  save="使用新世界或副本，正常保存退出后重进同一副本。不要覆盖旧存档。")
    if mix:
        launch["mix"] = dict(mark=AUDIO + 'mark "${MC_MIX:?}"', report=AUDIO + 'report "${MC_MIX:?}"',
                             note="使用新混音名。触发前后打点，正常退出后查报告，混音留本机。")
    result = dict(head=head, claimed=job["state"] == "busy", attempt=job.get("lease", {}).get("attempt"),
                  entry=entrance(settings["entry"]), build=settings["build"], launch=launch)
    guide = settings.get("guide")
    if guide:
        # Recheck at projection so a page changed since status() cannot leak.
        result["guide"] = dict(path=guide["path"], sha256=guide["sha256"], markdown=checked_guide(guide))
    if rejoin or (guide and guide["setup"] == "ready"):
        launch["world"] = "仅选择已经准备好的同一隔离副本。不要新建、恢复或重复执行管理员安放命令。"
        launch["setup"] = "ready"
    elif guide:
        launch["setup"] = "once"
        launch["before_play"] = "核对现场。仅在尚未安放的隔离副本，按玩家页做一次管理员准备并确认生效。"
    return result
