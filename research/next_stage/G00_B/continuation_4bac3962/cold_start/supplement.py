"""Second channel. Skip articles already read in full and any previous profile coding."""
from retrieve import *
old_profiles=set()
for path in ('research/B/20261214_restarted/research_actions/v2/evidence.csv',
             'research/B/20261214_restarted/research_actions/v2/profiles.csv',
             'research/B/20261214_restarted/research_actions/evidence.csv'):
    old_profiles.update(ids[d]['family'] for d in set(pattern.findall(git('show',base+':'+path))) if d in ids)
exclude={'XH-7A96BDD136','ZH-67EB787AF1','ZH-BC82B0150B','ZH-355EA29434','ZH-C15AE1DA7F','XH-6CDAE4E230','ZH-52B17682D8','ZH-585A8C33F0'}
old_profiles.update(ids[s]['family'] for s in exclude)
form = re.compile('论文|项目|实践|[大科国]创|实验|作品|研究计划|调研|著作|设计|课题|报告|计划书|建模|[美国]赛|代码|程序|科研|专利|阅读|毕业|实习|看过|读过|简历|证明|竞赛|[pP][pP][tT]|暑研|介绍过')
question = re.compile('问我|老师问|问了|讲[述讲解]|他们问|问到|问的|问过|他问|他就问|追问|提问|让我|被问|你.{0,5}(?:项目|论文|做过|什么|贡献|讲)|为什么|怎么做|介绍一下|拷打|谈谈|请问|如何解决|说说|怎么实现')
oral2 = re.compile('夏令营|参营|入营|优营|优秀营员|保研|推免|预推|九推|面经|面试|考核|复试|面谈|组面|导师面|院面|直博|私面|答辩')
job = re.compile('职场|社招|面试官|校招|互联网大厂|秋招|薪资|跳槽|工程师|高考')
def supplement():
    for s,d in docs.items():
        sid=d['thread_id']
        z=paths_by_id[ids[sid]['family']]
        if sid in skip or ids[sid]['family'] in old_profiles or z.keys() & {'used','named','review'}: continue
        t=d['text']
        alltext=docs[sid]['title']+t
        if not oral2.search(alltext) or job.search(alltext): continue
        matches=[m.start() for m in question.finditer(t) if form.search(t[max(m.start()-70,0):m.start()+70])]
        if not matches: continue
        yield len(matches),s,docs[sid]['title'],matches
if __name__=='__main__':
    for n,s,title,positions in sorted(supplement(),reverse=True):
        if len(sys.argv)==1:
            print(s,n,title[:42])
        else:
            t=docs[s]['text']
            if s in sys.argv[1:]:
                print(s, title,' '.join(t[max(i-26,0):i+38] for i in positions))
