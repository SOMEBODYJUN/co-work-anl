# -*- coding: utf-8 -*-
"""登记本轮新增来源与检索记录（按 URL 去重）。"""
import csv, os
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"

def load(name):
    p = os.path.join(BASE, name)
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f)), list(csv.DictReader(f).fieldnames or [])

with open(os.path.join(BASE, "source_registry.csv"), encoding="utf-8") as f:
    r = csv.reader(f); head = next(r); rows = list(r)
print("source header:", head)
idx_url = head.index("链接") if "链接" in head else 2
have = {row[idx_url].strip() for row in rows if len(row) > idx_url}
nid = len(rows) + 1

NEW = [
("西南财经大学数学学院","数启未来—数学学院举办保研经验分享会","https://math.swufe.edu.cn/info/1087/27121.htm","2026-11-03","院系官网","高","5人姓名+专业+去向，含北大汇丰2人、人大直博1人"),
("太原理工大学数学学院","青帆逐梦｜保研留学经验分享交流会","https://math.tyut.edu.cn/info/1008/16223.htm","2026-11-11","院系官网","高","5人姓名+去向，含跨保国科大计算机"),
("河南大学数学与统计学院","数学与统计学院召开2026年保研经验交流会","https://maths.henu.edu.cn/info/1052/22340.htm","2026-10-29","院系官网","高","7人姓名+去向，含南科大、国科大"),
("西南交通大学数学学院","第五届“镜堂计划”就业大讲堂","https://maths.swjtu.edu.cn/info/1149/25954.htm","2026-05-27","院系官网","高","保研2人：中科大、中山"),
("江西财经大学","统计与数据科学学院2026届推免拟录取名单","https://mnews.jxufe.edu.cn/news-show-132752.html","2025-09-29","官方公示","极高","12人姓名+专业+学校，最硬的一类证据"),
("北京工商大学数学与统计学院","职涯规划·保研篇｜王泽","https://stxy.btbu.edu.cn/xgdt/17e6a34657b94dc295d06b15f59d3829.htm","2026-11-19","院系官网","高","个人专访，含六级/竞赛细节"),
("北京工商大学数学与统计学院","职涯规划·保研篇｜吴志阳","https://stxy.btbu.edu.cn/xgdt/4b7302ba97bd440585cab6c141162dd3.htm","2026-11-16","院系官网","高","个人专访，含Python科研项目细节"),
("北京工商大学数学与统计学院","职涯规划·保研篇｜蔡欣辰","https://stxy.btbu.edu.cn/xgdt/7735a767bf7643c881e38804aeb474a9.htm","2026-10-28","院系官网","高","专业绩点第一+省奖，与本人类似度最高"),
("电子科技大学数学科学学院","“数说前程”推免经验分享会","https://www.math.uestc.edu.cn/info/1033/10113.htm","2026-07-13","院系官网","高","6人，含专业第一→复旦、北大、浙大"),
("苏州大学数学科学学院","“学霸去哪儿”升学经验分享会","https://math.suda.edu.cn/a8/a0/c10750a698528/page.htm","2026-05-20","院系官网","高","含GPA3.9/六级558/无论文→南大软件"),
("中央财经大学统计与数学学院","2025届本科毕业生深造率73.4%","https://sam.cufe.edu.cn/info/1059/5666.htm","2025-07-04","院系官网","极高","完整去向表，可作院校层级招录规模证据"),
("福建师范大学数学与统计学院","2025年推免经验分享会","https://www.fjnu.edu.cn/86/e4/c12106a427748/page.htm","2025-10-28","院系官网","中","仅流程，无个人去向"),
("厦门大学数学科学学院","2026年保研经验分享会","https://math.xmu.edu.cn/info/1044/44060.htm","2026-10-27","院系官网","中","列出接收院校集合，无姓名对应"),
]
add = []
for t, ti, u, d, typ, cred, note in NEW:
    if u in have: continue
    add.append([f"S{nid:03d}", t, ti, u, d, typ, cred, note, "2026-12-02"])
    nid += 1
with open(os.path.join(BASE, "source_registry.csv"), "a", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(add)
print("source_registry +", len(add), "总计", len(rows) + len(add))

with open(os.path.join(BASE, "search_log.csv"), encoding="utf-8") as f:
    r = csv.reader(f); sh = next(r); sl = list(r)
print("search header:", sh)
base = len(sl)
LOGS = [
["2026-12-02","数学学院 保研经验分享会 2026 学长学姐 推免 去向 5位","general_search","命中5篇分享会通稿，产出约19个2026届案例","成功",
 "“分享会/交流会”是最优检索词，单篇5-7人；机构名+分享会 组合可批量复制"],
["2026-12-02","数学与统计学院 保研经验交流会 2025 推免 上岸 复旦 人大 名单","general_search","命中名单类公示与通知","成功",
 "“名单/公示”类词可直达官方推免结果表，信息密度最高"],
["2026-12-02","数学科学学院 保研 经验分享 2026届 专业第一 夏令营 优营 中科大 南开","general_search","命中电子科大6人分享会、厦大分享会","部分成功",
 "带“专业第一”“优营”等限定词命中率下降，不如直接“分享会”"],
]
for i, row in enumerate(LOGS):
    sl.append([f"L{base+i+1:03d}"] + row)
with open(os.path.join(BASE, "search_log.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f); w.writerow(sh); w.writerows(sl)
print("search_log +", len(LOGS), "总计", len(sl))
