"""Maintainer build and offline acceptance. Reuses the official platform binaries."""
import argparse
import json
from pathlib import Path
import shutil
import sys
import zipfile

from art import EXAMPLE, HERE, MANIFEST, VERSION, ensure_editor, install
from timeline import (assemble, digest, ingest, latest, probe, read_board, review, run, write, require)


def pin(release, checksum, assets):
    official = {a['name']: a for a in json.loads(release.read_text('utf-8'))['assets']}
    hashes = {name:sha for sha, name in [line.split() for line in checksum.read_text('utf-8').splitlines()]}
    files = []
    for key, suffix, platform in [("shotcut", f"win64-{VERSION}.zip", "windows-x64"),
                                  ("shotcut-source", f"src-{VERSION}.txz", "source")]:
        name = "shotcut-"+suffix
        path = assets/name
        sha = digest(path)
        require(sha == hashes[name] and official[name]["digest"] == "sha256:"+sha and
                path.stat().st_size == official[name]["size"], "上游摘要不一致")
        info = dict(id=key, file=name, version=VERSION, platform=platform, bytes=path.stat().st_size,
                    sha256=sha, source=official[name]["browser_download_url"],
                    license="GPL-3.0-or-later (Shotcut), bundled components per upstream notices")
        if key == "shotcut":
            with zipfile.ZipFile(path) as archive:
                import hashlib
                info["executables"] = {f:hashlib.sha256(archive.read("Shotcut/"+f)).hexdigest()
                                       for f in ["shotcut.exe","melt.exe","ffmpeg.exe","ffprobe.exe"]}
        files.append(info)
    return files


def spec(path):
    return dict(id="art-harbor", file=path.name, version="1.0", platform="portable",
                source="stations/art/demo/post.html + stations/art/demo/capture.cjs + stations/art/timeline.py",
                license="Original demo artwork and text, CC0-1.0", bytes=path.stat().st_size, sha256=digest(path))


def prepare(project, originals, binary):
    project.mkdir()
    (project/"takes").mkdir()
    for name in ["Flow.txt", "board.csv", "start.txt"]:
        write(project/name, (HERE/"demo"/name).read_text(encoding="utf-8-sig"))
    shutil.copyfile(originals/"REF-C07.png", project/"REF-C07.png")
    for name in ["S010-A.mp4","S020-A.mp4","S020-B.mp4","S030-A.mp4"]:
        shutil.copyfile(originals/name, project/"takes"/name)
    cut = assemble(project,binary)
    return review(cut,binary)


def packed(project, archive):
    with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED, compresslevel=4) as z:
        for p in sorted(project.rglob("*")):
            if p.is_file():
                z.write(p, p.relative_to(project).as_posix())


def decode(binary, movie, sec):
    return run(binary,"ffmpeg","-nostdin","-hide_banner","-loglevel","error","-threads","2",
               "-ss",sec,"-i",movie,"-vf","scale=320:180","-frames:v","1",
               "-threads","1","-pix_fmt","rgb24","-f","rawvideo","-")


def error(a,b,y1=0,y2=140):
    require(len(a)==len(b)==320*180*3,"抽帧失败")
    r=slice(960*y1,960*y2)
    return round(sum(abs(x-y) for x,y in zip(a[r],b[r])) / len(a[r]), 3)


def check(bin_dir, project, cut, movie, *, changed=False, compare=True):
    info = probe(bin_dir,movie)
    require(info["codec_name"]=="h264" and not info["audio"] and info["width"]==1280 and info["height"]==720
            and info["avg_frame_rate"]=="24/1" and info["nb_frames"]=="288","复看版不符合镜头表")
    result = {"review":info,"sha256":digest(movie),"shots":{}}
    for k, start in [("S010",0),("S020",4),("S030",8)]:
        take = "B" if changed and k=="S020" else "A"
        src = project / "takes" / f"{k}-{take}.mp4"
        original = decode(bin_dir,src,"1.5")
        frame = decode(bin_dir,movie,str(start+1.5))
        body = error(original,frame)
        caption = error(original,frame,150,168)
        require(body < 6 and caption>body+1.0, f"{k} 原片画面或烧录字幕校验失败 {body} {caption}")
        result["shots"][k]={"take":take,"bodyMAE":body,"captionMAE":caption}
        if compare:
            reference = decode(bin_dir,project/"cuts/r001/review.mp4",str(start+1.5))
            delta = error(reference,frame)
            require(delta>10 if k=="S020" else delta<6, f"{k} 选片替换不符，像素差 {delta}")
            result["shots"][k]["oldVsNewMAE"]=delta
        for suffix in ("IN","OUT"):
            require((cut/"frames"/f"{k}-{suffix}.png").stat().st_size>20000, "缺少首尾帧")
    return result


def exercise(binary, project):
    original = latest(project)
    original_xml = digest(original/"cut.mlt")
    board = project/"board.csv"
    text = board.read_text("utf-8-sig")
    write(board,text.replace("S020-A.mp4","S020-B.mp4").replace("A 的徽记比 B 清楚。B 留作环境占比更大的备选。","复审改用 B。保留更大的海面。"))
    second = assemble(project,binary)
    require(original_xml==digest(original/"cut.mlt"),"精剪被覆盖")
    movie = review(second,binary)
    result = check(binary,project,second,movie,changed=True)
    for invalid in [text.replace("S020-A.mp4","../S020-A.mp4"),text.replace("S020,去信","S010,去信"),
                    text.replace(",6,87,",",6,97,")]:
        write(board,invalid)
        try:
            read_board(project,True)
        except ValueError:
            continue
        raise AssertionError("表格校验失效")
    write(board,text.replace("S020-A.mp4","S020-B.mp4"))
    return result


def main():
    p=argparse.ArgumentParser()
    for a in ["work","assets","originals","binary","release","checksums"]:
        p.add_argument("--"+a, type=Path)
    p.add_argument("--ci",action="store_true")
    args=p.parse_args()
    work=args.work.resolve()
    assets=args.assets.resolve()
    packages=work/"独立 工具"
    projects=work/"创作 作品"
    if args.ci:
        files=json.loads(MANIFEST.read_text("utf-8"))["files"][:2]
        binary=ensure_editor(assets,packages,files[0])
    else:
        files=pin(args.release,args.checksums,assets)
        binary=args.binary.resolve()
    sample=work/"制作样片"
    movie=prepare(sample,args.originals.resolve(),binary)
    first=check(binary,sample,latest(sample),movie,compare=False)
    print(first,flush=True)
    archive=assets/"art-harbor-1.0.zip"
    packed(sample,archive)
    files.append(spec(archive))
    if not args.ci:
        MANIFEST.write_text(json.dumps({"schema":1,"files":files},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    specs={x["id"]:x for x in files}
    install(assets,packages,projects,specs)
    example=projects/EXAMPLE
    board=example/"board.csv"
    write(board,board.read_text("utf-8-sig").replace("船都回了港。","船，回港了。"))
    saved=digest(board)
    install(assets,packages,projects,specs)
    require(digest(board)==saved,"二次装配覆盖了本地修改")
    for _ in range(2):
        candidates=ingest(example,binary,"S020",args.originals.resolve()/"S020-B.mp4")
    require(len(list(candidates.glob("S020-??????????.mp4")))==1,"重复收取产生了第二份文件")
    require(len(list(candidates.glob("S020-??????????.jpg")))==1,"候选四格图缺失")
    second=exercise(binary,example)
    print(second,flush=True)
    (work/"test-result.json").write_text(json.dumps({"original":first, "replacement":second},indent=2),encoding="utf-8")


if __name__=="__main__":
    main()
