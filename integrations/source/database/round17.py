# -*- coding: utf-8 -*-
"""第十七轮：对全部已下载页面重扫「四行循环」+严格表格模式，入库
扫描目录：cache/near, cache/rank, cache/rank2, cache/mass, cache/list
"""
import csv, os, re

BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
DIRS = ["near", "rank", "rank2", "mass", "list"]
P = os.path.join(BASE, "progression_detail.csv")

with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); rows = list(csv.DictReader(f))
have = {(r["学校"], r["姓名"], r["录取院校"]) for r in rows}
start = max(int(r["id"][1:]) for r in rows if r["id"][1:].isdigit()) + 1

WAYS = {"推免", "考取", "录取", "保研", "拟录取", "考研"}
INST = re.compile(r"[\u4e00-\u9fa5]{2,16}(?:大学|学院|研究所|科学院)")
BADN = re.compile(r"大学|学院|研究|中心|第|届|年|专业|班级|姓名|序号|合计|小计|本科|硕士|博士|推免|保研|升学|就业|名单|电话|邮箱")

def parse_cycle(lines):
    got = []
    for i, l in enumerate(lines):
        if l in WAYS and 0 < i < len(lines) - 1:
            nm, sch = lines[i + 1], lines[i - 1]
            if not re.fullmatch(r"[\u4e00-\u9fa5]{2,4}", nm):
                continue
            m = INST.search(sch)
            if m:
                got.append((nm, m.group(0), l))
    return got

def parse_table(lines):
    got = []
    for l in lines:
        if not (4 <= len(l) <= 60):
            continue
        m = re.match(r"^\s*[\d.、]*\s*([\u4e00-\u9fa5]{2,3})\s*[\s　|｜]+([\u4e00-\u9fa5]{2,16}(?:大学|学院|研究所|科学院))", l)
        if not m:
            continue
        nm, d = m.group(1), m.group(2)
        if BADN.search(nm) or len(d) < 5:
            continue
        got.append((nm, d, ""))
    return got

added, rep = 0, []
for d in DIRS:
    root = os.path.join(BASE, "cache", d)
    if not os.path.isdir(root):
        continue
    for fn in os.listdir(root):
        if not fn.endswith(".txt"):
            continue
        path = os.path.join(root, fn)
        lines = [x.strip() for x in open(path, encoding="utf-8", errors="ignore").read().split("\n")]
        if len(lines) < 4:
            continue
        url = lines[0] if lines[0].startswith("http") else ""
        school = fn.split("_")[0]
        got = parse_cycle(lines)
        if len(got) < 5:
            got2 = parse_table(lines)
            got = got2 if len(got2) >= 5 else got
        if len(got) < 5:
            continue
        n0 = added
        for nm, dest, way in got:
            if (school, nm, dest) in have:
                continue
            have.add((school, nm, dest))
            rows.append({"id": f"P{start:03d}", "学校": school, "届别": "2026届", "姓名": nm,
                         "班级/专业": "", "录取院校": dest, "录取专业": "", "途径": way or "未标注",
                         "备注": f"页面重扫 | {url or path}"})
            start += 1; added += 1
        if added > n0:
            rep.append((d, fn[:26], len(got), added - n0))

with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
for r in sorted(rep, key=lambda x: -x[3])[:20]:
    print("  ", r)
print("新增", added, "总", len(rows))
