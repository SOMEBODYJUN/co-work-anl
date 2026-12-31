"""Offline Shotcut assembly for Flow. Python 3.12+, stdlib only. No cloud API."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import shutil
import uuid
import subprocess
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from timeline import FIELDS, assemble, brief, digest, ingest, latest, read_board, require, review, when, write

HERE = Path(__file__).resolve().parent
MANIFEST = HERE.parents[1] / "delivery" / "art.json"
VERSION = "26.11.15"
FLOW = "https://flow.google.com/"
EXAMPLE = "白礁港"
ACTIONS = ["install", "open", "edit", "stop", "new", "plan", "ingest", "build", "render", "folder", "location"]
HEADER = "@echo off\r\nrem Personal Proxy art 1\r\n"


def unpack(asset, spec, destination, members, *, nested=None):
    require(asset.is_file() and asset.stat().st_size == spec["bytes"] and digest(asset) == spec["sha256"],
            f"请通过统一装配恢复 {asset.name}，文件缺失或校验不符")
    destination.parent.mkdir(exist_ok=True, parents=True)
    with tempfile.TemporaryDirectory(dir=destination.parent) as wd:
        base = Path(wd)
        with zipfile.ZipFile(asset) as z:
            for entry in z.namelist():
                require((base / entry).resolve().is_relative_to(base), "压缩包路径越界")
            z.extractall(base)
        root = base / nested if nested else base
        for name in members:
            require((root/name).is_file(), f"发行包中缺少 {name}")
        (root/".art-source").write_text(spec["sha256"], encoding="ascii")
        require(not destination.exists(), f"目标已存在，保留原目录 {destination}")
        root.rename(destination)


def editor(packages):
    # Windows MLT 7.43 uses GetModuleFileNameA to locate DLLs. Keep user paths Unicode,
    # but give the untouched portable binaries an ASCII location even on non-UTF8 hosts.
    base = packages / "Art"
    if os.name == "nt" and not str(base).isascii():
        user = Path(os.environ["LOCALAPPDATA"]) / "PersonalProxy"
        parent = user if str(user).isascii() else Path(r"D:\Tools\packages\Art")
        suffix = hashlib.sha256(str(packages).casefold().encode("utf-8")).hexdigest()[:12]
        base = parent / ("shotcut-runtime-"+suffix)
    return base / ("Shotcut-"+VERSION)


def ensure_editor(assets, packages, spec):
    root = editor(packages)
    files = ["shotcut.exe", "melt.exe", "ffmpeg.exe", "ffprobe.exe", "COPYING.txt"]
    if not root.exists():
        unpack(assets/spec["file"], spec, root, files, nested="Shotcut")
    require((root/".art-source").read_text("ascii") == spec["sha256"],
            f"{root} 不属于本版，已保留，需检查安装位置")
    for file in files:
        require((root/file).is_file(), f"缺少 {root/file}，请关闭后移开受损的便携目录并重新装配")
    for file, sha in spec["executables"].items():
        require(digest(root/file) == sha, f"{file} 与本版不符，未启动")
    return root


def batch(action, packages):
    # The script and Python paths are pinned to the host resolved by the root installer.
    cmd = [sys.executable, "-I", "-X", "utf8", str(HERE/"art.py"), action, "--packages", str(packages)]
    cmdline = " ".join('"'+s.replace("%","%%")+'"' for s in cmd)
    cmdline += ' --projects "%~dp0."' if action == "new" else ' --project "%~dp0." --projects "%~dp0.."'
    text = HEADER+"setlocal DisableDelayedExpansion\r\nchcp 65001 >nul\r\n"+cmdline+"\r\nif errorlevel 1 pause\r\n"
    return text.encode("utf-8")


def managed_script(path, action, packages):
    if not path.exists() or (not path.is_symlink() and path.read_bytes().startswith(HEADER.encode())):
        path.write_bytes(batch(action, packages))


def shortcuts(project, packages):
    for action, title in [("plan","分镜出稿"), ("ingest","收取候选"), ("build","生成新剪辑"),
                          ("edit","打开剪辑"), ("render","导出无声复看")]:
        p = project / (title+".cmd")
        managed_script(p, action, packages)
    link = project / "Google Flow.url"
    if not link.exists():
        link.write_text("[InternetShortcut]\nURL="+FLOW+"\n", encoding="ascii")


def install(assets, packages, projects, specs):
    tools = ensure_editor(assets, packages, specs["shotcut"])
    (packages/"Art").mkdir(parents=True, exist_ok=True)
    spec = specs["art-harbor"]
    demo = projects / EXAMPLE
    if not demo.exists():
        unpack(assets/spec["file"], spec, demo,
               ["Flow.txt", "board.csv", "cuts/r001/cut.mlt", "cuts/r001/review.mp4", "takes/S020-B.mp4"])
    require((demo/".art-source").is_file(), f"{demo} 是已有目录，未写入。请指定其他美术项目根目录")
    shortcuts(demo, packages)
    new = projects / "新建短片.cmd"
    managed_script(new, "new", packages)
    print("Shotcut", VERSION, tools, "与示例工程就绪", demo)


def new_project(path, packages):
    require(not path.exists(), "该目录已存在，创建时请使用新片名")
    path.mkdir(parents=True)
    (path/"takes").mkdir()
    with (path/"board.csv").open("w", encoding="utf-8-sig", newline="") as f:
        output = csv.writer(f)
        output.writerow(FIELDS)
        for i, name in enumerate(["建立环境", "动作变化", "结果"], 1):
            output.writerow([f"S0{i}0", name, "", 0, 96, "", "", "", "", "", "", 6, 84, ""])
    shutil.copyfile(HERE/"template.txt", path/"Flow.txt")
    shortcuts(path, packages)
    return path


def show_path(p):
    print(p)
    if os.name == "nt":
        os.startfile(str(p))


def remember(projects, project, packages):
    if project.parent != projects:
        return
    spot = packages / "Art" / "current.txt"
    spot.parent.mkdir(parents=True, exist_ok=True)
    pending = spot.with_suffix("."+uuid.uuid4().hex)
    pending.write_text(project.name, encoding="utf-8")
    pending.replace(spot)


def current(projects, packages):
    spot = packages / "Art" / "current.txt"
    if spot.is_file():
        name = spot.read_text(encoding="utf-8")
        if name and Path(name).name == name and name not in (".", ".."):
            path = (projects / name).resolve()
            if path.parent == projects and (path/"board.csv").is_file():
                return path
    return projects / EXAMPLE


def picker(project):
    ps = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    script = r"""
