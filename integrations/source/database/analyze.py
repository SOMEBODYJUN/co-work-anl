# -*- coding: utf-8 -*-
import csv, os, collections
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
rows = list(csv.DictReader(open(os.path.join(BASE, "applicant_cases.csv"), encoding="utf-8")))

T0 = ["北京大学","清华大学","复旦大学","上海交通大学","浙江大学","中国科学技术大学","中国人民大学","南京大学","中国科学院大学"]
T1 = ["中山大学","厦门大学","山东大学","四川大学","武汉大学","南开大学","同济大学","北京师范大学","华东师范大学","大连理工大学","天津大学","西北工业大学","华南理工大学","电子科技大学"]
T15 = ["南方科技大学","上海财经大学","中央财经大学","对外经济贸易大学"]
T2 = ["北京科技大学","北京工业大学","西安电子科技大学","苏州大学","吉林大学","中国地质大学","中国政法大学","福州大学","郑州大学","南京航空航天大学","南京理工大学","华中师范大学","兰州大学","中国海洋大学","首都师范大学","华北电力大学","上海大学","暨南大学"]

def tier(s):
    for k in T0:
        if k in s: return "T0 华五/C9/中科院"
    for k in T1:
        if k in s: return "T1 中九/次九"
    for k in T15:
        if k in s: return "T1.5 特色强校"
    for k in T2:
        if k in s: return "T2 211"
    if "本校" in s or "聊城" in s or "河南大学" in s or "云南" in s: return "T3 本校/双非"
    return "T3 其他/未明"

core = [r for r in rows if r["时效标记"] == "核心(最近一届)"]
print("核心样本", len(core))
tab = collections.defaultdict(collections.Counter)
for r in core:
    tab[r["院校层次"]][tier(r["最终去向"])] += 1
for lvl in ["985","211","双一流(非211)","双非"]:
    if lvl in tab:
        print(f"\n== {lvl} ({sum(tab[lvl].values())}) ==")
        for k, v in tab[lvl].most_common():
            print(f"   {k:<20} {v}")

print("\n== 核心样本去向明细（非T3）==")
for r in core:
    t = tier(r["最终去向"])
    if t != "T3 本校/双非":
        print(f"{r['case_id']} | {r['本科院校']}({r['院校层次']}) | {r['本科专业']} | -> {r['最终去向']} | {t}")

print("\n== 全体学位类型 ==")
print(collections.Counter(r["学位类型"] for r in rows).most_common())
print("\n== 核心样本学位类型 ==")
print(collections.Counter(r["学位类型"] for r in core).most_common())
