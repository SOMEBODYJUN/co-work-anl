# -*- coding: utf-8 -*-
"""修复：按真实表头重写本轮来源与检索日志。"""
import csv, os
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"
p = os.path.join(BASE, "source_registry.csv")
with open(p, encoding="utf-8-sig") as f:
    r = csv.reader(f); head = next(r); rows = list(r)
head[0] = "source_id"
keep = [x for x in rows if len(x) == len(head)]
dropped = len(rows) - len(keep)
print("表头:", head, "| 保留", len(keep), "| 丢弃错行", dropped)
have = {x[4] for x in keep}
nid = len(keep) + 1

NEW = [
("西南财经大学数学学院","数启未来—数学学院举办保研经验分享会","院系官网","https://math.swufe.edu.cn/info/1087/27121.htm","2026-11-03","可访问","高","案例来源（5人）","含北大汇丰2人、人大直博1人"),
("太原理工大学数学学院","青帆逐梦｜保研留学经验分享交流会","院系官网","https://math.tyut.edu.cn/info/1008/16223.htm","2026-11-11","可访问","高","案例来源（5人）","含跨保国科大计算机"),
("河南大学数学与统计学院","数学与统计学院召开2026年保研经验交流会","院系官网","https://maths.henu.edu.cn/info/1052/22340.htm","2026-10-29","可访问","高","案例来源（7人）","含南科大、国科大"),
("西南交通大学数学学院","第五届“镜堂计划”就业大讲堂","院系官网","https://maths.swjtu.edu.cn/info/1149/25954.htm","2026-05-27","可访问","高","案例来源（2人）","中科大、中山"),
("江西财经大学","统计与数据科学学院2026届推免拟录取名单","官方公示","https://mnews.jxufe.edu.cn/news-show-132752.html","2025-09-29","可访问","极高","案例来源（12人）","姓名+专业+学校，最硬的一类证据"),
("北京工商大学数学与统计学院","职涯规划·保研篇｜王泽","院系官网","https://stxy.btbu.edu.cn/xgdt/17e6a34657b94dc295d06b15f59d3829.htm","2026-11-19","可访问","高","案例来源（1人）","个人专访，含六级/竞赛细节"),
("北京工商大学数学与统计学院","职涯规划·保研篇｜吴志阳","院系官网","https://stxy.btbu.edu.cn/xgdt/4b7302ba97bd440585cab6c141162dd3.htm","2026-11-16","可访问","高","案例来源（1人）","含Python科研项目细节"),
("北京工商大学数学与统计学院","职涯规划·保研篇｜蔡欣辰","院系官网","https://stxy.btbu.edu.cn/xgdt/7735a767bf7643c881e38804aeb474a9.htm","2026-10-28","可访问","高","案例来源（1人）","专业绩点第一+省奖，与本人类似度最高"),
("电子科技大学数学科学学院","“数说前程”推免经验分享会","院系官网","https://www.math.uestc.edu.cn/info/1033/10113.htm","2026-07-13","可访问","高","案例来源（6人）","含专业第一→复旦、北大、浙大"),
("苏州大学数学科学学院","“学霸去哪儿”升学经验分享会","院系官网","https://math.suda.edu.cn/a8/a0/c10750a698528/page.htm","2026-05-20","可访问","高","案例来源（5人）","GPA3.9/六级558/无论文→南大软件"),
("中央财经大学统计与数学学院","2025届本科毕业生深造率73.4%","院系官网","https://sam.cufe.edu.cn/info/1059/5666.htm","2025-07-04","可访问","极高","院校层级招录规模证据","完整去向表"),
("福建师范大学数学与统计学院","2025年推免经验分享会","院系官网","https://www.fjnu.edu.cn/86/e4/c12106a427748/page.htm","2025-10-28","可访问","中","流程参考","仅流程，无个人去向"),
("厦门大学数学科学学院","2026年保研经验分享会","院系官网","https://math.xmu.edu.cn/info/1044/44060.htm","2026-10-27","可访问","中","接收院校集合","无姓名对应"),
]
add = []
for plat, title, typ, url, d, acc, cred, use, note in NEW:
    if url in have: continue
    add.append([f"S{nid:03d}", title, plat, typ, url, d, acc, cred, use, note])
    nid += 1
with open(p, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(head); w.writerows(keep + add)
print("source_registry 新增", len(add), "总计", len(keep) + len(add))

# ---- search_log ----
q = os.path.join(BASE, "search_log.csv")
with open(q, encoding="utf-8-sig") as f:
    r = csv.reader(f); sh = next(r); sl = list(r)
sh[0] = "log_id"
sl = [x for x in sl if len(x) == len(sh)]
print("search表头:", sh, "现有", len(sl))
base = len(sl)
LOGS = [
("2026-12-02","general_search","数学学院 保研经验分享会 2026 学长学姐 推免 去向 5位","5 篇分享会通稿","约 19 个 2026 届案例","成功：机构名+“分享会”是最优检索式，单篇 5–7 人"),
("2026-12-02","general_search","数学与统计学院 保研经验交流会 2025 推免 上岸 复旦 人大 名单","名单类公示与通知","12 人（江西财经）","成功：“名单/公示”直达官方推免结果表，信息密度最高"),
("2026-12-02","general_search","数学科学学院 保研 经验分享 2026届 专业第一 夏令营 优营 中科大 南开","电子科大 6 人分享会、厦大分享会","约 6 个","部分成功：加“专业第一/优营”等限定词反而降召回"),
]
rows = [[f"L{base+i+1:03d}"] + list(x) for i, x in enumerate(LOGS)]
with open(q, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(sh); w.writerows(sl + rows)
print("search_log 新增", len(rows), "总计", len(sl) + len(rows))
