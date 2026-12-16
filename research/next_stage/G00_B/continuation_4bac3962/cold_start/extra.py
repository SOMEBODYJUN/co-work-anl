from supplement import *
old_profiles.update(ids[s]['family'] for s in ('XH-B7944BCD28','ZH-3B45BEA9C6','ZH-AF5279C095','ZH-DE0FC1AD93'))
for path in ('research/B/20261214_restarted/joint_structure/sessions.psv',):
    old_profiles.update(ids[d]['family'] for d in set(pattern.findall(git('show',base+':'+path))) if d in ids)
selfQ=re.compile('问了我|问我|问的|问过|追问|让我|让你|让他|讲讲|我说|我被问|问他|答上|要我|考了我|告诉我|问到|答不|没答|没接|没回|我选|没想到|讲一下|具体讲|我答|为什么|怎么做|负责什么|英语介绍|回答|提问|谈谈|介绍一下|怎么做|说一下|说说|靠自己|给我|说一说|你当时|你怎么|你这个|你在|你可以|你当|做了什么')
mywork=re.compile('实验|项目|[国大科]创|论文|方法|读过|书名|工作|读的|结果|研究|做过|讲了|材料|作品|专利|[简履]历|机制|调研|数据|[美国]赛|课题|报告|原创|复现|设计|研究计划|建模|数学竞赛|科研|文献|代码|比赛|结论|过程|细节|贡献|创新点|分工')
for s,d in docs.items():
    sid=d['thread_id']
    z=paths_by_id[ids[sid]['family']]
    if sid in skip or ids[sid]['family'] in old_profiles or z.keys() & {'used','named','review'}: continue
    title=docs[sid]['title']
    t=d['text']
    if not re.search('刷题|推免|保研|复试|预推|夏令营|研究生|导师面|私面|营员|院面|招生|博士面|直博|考核|优营|面经',title+t) or job.search(title+t): continue
    if not re.search('面|考核|推免|夏令营|导师|保研',t):continue
    pos=[m.start() for m in selfQ.finditer(t) if mywork.search(t[max(m.start()-35,0):m.start()+35])]
    if pos and (len(sys.argv)==1 or s in sys.argv[1:]):
        print(s,title.replace('\n','')[:24],len(pos),(' '.join(t[max(i-22,0):i+30] for i in pos) if len(sys.argv)>1 else ''))
