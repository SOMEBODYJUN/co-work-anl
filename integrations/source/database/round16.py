# -*- coding: utf-8 -*-
"""第十六轮：按「专业-学校-途径-姓名」四行循环解析，入库"""
import csv, os, re

BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
NEAR = os.path.join(BASE, "cache", "near")
P = os.path.join(BASE, "progression_detail.csv")

with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); rows = list(csv.DictReader(f))
have = {(r["学校"], r["姓名"], r["录取院校"]) for r in rows}
start = max(int(r["id"][1:]) for r in rows if r["id"][1:].isdigit()) + 1

WAYS = {"推免", "考取", "录取", "保研", "拟录取"}
INST = re.compile(r"[\u4e00-\u9fa5]{2,16}(?:大学|学院|研究所|科学院)")
added, reports = 0, []
for fn in os.listdir(NEAR):
    if not fn.endswith(".txt"):
        continue
    school = fn.split("_")[0]
    lines = [l.strip() for l in open(os.path.join(NEAR, fn), encoding="utf-8").read().split("\n")]
    url = lines[0]
    got = []
    for i, l in enumerate(lines):
        if l in WAYS and 0 < i < len(lines) - 1:
            name = lines[i + 1]; sch = lines[i - 1]
            if not re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", name):
                continue
            m = INST.search(sch)
            if not m:
                continue
            got.append((name, m.group(0), l))
    reports.append((school, len(got)))
    for name, dest, way in got:
        if (school, name, dest) in have:
            continue
        have.add((school, name, dest))
        rows.append({"id": f"P{start:03d}", "学校": school, "届别": "2026届", "姓名": name,
                     "班级/专业": "", "录取院校": dest, "录取专业": "", "途径": way,
                     "备注": f"整表公示 | {url}"})
        start += 1; added += 1

with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print("解析:", reports)
print("新增", added, "总", len(rows))
