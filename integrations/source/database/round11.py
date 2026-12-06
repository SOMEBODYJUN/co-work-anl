# -*- coding: utf-8 -*-
"""第十一轮：考核制度补充 + 复习资源表 + 若干案例"""
import csv, os
BASE = r"C:\Users\zhouj\Doubao\chats\2026-12-02\new-chat\math-grad-research"

# 1) exam_format 追加
P = os.path.join(BASE, "exam_format.csv")
with open(P, encoding="utf-8-sig") as f:
    H = next(csv.reader(f)); f.seek(0); ex = list(csv.DictReader(f))
NEW_E = [
 {"id":"E13","学校":"清华大学","学院/项目":"数学科学系","适用年份":"2024","学位类型":"硕士(推免)",
  "笔试科目":"高等代数40%+数学分析40%+复分析20%","笔试时长":"3小时","分值/权重":"满分100；笔试不合格者不进入面试；总成绩=0.6笔试+0.4面试",
  "面试形式":"约20分钟，5位以上专家独立打分取平均，英语在面试中测","难度(1易-5难)":"5",
  "难度依据(原文/实测)":"2024年办法与2026年直博简章权重完全一致——说明这是稳定制度，不是某年临时加码",
  "真题可得性":"官网办法公开，真题靠回收","来源":"https://math.tsinghua.edu.cn/shuxuekexuexi2024nianshuoshituimianshengkaohejiluqubanfa.pdf",
  "日期":"2023-08-28","对我们含义":"“复分析占20%”这条至少稳定了三年，值得提前一年单独准备"},
 {"id":"E14","学校":"复旦大学","学院/项目":"数学科学学院","适用年份":"常年","学位类型":"课程考试(可用于备考)",
  "笔试科目":"数学分析 I/II/III 试卷+官方解答","笔试时长":"—","分值/权重":"—",
  "面试形式":"—","难度(1易-5难)":"3",
  "难度依据(原文/实测)":"学院官网直接公开历年试卷与解答，是全网少有的“真题+标准答案”免费源",
  "真题可得性":"**完全免费、官方**","来源":"https://math.fudan.edu.cn/anal/34391/list.htm","日期":"—",
  "对我们含义":"练手用它最划算：有官方答案可以自查，比只有题目的回忆版强"},
]
with open(P, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H, extrasaction="ignore"); w.writeheader(); w.writerows(ex); w.writerows(NEW_E)
print("exam_format", len(ex) + len(NEW_E))

