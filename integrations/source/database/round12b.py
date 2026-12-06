# -*- coding: utf-8 -*-
"""修正：删掉上一轮误入库的18条，用更严格规则重建"""
import os, re, csv, glob
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
RAW = os.path.join(BASE, "cache", "raw")
P = os.path.join(BASE, "applicant_cases.csv")

with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0)
    allrows = list(csv.DictReader(f))

before = len(allrows)
allrows = [r for r in allrows if r["来源类型"] != "高校官网(栏目枚举)"]
print("回滚", before - len(allrows), "行")

blob = "\n".join(r["原始标题"] + r["差异说明"] for r in allrows)

def grab(t, pats):
    for p in pats:
        m = re.search(p, t)
        if m:
            return m.group(1).strip()
    return ""

new = []
for path in sorted(glob.glob(os.path.join(RAW, "k*.txt"))):
    with open(path, encoding="utf-8") as f:
        lines = [l.rstrip() for l in f]
    title = lines[0].lstrip("# ").strip()
    url = lines[1].lstrip("# ").strip()
    t = "\n".join(lines[3:])
    name = grab(t, [r"姓名[：:]\s*([\u4e00-\u9fa5]{2,4})"])
    cls = grab(t, [r"班级[：:]\s*([^\n]{2,16})"])
    dest = grab(t, [r"推免院校及专业[：:]\s*([^\n]{2,40})", r"推免院校[：:]\s*([^\n]{2,40})"])
    if not name or not dest:
        continue
    if name in blob:          # 已入库（按姓名粗去重）
        continue
    six = ""
    m = re.search(r"(?:六级|CET-?6|英语六级)[^0-9]{0,8}([4-6][0-9]{2})", t)
    if m:
        six = m.group(1)
    paper = grab(t, [r"((?:SCI|EI|CSSCI)[^。；\n]{0,26})"])
    comps = sorted(set(re.findall(
        r"(全国大学生数学建模竞赛|全国大学生数学竞赛|美国大学生数学建模竞赛|美赛|正大杯|统计建模大赛|蓝桥杯|挑战杯|互联网\+)", t)))
    nid = f"C{max(int(r['case_id'][1:]) for r in allrows if r['case_id'][1:].isdigit()) + 1:03d}"
    note = f"官网保研经验帖原文；班级{cls}；" + (f"六级{six}；" if six else "") + \
           (f"{paper}；" if paper else "") + (("竞赛：" + "/".join(comps) + "；") if comps else "")
    note += "该帖披露的最具体内容是流程与心态，非硬指标"
    d = {k: "" for k in H}
    d.update({"case_id": nid, "本科院校": "济南大学", "院校层次": "双非", "本科专业": cls or "数学类",
              "申请年份": "2026届", "排名": "未披露", "专业人数": "未知", "排名百分比": "未知",
              "六级": six or "未披露", "竞赛": "/".join(comps) or "未披露", "科研": paper or "未披露",
              "申请目标": dest, "学位类型": "硕士", "入营": "未知", "考核": "未知", "优营/结果": "录取",
              "候补": "无", "拒绝": "未知", "最终去向": dest,
              "原始标题": f"{title.split('-')[0]}｜{name}→{dest}", "链接": url, "发布日期": "2026",
              "信息完整度": "中", "相似度": "高", "差异说明": note,
              "来源类型": "高校官网(栏目枚举)", "时效标记": "核心(最近一届)"})
    allrows.append(d); new.append(d); blob += name

with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(allrows)
print("新增", len(new), "总", len(allrows))
for r in new:
    print("  ", r["原始标题"][:52], "|", r["最终去向"][:22], "|", r["六级"])
