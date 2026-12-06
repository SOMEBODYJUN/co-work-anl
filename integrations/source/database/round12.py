# -*- coding: utf-8 -*-
"""把 cache/raw/k*.txt 中可确认的案例入库（济南大学经验帖为主）"""
import os, re, csv, glob
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
RAW = os.path.join(BASE, "cache", "raw")
P = os.path.join(BASE, "applicant_cases.csv")

with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0)
    cases = list(csv.DictReader(f))
have = {(r["本科院校"], r["最终去向"]) for r in cases}
have_names = {r["原始标题"].split("｜")[-1].split("→")[0] for r in cases if "｜" in r["原始标题"]}

def grab(t, pats):
    for p in pats:
        m = re.search(p, t)
        if m:
            return m.group(1).strip()
    return ""

rows = []
for path in sorted(glob.glob(os.path.join(RAW, "k*.txt"))):
    with open(path, encoding="utf-8") as f:
        lines = [l.rstrip() for l in f]
    head = lines[:3]
    title = head[0].lstrip("# ").strip()
    url = head[1].lstrip("# ").strip()
    t = "\n".join(lines[3:])
    name = grab(t, [r"姓名[：:]\s*([\u4e00-\u9fa5]{2,4})"])
    cls = grab(t, [r"班级[：:]\s*([^\n]{2,16})"])
    dest = grab(t, [r"推免院校及专业[：:]\s*([^\n]{2,40})", r"推免院校[：:]\s*([^\n]{2,40})"])
    if not name or not dest:
        continue
    if name in have_names:
        continue
    six = grab(t, [r"六级[^0-9]{0,10}([0-9]{3})", r"CET[- ]?6[^0-9]{0,8}([0-9]{3})", r"英语六级[^0-9]{0,8}([0-9]{3})"])
    rk = grab(t, [r"排名[^0-9]{0,6}([0-9]{1,3}\s*/\s*[0-9]{2,4})", r"([0-9]{1,3}/[0-9]{2,4})"])
    pct = grab(t, [r"前\s*([0-9]{1,2}(?:\.[0-9])?%)"])
    paper = grab(t, [r"((?:SCI|EI|CSSCI|核心)[^。；\n]{0,28})"])
    comps = sorted(set(re.findall(r"(全国大学生数学建模竞赛|全国大学生数学竞赛|美国大学生数学建模竞赛|美赛|正大杯|统计建模大赛|数学竞赛|蓝桥杯|挑战杯|互联网\+)", t)))
    tips = ""
    m = re.search(r"(?:建议|经验|心得)[^。]{0,120}。", t)
    if m:
        tips = m.group(0)[:110]
    note = f"官网保研经验帖原文：{cls.strip()}；年级/专业名次未给全；"
    if six: note += f"六级{six}；"
    if rk: note += f"排名{rk}；"
    if pct: note += f"前{pct}；"
    if paper: note += f"{paper}；"
    if comps: note += "竞赛：" + "/".join(comps) + "；"
    if tips: note += "建议：" + tips
    nid = f"C{max(int(r['case_id'][1:]) for r in cases if r['case_id'][1:].isdigit()) + 1:03d}"
    d = {k: "" for k in H}
    d.update({"case_id": nid, "本科院校": "济南大学", "院校层次": "双非", "本科专业": cls.strip() or "数学类",
              "申请年份": "2026届", "排名": rk or "未披露", "专业人数": "未知", "排名百分比": pct or "未知",
              "六级": six or "未披露", "竞赛": "/".join(comps) or "未披露", "科研": paper or "未披露",
              "申请目标": dest, "学位类型": "硕士", "入营": "未知", "考核": "未知", "优营/结果": "录取",
              "候补": "无", "拒绝": "未知", "最终去向": dest, "原始标题": f"{title.split('-')[0]}｜{name}→{dest}",
              "链接": url, "发布日期": "2026", "信息完整度": "中", "相似度": "高", "差异说明": note,
              "来源类型": "高校官网(栏目枚举)", "时效标记": "核心(最近一届)"})
    cases.append(d); rows.append(d); have_names.add(name)

with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(cases)
print("新增", len(rows), "总", len(cases))
for r in rows:
    print(" ", r["原始标题"][:60], "|", r["最终去向"][:24], "|", r["六级"], r["排名"])
