# -*- coding: utf-8 -*-
"""补充院校升学汇总"""
import csv, os
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
P = os.path.join(BASE, "school_outcomes.csv")
with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); rows = list(csv.reader(f))[1:]
NEW = [
 ["S08","山东师范大学","双非","2026届","未知","48","未知","未知","未知","1(国科大)","0","山大系13(本部8+青岛2+威海3)","0",
  "https://maths.sdnu.edu.cn/info/1011/39801.htm","2026-10-16","48人推免全名单；中国海洋3、东北师大3、南师大2、北科大/地大武汉/石大华东/中南财经政法/湖南大学/江南大学/安徽大学2/合工大/浙江工商各1；本校15"],
 ["S09","广州大学","双非","2026届","未知","未知","75","未知","未知","1(复旦)","6(北航/中山2/东南/北师大2)","中国海洋/北邮2/华南理工/电子科大/太原理工/华南师大3/深大2等","9",
  "https://maths.gzhu.edu.cn/info/1065/10276.htm","2026-07-03","75人升学（含推免/考研/留学），52%进985/211/双一流；名单中标注“保研”者18人"],
 ["S10","河北师范大学","双非","2026届","未知","未知","未知","未知","未知","0","0","东北师大/首都师大/兰州/中央民族/北邮2/矿大北京2/河海/湘潭/西电/华北电力/郑州/对外经贸/东秦等","0",
  "https://sxxy.hebtu.edu.cn/a/newxsgz/mewbyll/index.html","2025-12-03","数学与应用数学专业272人、应用统计41人、数据计算27人；非公费生前37名（13.6%）可到985/强211；**公费师范班31人，排名1-6全部留本校**，方向被定向锁死"],
]
with open(P, "a", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    for r in NEW: w.writerow(r)
print("school_outcomes 现有", len(rows) + len(NEW), "条")