# 2) 复习资源表
PR = os.path.join(BASE, "prep_resources.csv")
PH = ["id","资源","类型","覆盖内容","获取方式","成本","证据强度","来源","对我们含义"]
RES = [
 ["R01","复旦大学数院 试卷与解答","官方真题+答案","数学分析 I/II/III 历年卷","学院官网直接下载","免费","高（官方）","https://math.fudan.edu.cn/anal/34391/list.htm","唯一“题+答案”都官方的一手源，先刷它"],
 ["R02","中科大 2025 夏令营回忆版","真题回忆","数分7题+高代若干，含偏微分、一致收敛、闭曲面","ustcmathexam.github.io 公开 PDF","免费","中高（考生回忆）","https://ustcmathexam.github.io/USTC/2025baoyan.pdf","当“难度标尺”：做完这套就知道自己离中科大多远"],
 ["R03","中科大 硕士统考样题","官方样题","数分10题×15分","学院官网 PDF","免费","高（官方）","https://math.ustc.edu.cn/_upload/article/files/bc/43/fcb70a054b58bb5b353b24e237d7/39bc0149-3acd-436d-9f7c-2d0868d8211f.pdf","比保研卷低一档，适合打底"],
 ["R04","数分高代考研试题汇总 878 套","真题合集","全国各校2008-2022数分/高代","面包多付费下载（每年更新）","10 元","中（第三方整理）","https://mbd.pub/o/bread/YpyTkp9y","一次买断全库，用来横向比较各校出题风格"],
 ["R05","谢惠民《数学分析习题课讲义》","教材/习题","极限、一元微积分、级数、多元","纸书/电子","—","高（多校推荐）","https://www.math.uestc.edu.cn/info/1033/10113.htm","复旦郭光靖点名推荐，纯数学方向主线"],
 ["R06","裴礼文《数学分析中的典型例题与方法》","习题集","题型方法全覆盖","纸书","—","高（多校推荐）","http://maths.tju.edu.cn/info/1073/6409.htm","天大武文治、聊城考研党都在用，偏技巧"],
 ["R07","谢启鸿《高等代数》白皮书","教材/习题","高代全体系","纸书","—","高（多校推荐）","https://www.math.uestc.edu.cn/info/1033/10113.htm","复旦郭光靖推荐；CMC 备考也用它"],
 ["R08","丘维声《高等代数》","教材","高代体系（讲解细）","纸书","—","高","http://maths.tju.edu.cn/info/1073/6409.htm","天大 93.17 分那位用它打底"],
 ["R09","《高等代数300例》","习题集","高代题型技巧","纸书","—","中高","https://math.lcu.edu.cn/yxxw/660253.htm","考研党标配，保研可作补充"],
 ["R10","李扬 强化讲义/每日一题","课程+讲义","数分高代强化","网课/讲义","—","中","https://sxx.hezeu.edu.cn/info/1132/17371.htm","考研路线主力，保研用它练手速"],
 ["R11","“N次方数学推免小屋”","公众号资料","实变函数、泛函分析等保研向资料","公众号","免费","中","https://www.math.uestc.edu.cn/info/1033/10113.htm","保研专属资料，覆盖考研不考的高年级课"],
 ["R12","丘成桐大学生数学竞赛 试题与解答(2010-2013)","竞赛真题","丘赛全科目+考纲","纸书","—","高","https://shuosc.github.io/fly/posts/17-%E6%88%9A%E5%A4%A9%E6%88%90-%E6%95%B0%E5%AD%A6%E4%B8%8E%E5%BA%94%E7%94%A8%E6%95%B0%E5%AD%A6-%E4%BF%9D%E7%A0%94-%E5%A4%8D%E6%97%A6%E5%A4%A7%E5%AD%A6%E5%9F%BA%E7%A1%80%E6%95%B0%E5%AD%A6%E7%9B%B4%E5%8D%9A/","按丘赛考纲补高年级课，避免进校后基础断层"],
]
with open(PR, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(PH); w.writerows(RES)
print("prep_resources", len(RES))

# 3) 案例追加
P2 = os.path.join(BASE, "applicant_cases.csv")
with open(P2, encoding="utf-8-sig") as f:
    H2 = next(csv.reader(f)); f.seek(0); cases = list(csv.DictReader(f))
start = max(int(r["case_id"][1:]) for r in cases if r["case_id"][1:].isdigit()) + 1
NEW_C = [
 ("电子科技大学","985","数学类","韩群峰","复旦大学(代数方向)","电子科技大学数学学院推免经验分享会",
  "https://www.math.uestc.edu.cn/info/1033/10113.htm","2026-07-13","中","中低",
  "**低绩点冲顶尖的实操路径**：①数学方向套磁作用有限，简历别过度包装、逻辑自洽即可；②选竞争小的小众项目；③这类项目试卷全英文但**允许中文作答，英文作答加分**；④考核覆盖数分/高代/抽象代数/几何，考场内可申请调换考试组别；⑤同济、西交面试会“逐步引导”，压力面不必慌"),
 ("上海大学","211","数学与应用数学","戚天成","复旦大学 基础数学(直博)","SHUFly·保研复旦大学基础数学直博",
  "https://shuosc.github.io/fly/posts/17-%E6%88%9A%E5%A4%A9%E6%88%90-%E6%95%B0%E5%AD%A6%E4%B8%8E%E5%BA%94%E7%94%A8%E6%95%B0%E5%AD%A6-%E4%BF%9D%E7%A0%94-%E5%A4%8D%E6%97%A6%E5%A4%A7%E5%AD%A6%E5%9F%BA%E7%A1%80%E6%95%B0%E5%AD%A6%E7%9B%B4%E5%8D%9A/","2026-09-05","中","中",
  "211→复旦基础数学直博；核心建议：专业课要能**现场证明学过的定理**；CMC 训练不要题海、要独立做；按丘赛考纲补高年级课"),
 ("陕西科技大学","双非","数据科学与大数据技术","陈思彤","西北大学","[数院星光]陈思彤：以笃行铸基，以热爱赴远",
  "https://sx.sust.edu.cn/info/1211/13134.htm","2026-09-24","高","中高",
  "双非、专业前三、均分89.14/绩点3.91、四六级通过、无SCI；数模国赛+蓝桥杯Python省一；学生工作多。→ 西北大学，说明“稳定前三+一门编程硬技能”足够撑起双非到211"),
]
for sch,lvl,maj,name,dest,title,url,date,info,sim,note in NEW_C:
    d = {k:"" for k in H2}
    d.update({"case_id":f"C{start:03d}","本科院校":sch,"院校层次":lvl,"本科专业":maj,"申请年份":"2026届",
      "排名":"未披露/前三","专业人数":"未知","排名百分比":"未知","六级":"未披露","竞赛":"见原文",
      "科研":"见原文","申请目标":dest,"学位类型":"硕士","入营":"未知","考核":"见差异说明","优营/结果":"录取",
      "候补":"无","拒绝":"未知","最终去向":dest,"原始标题":f"{title}｜{name}→{dest}","链接":url,
      "发布日期":date,"信息完整度":info,"相似度":sim,"差异说明":note,"来源类型":"高校官网/经验帖","时效标记":"核心(最近一届)"})
    cases.append(d); start += 1
with open(P2,"w",newline="",encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H2, extrasaction="ignore"); w.writeheader(); w.writerows(cases)
print("applicant_cases", len(cases))

# 4) progression_detail 追加考研样本
P3 = os.path.join(BASE,"progression_detail.csv")
with open(P3, encoding="utf-8-sig") as f:
    H3 = next(csv.reader(f)); f.seek(0); pg = list(csv.DictReader(f))
s2 = len(pg)+1
ADD = [("菏泽学院","刘文韬","2022级数学与应用数学","湖南师范大学","数学","考研","数分用华东师大教材+陈纪修课，高代用北大教材+谢启鸿课；强化用李扬讲义；冲刺刷复旦白皮书"),
       ("聊城大学","某同学(4人寝之一)","数学与应用数学","待考","","考研","数分：华东师大课本+李扬强化+裴礼文前五章；高代：北大课本+李扬+《高等代数300例》")]
for sch,name,maj,dest,maj2,way,note in ADD:
    pg.append({"id":f"P{s2:03d}","学校":sch,"届别":"2026届","姓名":name,"班级/专业":maj,"录取院校":dest,
               "录取专业":maj2,"途径":way,"备注":note}); s2 += 1
with open(P3,"w",newline="",encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=H3); w.writeheader(); w.writerows(pg)
print("progression_detail", len(pg))