$ErrorActionPreference='Stop'
[Console]::OutputEncoding = New-Object System.Text.UTF8Encoding($false)
Add-Type -AssemblyName System.Windows.Forms
$shot=Import-Csv -LiteralPath $env:ART_BOARD -Encoding UTF8 | Select-Object 镜号,镜名,选片,动作 |
    Out-GridView -OutputMode Single -Title '候选属于哪个镜头？选中一行，按确定。'
if (-not $shot) {exit 0}
$d=New-Object System.Windows.Forms.OpenFileDialog
$d.Title='选择一条已经获准用于本片的素材'
$d.Filter='Video|*.mp4;*.mov;*.webm'
$d.RestoreDirectory=$true
if ($d.ShowDialog() -eq 'OK') { @($shot.镜号,$d.FileName) | ConvertTo-Json -Compress }
"""
    result = subprocess.check_output([str(ps),"-STA","-NoProfile","-Command",script],
                                     env=dict(os.environ,ART_BOARD=str(project/"board.csv")))
    return json.loads(result.decode("utf-8-sig")) if result.strip() else None


def use_shotcut(project, packages, cut=None):
    cut = cut or latest(project)
    binary = editor(packages) / "shotcut.exe"
    require(binary.exists(), "请先用统一入口装配艺术工作站")
    config = packages / "Art" / "profile"
    config.mkdir(exist_ok=True, parents=True)
    subprocess.Popen([str(binary), "--appdata", str(config), str(cut/"cut.mlt")],
                     cwd=binary.parent, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                     stderr=subprocess.DEVNULL)
    print("Shotcut", cut/"cut.mlt")


def stop(packages):
    # Shotcut spawns a child watchdog on Windows. Match both executable and isolated profile.
    ps = Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"
    subprocess.run([str(ps), "-NoProfile", "-NonInteractive", "-Command", r"""
