"""Small, allow-listed first-play packet. Never render a job or an author's report."""
from pathlib import Path
import re

from ledger import digest, encode, load, public, require
from results import file_digest, inside, input_digest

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


def snapshot(board, job):
    """Bind actual installed content, the code to be built and launcher/lock bytes."""
    dependencies, installed = [], {}
    for key in sorted(board.ancestors(job["id"]) - {job["id"]}):
        dep = board.job(key)
        require(board.status(dep)[0] == "recorded", "依赖尚未核验")
        result = dep["result"]
        dependencies.append(dict(version=dep["version"], receipt=digest(encode(result))))
        if dep["kind"] == "build":
            require(dep["history"][-1]["kind"] == "integrate" and result["install"],
                    "制作版本尚未整合")
            for name, item in result["install"].items():
                actual = input_digest(name)
                require(actual == result["files"][item["source"]], "实际工程与已审工件不一致")
                installed[name] = actual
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


def packet(job, head):
    """Explicit projection. Never pass through arbitrary coordinator-supplied fields."""
    settings = job["player"]
    mix = settings["mix"]
    launch = dict(prepare=[LAUNCHER + cmd for cmd in ("bootstrap", "doctor --graphics", "build")],
                  world=WORLDS[settings["world"]],
                  play=LAUNCHER + ("play --mix \"${MC_MIX:?}\"" if mix else "play"),
                  focus=LAUNCHER + """ui '{"action":"focus"}'""",
                  coordination="先确认客户端、构建和存档独占。状态目录、备份和占用情况仅在本机交接。",
                  save="使用新世界或副本，正常保存退出后重进同一副本。不要覆盖旧存档。")
    if mix:
        launch["mix"] = dict(mark=AUDIO + 'mark "${MC_MIX:?}"', report=AUDIO + 'report "${MC_MIX:?}"',
                             note="使用新混音名。触发前后打点，正常退出后查报告，混音留本机。")
    return dict(head=head, claimed=job["state"] == "busy", attempt=job.get("lease", {}).get("attempt"),
                entry=entrance(settings["entry"]), build=settings["build"], launch=launch)
