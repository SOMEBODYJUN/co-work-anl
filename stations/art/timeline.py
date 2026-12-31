"""Build native Shotcut timeline XML and the accompanying unburnt frames."""
import csv
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path

FPS = 24
WIDTH, HEIGHT = 1280, 720
FIELDS = "镜号 镜名 选片 起帧 长度 机位 动作 首帧 尾帧 承接 字幕 字幕进 字幕出 选片理由".split()


def digest(path):
    with path.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def when():
    return datetime.now().astimezone().isoformat(timespec='seconds')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def write(path, text):
    path.write_text(text, encoding="utf-8-sig")


def run(bin_dir, exe, *args, cwd=None, timeout=900):
    app = bin_dir / (exe + (".exe" if os.name == "nt" else ""))
    env = dict(os.environ)
    if os.name != "nt":
        env.setdefault("QT_QPA_PLATFORM", "offscreen")
    proc = subprocess.run([str(app), *map(str, args)], cwd=cwd, env=env, timeout=timeout,
                          stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode:
        raise ValueError(f"{exe} ({proc.returncode}) {proc.stderr[-1600:].decode('utf-8', 'replace')}")
    return proc.stdout


def probe(bin_dir, path):
    data = run(bin_dir, "ffprobe", "-v", "error", "-protocol_whitelist", "file",
               "-format_whitelist", "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm",
               "-show_entries", "stream=codec_type,codec_name,width,height,nb_frames,duration,avg_frame_rate",
               "-of", "json", path)
    streams = json.loads(data)["streams"]
    videos = [s for s in streams if s["codec_type"] == "video"]
    require(videos, f"{path.name} 没有可用视频流")
    return dict(videos[0], audio=any(s['codec_type'] == 'audio' for s in streams))


def ffmpeg(bin_dir, *args):
    return run(bin_dir, "ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error",
               "-filter_threads", "2", "-threads", "2", "-protocol_whitelist", "file", *args)


def read_board(project, selected):
    with (project / "board.csv").open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        require(reader.fieldnames == FIELDS, "请保留原 CSV 表头和列顺序，并保存为 UTF-8 CSV")
        rows = list(reader)
    require(rows, "board.csv 中还没有镜头")
    ids = set()
    for rn, row in enumerate(rows, 2):
        require(None not in row and None not in row.values(), f"第 {rn} 行列数不对")
        k = row["镜号"]
        require(re.fullmatch(r"S[0-9]{3,5}", k) and k not in ids, f"镜号无效或重复，第 {rn} 行，请用 S010 这样的编号")
        ids.add(k)
        for field in ["镜名", "机位", "动作", "首帧", "尾帧", "承接"] + (["选片理由"] if selected else []):
            require(row[field].strip(), f"{k} 缺少{field}")
        for field in ["起帧", "长度"] + (["字幕进", "字幕出"] if row["字幕"].strip() else []):
            require(re.fullmatch("[0-9]{1,6}", row[field]), f"{k} 的{field}须填非负整数")
            row[field] = int(row[field])
        require(row["长度"] > 0, f"{k} 长度须大于 0")
        if row["字幕"].strip():
            require(0 <= row["字幕进"] < row["字幕出"] <= row["长度"], f"{k} 字幕超出镜长")
            require("\n\n" not in row["字幕"].replace("\r", ""), f"{k} 字幕内不能有空行")
        if selected:
            name = row["选片"]
            require(re.fullmatch(k + r"-[A-Za-z0-9_-]{1,36}\.(?i:mp4|mov|webm)", name),
                    f"{k} 请将素材命名为 {k}-A.mp4 等，放在 takes 并填写选片")
            src = project / "takes" / name
            require(src.is_file() and src.resolve().parent == project / "takes", f"未找到本项目中的 {name}")
    return rows


def tc(frame, sep="."):
    sec, ms = divmod(round(frame * 1000 / FPS), 1000)
    minutes, sec = divmod(sec, 60)
    return f"{minutes//60:02}:{minutes%60:02}:{sec:02}{sep}{ms:03}"


def brief(project, rows, target):
    lines = [(project / "Flow.txt").read_text(encoding="utf-8-sig").strip(), "", "逐镜交接　｜　24 fps　·　16:9　·　无声"]
    pos = 0
    for r in rows:
        n = r["长度"]
        lines += ["", f"{r['镜号']}　{r['镜名']}　{tc(pos)} → {tc(pos+n)}　取 {n/FPS:.2f} 秒",
                  f"{r['机位']}。{r['动作']}", "入画　"+r['首帧'], "出画　"+r['尾帧'],
                  "剪接　"+r["承接"], "剪辑字幕（勿画进视频）　"+r["字幕"]]
        if r["选片"]:
            lines += ["本地候选　"+r["选片"]+"　"+r["选片理由"]]
        pos += n
    write(target, "\n".join(lines)+"\n")


def subtitle_text(rows):
    pos = 0
    cues = []
    for r in rows:
        if r["字幕"].strip():
            a, b = tc(pos+r["字幕进"], ","), tc(pos+r["字幕出"], ",")
            cues.append(f"{len(cues)+1}\n{a} --> {b}\n{r['字幕'].strip()}\n")
        pos += r["长度"]
    return "\n".join(cues)


def prop(node, key, val):
    ET.SubElement(node, "property", name=key).text = str(val)


def props(node, pairs):
    for key, val in pairs.items():
        prop(node, key, val)


def make_xml(rows, subs, dest):
    """Only the prepared local takes are referenced. The file travels with this cut folder."""
    frames = sum(r["长度"] for r in rows)
    root = ET.Element("mlt", LC_NUMERIC="C", title="Shotcut")
    ET.SubElement(root, "profile", description="HD 720p 24 fps", width=str(WIDTH), height=str(HEIGHT),
                  progressive="1", sample_aspect_num="1", sample_aspect_den="1",
                  display_aspect_num="16", display_aspect_den="9", frame_rate_num=str(FPS),
                  frame_rate_den="1", colorspace="709")

    def clip(r, key):
        chain = ET.SubElement(root, "chain", id=key+r["镜号"], out=tc(r['长度']-1))
        props(chain, {"length":tc(r["长度"]), "eof":"pause", "resource":f"media/{r['镜号']}.mp4",
                      "mlt_service":"avformat", "audio_index":-1, "video_index":0,
                      "shotcut:caption":r["镜号"]+"  "+r["镜名"], "shotcut:comment":r["选片理由"]})

    def entries(playlist, prefix):
        for r in rows:
            ET.SubElement(playlist, "entry", producer=prefix+r["镜号"],
                          **{"in":tc(0), "out":tc(r['长度']-1)})

    for r in rows:
        clip(r, "bin")
    main = ET.SubElement(root, "playlist", id="main_bin")
    prop(main, "shotcut:playlist", 1)
    entries(main, "bin")
    black = ET.SubElement(root, "producer", id="black", out=tc(frames-1))
    props(black, {"resource":"0", "mlt_service":"color", "length":tc(frames), "set.test_audio":0})
    bg = ET.SubElement(root, "playlist", id="background")
    ET.SubElement(bg, "entry", producer="black", **{"in":tc(0), "out":tc(frames-1)})
    for r in rows:
        clip(r, "film")
    track = ET.SubElement(root, "playlist", id="playlist0")
    props(track, {"shotcut:video":1, "shotcut:name":"V1"})
    entries(track, "film")
    tractor = ET.SubElement(root, "tractor", id="tractor0", title="Shotcut", out=tc(frames-1))
    props(tractor, {"shotcut":1, "shotcut:projectAudioChannels":2, "shotcut:trackHeight":86,
                    "shotcut:scaleFactor":round(min(5, 930/frames),4),
                    "shotcut:projectNote":"手工修改请保存本版。字幕在字幕面板，镜头与选片如下。\n" +
                    "\n".join(f"{r['镜号']} {r['镜名']}　{r['选片']}　{r['承接']}" for r in rows)})
    markers = ET.SubElement(tractor, "properties", name="shotcut:markers")
    pos = 0
    for i, r in enumerate(rows):
        marker = ET.SubElement(markers, "properties", name=str(i))
        props(marker, {"start":tc(pos), "end":tc(pos+r['长度']-1),
                       "text":r["镜号"]+"  "+r["镜名"], "color":("#228881","#C25030","#286481")[i%3]})
        pos += r["长度"]
    ET.SubElement(tractor, "track", producer="background")
    ET.SubElement(tractor, "track", producer="playlist0")
    mix = ET.SubElement(tractor, "transition", id="transition0")
    props(mix, {"a_track":0, "b_track":1, "mlt_service":"mix", "always_active":1, "sum":1})
    blend = ET.SubElement(tractor, "transition", id="transition1")
    props(blend, {"a_track":0, "b_track":1, "mlt_service":"frei0r.cairoblend", "disable":1})
    if subs:
        feed = ET.SubElement(tractor, "filter", id="filter0")
        props(feed, {"mlt_service":"subtitle_feed", "feed":"ZH", "lang":"zho", "shotcut:hidden":1, "text":subs})
        burn = ET.SubElement(tractor, "filter", id="filter1")
        props(burn, {"mlt_service":"subtitle", "shotcut:filter":"subtitles", "feed":"ZH",
                     "family":"Microsoft YaHei", "weight":700, "size":36, "shotcut:usePointSize":1,
                     "fgcolour":"#FFFFF5DC", "olcolour":"#FF103D48", "outline":4,
                     "bgcolour":"#00000000", "geometry":"10%/76%:80%x16%", "halign":"center",
                     "valign":"bottom", "opacity":1})
    ET.indent(root, space="  ")
    ET.ElementTree(root).write(dest, encoding="utf-8", xml_declaration=True)


def normalize(bin_dir, source, file, start, length):
    before = probe(bin_dir, source)
    video = (f"fps={FPS},trim=start_frame={start}:end_frame={start+length},setpts=PTS-STARTPTS,"
             f"scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=decrease:force_divisible_by=2,"
             f"pad={WIDTH}:{HEIGHT}:(ow-iw)/2:(oh-ih)/2:color=0x103D48,setsar=1")
    ffmpeg(bin_dir, "-format_whitelist", "mov,mp4,m4a,3gp,3g2,mj2,matroska,webm", "-i", source,
           "-map", "0:v:0", "-vf", video, "-an", "-map_metadata", "-1", "-c:v", "libx264",
           "-crf", "16", "-threads", "2", "-preset", "fast", "-pix_fmt", "yuv420p", file)
    after = probe(bin_dir, file)
    require(int(after.get("nb_frames", 0)) == length and not after["audio"],
            f"{source.name} 从第 {start} 帧开始不足 {length} 帧，检查帧率和片长")
    return before


def assemble(project, bin_dir):
    rows = read_board(project, True)
    parent = project / "cuts"
    parent.mkdir(exist_ok=True)
    # Allocate a fresh output only after a complete build. No previous cut is ever regenerated.
    num = max((int(p.name[1:]) for p in parent.glob("r*") if p.name[1:].isdigit()), default=0)+1
    cut = parent / f"r{num:03}"
    with tempfile.TemporaryDirectory(dir=parent, prefix=".preparing-") as tmp:
        stage = Path(tmp)
        (stage / "media").mkdir()
        frames = stage / "frames"
        frames.mkdir()
        sources = []
        for row in rows:
            k = row["镜号"]
            src = project / "takes" / row["选片"]
            out = stage / "media" / (k+".mp4")
            source_hash = digest(src)
            info = normalize(bin_dir, src, out, row["起帧"], row["长度"])
            require(digest(src) == source_hash, f"{src.name} 组接时发生变动，请等下载完成")
            for n, label in [(0,"IN"), (row["长度"]-1,"OUT")]:
                ffmpeg(bin_dir, "-i", out, "-vf", f"select=eq(n\\, {n})", "-frames:v", "1",
                       "-threads", "1", "-update", "1", frames / f"{k}-{label}.png")
                require((frames / f"{k}-{label}.png").is_file(), f"{k} 提取首尾帧失败")
            sources.append({"id":k, "take":src.name, "sha256":source_hash, "source":info,
                            "clipSha256":digest(out), "from24":row["起帧"], "length24":row["长度"]})
        subs = subtitle_text(rows)
        write(stage / "captions.srt", subs)
        brief(project, rows, stage / "production.txt")
        shutil.copyfile(project / "board.csv", stage / "board.csv")
        make_xml(rows, subs, stage / "cut.mlt")
        (stage / "sources.json").write_text(json.dumps(
            {"assembled":when(), "fps":FPS, "audio":False, "shots":sources}, ensure_ascii=False, indent=2),
            encoding="utf-8")
        require(not cut.exists(), "存在并行组接，请重试")
        stage.rename(cut)
    return cut


def latest(project):
    choices = [p for p in (project/"cuts").glob("r*") if p.name[1:].isdigit() and (p/"cut.mlt").is_file()]
    require(choices, "还没有剪辑工程，请按 board.csv 选片后先生成新剪辑")
    return max(choices, key=lambda d: int(d.name[1:]))


def ingest(project, bin_dir, shot, source):
    """Copy exactly one explicit local video and sample four frames. No downloads folder scan."""
    require(source.is_file() and source.suffix.lower() in (".mp4",".mov",".webm"), "请选择本地 MP4、MOV 或 WebM")
    with (project/"board.csv").open("r",encoding="utf-8-sig", newline="") as f:
        ids = [row["镜号"] for row in csv.DictReader(f)]
    require(re.fullmatch("S[0-9]{3,5}", shot) and ids.count(shot)==1, "请在镜头表中指定唯一镜号")
    folder = project/"takes"
    require(folder.is_dir() and folder.resolve().parent == project, "请检查本项目的 takes 目录")
    sha = digest(source)
    stem = shot+"-"+sha[:10]
    target = folder/(stem+source.suffix.lower())
    sheet = folder/(stem+".jpg")
    info = probe(bin_dir, source)
    duration = float(info.get("duration",0))
    with tempfile.TemporaryDirectory(dir=folder, prefix=".receiving-") as tmp:
        if not target.exists():
            pending = Path(tmp)/target.name
            shutil.copyfile(source, pending)
            require(digest(pending)==sha and not target.exists(), "源文件仍在变化，稍后重试")
            pending.rename(target)
        require(not target.is_symlink() and digest(target)==sha, f"已保留已有同名文件 {target.name}")
        if not sheet.exists() and duration>0:
            picture = Path(tmp)/sheet.name
            ffmpeg(bin_dir, "-i", target, "-vf",
                   f"fps={4/duration},scale=448:252:force_original_aspect_ratio=decrease,"
                   "pad=448:252:(ow-iw)/2:(oh-ih)/2:color=0x103D48,setsar=1,tile=2x2",
                   "-frames:v","1","-update","1","-q:v","3",picture)
            if picture.is_file() and not sheet.exists():
                picture.rename(sheet)
    print("候选已收取，确认选用时将此文件名填入 board.csv 的选片列", target.name)
    return folder


def review(cut, bin_dir):
    """Render the saved native edit. Re-running never replaces a user's review."""
    title = "review"
    out = cut / (title+".mp4")
    i = 1
    while out.exists():
        i += 1
        out = cut / f"{title}-{i:02}.mp4"
    with tempfile.TemporaryDirectory(dir=cut, prefix=".review-") as tmp:
        movie = Path(tmp) / "out.mp4"
        run(bin_dir, "melt", "-silent", "-abort", "xml:cut.mlt", "-consumer",
            "avformat:"+movie.relative_to(cut).as_posix(), "f=mp4", "vcodec=libx264", "threads=2",
            "real_time=-1", "crf=17", "preset=fast", "pix_fmt=yuv420p", "an=1", "audio_off=1",
            "movflags=+faststart", cwd=cut, timeout=3600)
        check = probe(bin_dir, movie)
        require(not check["audio"] and int(check["nb_frames"]) > 0, "复看版无帧或意外带声")
        require(not out.exists(), "已有同名文件，请重新导出")
        movie.rename(out)
    return out