$ErrorActionPreference='Stop'
$profileArg = '(?:^|\s)--appdata\s+"?' + [regex]::Escape($env:ART_PROFILE) + '"?(?:$|\s)'
$apps = @(Get-CimInstance Win32_Process -Filter "Name='shotcut.exe'" | Where-Object {
  $_.ExecutablePath -eq $env:ART_BINARY -and $_.CommandLine -and
  $_.CommandLine.Replace('/','\') -match $profileArg
})
$count=0
foreach ($app in $apps) {
  $p = Get-Process -Id $app.ProcessId -ErrorAction SilentlyContinue
  if ($p -and $p.Path -eq $env:ART_BINARY -and $p.MainWindowHandle -ne 0) {
    if ($p.CloseMainWindow()) { $count++ }
    else { Write-Warning 'Check the editor for an active dialog.' }
  }
}
Write-Host "Shotcut close requests: $count"
"""], check=True, env=dict(os.environ, ART_BINARY=str(editor(packages)/"shotcut.exe"),
                             ART_PROFILE=str(packages/"Art"/"profile")))
    print("仅对本工作站的剪辑窗口请求关闭。若有未保存修改，请在 Shotcut 中处理。浏览器保留。")


def main():
    ap = argparse.ArgumentParser(description="Flow 原生创作与 Shotcut 后期。示例工程为白礁港。")
    ap.add_argument("action", choices=ACTIONS)
    ap.add_argument("--assets", type=Path, default=Path(r"D:\AIOS\packages"))
    ap.add_argument("--packages", type=Path, default=Path(r"D:\Tools\packages"))
    ap.add_argument("--projects", type=Path, default=Path(r"D:\Personal\Projects\Art"))
    ap.add_argument("--project", type=Path, help="指定本次制作文件夹。new 接受尚未创建的目录")
    ap.add_argument("--shot", help="ingest 镜号，如 S020")
    ap.add_argument("--source", type=Path, help="ingest 本次选择的一个视频")
    ap.add_argument("--no-open", action="store_true", help="组接、出稿或导出后不启动窗口")
    args = ap.parse_args()
    packages = args.packages.resolve()
    if args.action == "location":
        print(editor(packages)/"shotcut.exe")
        return
    projects = args.projects.resolve()
    project = args.project.resolve() if args.project else current(projects, packages)
    cmd = args.action
    if cmd == "install":
        specs = {x["id"]:x for x in json.loads(MANIFEST.read_text("utf-8"))["files"]}
        return install(args.assets.resolve(), packages, projects, specs)
    if cmd == "stop":
        return stop(packages)
    if cmd == "new":
        if not args.project:
            project = projects / ("短片-"+when()[:19].replace(":","").replace("T","-"))
        target = new_project(project, packages)
        remember(projects, target, packages)
    elif cmd == "folder":
        target = project
    elif cmd in ("edit", "open"):
        if cmd == "open":
            os.startfile(FLOW)
        if (project/"board.csv").is_file() and not (project/"cuts").is_dir():
            return show_path(project)
        remember(projects, project, packages)
        return use_shotcut(project, packages)
    elif cmd == "ingest":
        require(bool(args.shot) == bool(args.source), "请同时给 --shot 和 --source，或都不填用文件选择器")
        if args.source:
            selected = (args.shot, args.source)
        else:
            require(os.name == "nt", "请指定 --shot 和 --source")
            selected = picker(project)
        if not selected:
            return
        target = ingest(project, editor(packages), selected[0], Path(selected[1]).resolve())
    elif cmd == "plan":
        rows = read_board(project, False)
        d = project/"production"
        d.mkdir(exist_ok=True)
        target = d / ("board-"+when()[:19].replace(":","")+".txt")
        require(not target.exists(), "本秒已经出稿，请稍后重试")
        brief(project, rows, target)
    elif cmd == "build":
        target = assemble(project, editor(packages))
        remember(projects, project, packages)
        if not args.no_open:
            return use_shotcut(project, packages, target)
    else:
        target = review(latest(project), editor(packages))
    if args.no_open:
        print(target)
    else:
        show_path(target)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.SubprocessError, zipfile.BadZipFile, csv.Error) as exc:
        sys.exit(f"艺术工作站　{exc}")
