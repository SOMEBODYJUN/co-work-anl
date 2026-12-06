# -*- coding: utf-8 -*-
"""数据清洗：修「同上」标题、去王钟敏重复行"""
import csv, os
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
P = os.path.join(BASE, "applicant_cases.csv")
with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); rows = list(csv.DictReader(f))

# 1) 王钟敏 去重：保留信息完整度更高的一条
wm = [r for r in rows if "王钟敏" in r["原始标题"]]
if len(wm) > 1:
    keep = sorted(wm, key=lambda r: {"高": 3, "中": 2, "低": 1}.get(r["信息完整度"], 0), reverse=True)[0]
    rows = [r for r in rows if ("王钟敏" not in r["原始标题"]) or r is keep]
    print("王钟敏保留", keep["case_id"], "删", len(wm) - 1)

# 2) 「同上」标题修复
n = 0
for r in rows:
    if r["原始标题"].strip() in ("同上", ""):
        r["原始标题"] = f"高校官网整表公示｜{r['本科院校']}→{r['最终去向']}"
        n += 1
print("修复同上标题", n)

with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print("总", len(rows))
