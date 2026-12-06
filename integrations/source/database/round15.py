# -*- coding: utf-8 -*-
"""第十五轮：途研数学经验入库（严格清洗去向与去向尾巴）"""
import csv, os, re

BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
SRC = os.path.join(BASE, "cache", "baoyantu", "math_cases.csv")
DST = os.path.join(BASE, "applicant_cases.csv")

with open(DST, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); rows = list(csv.DictReader(f))
start = max(int(r["case_id"][1:]) for r in rows if r["case_id"][1:].isdigit()) + 1
have = {r["链接"] for r in rows}

def clean_dest(s):
    if not s:
        return ""
    s = s.split("▲")[0].split("。")[0].split("！")[0].split("详情")[0]
    m = re.search(r"([\u4e00-\u9fa5A-Za-z（）()]{2,20}?(?:大学|学院|研究院|研究所|科学院|中心))", s)
    return m.group(1) if m else s[:18]

def clean_sch(s):
    if not s:
        return ""
    m = re.search(r"([\u4e00-\u9fa5（）()]{2,20}?(?:大学|学院))", s)
    return m.group(1) if m else s[:16]

def clean_rank(s):
    if not s:
        return "", ""
    m = re.search(r"(\d{1,3})\s*[/／]\s*(\d{2,4})", s)
    if m:
        return m.group(1), m.group(2)
    m2 = re.search(r"(\d{1,2})\s*%", s)
    return ("", "") if not m2 else ("", "")

add = 0
with open(SRC, encoding="utf-8-sig") as f:
    for it in csv.DictReader(f):
        blob = it["本科专业"] + " " + it["标题"]
        if not re.search(r"数学|统计|数理|计算科学|大数据", blob):
            continue
        dest = clean_dest(it["最终去向"])
        if not re.search(r"大学|学院|研究所|科学院", dest):
            continue
        if it["链接"] in have:
            continue
        sch = clean_sch(it["本科学校"])
        rank, total = clean_rank(it["排名"])
        deg = "直博" if "直博" in it["标题"] else ("专硕" if "专硕" in it["最终去向"] else "硕士")
        d = {k: "" for k in H}
        d.update({
            "case_id": f"C{start:03d}", "本科院校": sch or "未披露", "院校层次": it["本科层次"] or "未知",
            "本科专业": re.sub(r"[\u4e00-\u9fa5（）]*大学|[\u4e00-\u9fa5（）]*学院", "", it["本科专业"])[:20] or "数学类",
            "申请年份": (it["发布日期"] or "")[:4] + "届", "排名": rank or "未披露",
            "专业人数": total or "未知", "排名百分比": (f"{int(rank)/int(total)*100:.1f}%" if rank and total and int(total) else "未知"),
            "六级": (re.search(r"(\d{3})", it["英语"]).group(1) if re.search(r"(\d{3})", it["英语"]) else "未披露"),
            "竞赛": (it["竞赛"] or "未披露")[:80], "科研": (it["论文"] or it["科研"] or "未披露")[:80],
            "申请目标": dest, "学位类型": deg, "入营": "未知", "考核": it["阶段"] or "未知",
            "优营/结果": "录取", "候补": "无", "拒绝": "未知", "最终去向": dest,
            "原始标题": (it["标题"] or "")[:90], "链接": it["链接"], "发布日期": it["发布日期"],
            "信息完整度": ("高" if rank and it["英语"] else ("中" if rank or it["英语"] else "低")),
            "相似度": "中", "差异说明": "经验库结构化字段（本科/排名/英语/去向）",
            "来源类型": "经验帖(经验库聚合)", "时效标记": ("核心(最近一届)" if (it["发布日期"] or "")[:4] in ("2026", "2027") else "参考(1-3年内)"),
        })
        rows.append(d); start += 1; add += 1

with open(DST, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print("新增", add, "总", len(rows))
