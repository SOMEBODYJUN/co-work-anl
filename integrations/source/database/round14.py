# -*- coding: utf-8 -*-
"""补 4 条济南大学「保研学子」系列"""
import csv, os
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
P = os.path.join(BASE, "applicant_cases.csv")
with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); rows = list(csv.DictReader(f))
start = max(int(r["case_id"][1:]) for r in rows if r["case_id"][1:].isdigit()) + 1
NEW = [
 ("魏依澜","北京邮电大学 人工智能学院 人工智能","https://math.ujn.edu.cn/","保研学子魏依澜"),
 ("常新菲","北京林业大学 应用统计","https://math.ujn.edu.cn/","保研学子常新菲"),
 ("葛伟","中国海洋大学 数学","https://math.ujn.edu.cn/","保研学子葛伟"),
 ("宋裴菲","电子科技大学 应用数学","https://math.ujn.edu.cn/","保研学子宋裴菲"),
]
for name, dest, url, title in NEW:
    d = {k: "" for k in H}
    d.update({"case_id": f"C{start:03d}", "本科院校": "济南大学", "院校层次": "双非", "本科专业": "数学类",
              "申请年份": "2026届", "排名": "未披露", "专业人数": "未知", "排名百分比": "未知", "六级": "未披露",
              "竞赛": "未披露", "科研": "未披露", "申请目标": dest, "学位类型": "硕士", "入营": "未知",
              "考核": "未知", "优营/结果": "录取", "候补": "无", "拒绝": "未知", "最终去向": dest,
              "原始标题": f"{title}｜{name}→{dest}", "链接": url, "发布日期": "2026",
              "信息完整度": "低", "相似度": "中", "差异说明": "济南大学「保研学子」栏目枚举所得，原文以经历叙述为主",
              "来源类型": "高校官网(栏目枚举)", "时效标记": "核心(最近一届)"})
    rows.append(d); start += 1
with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(rows)
print("总", len(rows))
