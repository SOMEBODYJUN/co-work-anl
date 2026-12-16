"""Identify a new source using the original text, prior IDs only."""
import csv, subprocess, re, sys, json, sqlite3
from pathlib import Path
from collections import defaultdict,Counter

here = Path(__file__).resolve().parent
root = here.parents[4]
sys.path.insert(0,str(root/'research/B/20261213_quant_study/portfolios/v2'))
from readlists import inputs
docs, ids, sha = inputs(root)
base = '4bac3962e25316626b53bd8a7c483aa603446e63'
paths = ('research/next_stage/B03', 'research/next_stage/G00_B', 'research/B/20261214_restarted/research_actions')
pattern = re.compile(r'[A-Z]{2}-[A-F0-9]{10}')
paths_by_id=defaultdict(lambda: defaultdict(set))
def git(*args):
    return subprocess.check_output(['git',*args],cwd=root).decode()
for path in git('ls-tree','-r','--name-only',base,*paths).splitlines():
    p=Path(path)
    if p.suffix in ('.psv','.jsonl') and p.name not in ('prior.psv','shown.jsonl'):
        cat='used'
    elif p.suffix=='.md':
        cat='named'
    elif p.name in ('seen.csv','shown.jsonl','rank.txt','retrieval.txt','prior.psv','prior_source_ids.txt'):
        cat='seen'
    elif p.name in ('members.csv','frame.csv','candidates.csv','search.csv','retrieval.csv','history.csv'):
        cat='index'
    elif p.name in ('source_review.csv','screen_dispositions.csv','sources.csv') and 'results' in p.parts:
        cat='review'
    else:
        continue
    for sid in set(pattern.findall(git('show',base+':'+path))):
        if sid in ids:
            paths_by_id[ids[sid]['family']][cat].add(path)
with sqlite3.connect((root/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as db:
    skip={s for s, in db.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
oral=re.compile('面试|面经|面谈|复试|导师面|院面|组面|预推免|夏令营|保研|推免')
ask=re.compile('问|介绍|提到|讲了|讲讲|解释|追着|拷打|回答|为什么|如何|怎么|说说|详细|答辩')
work=re.compile(r'论文|大创|科[创研]|课设|课题|毕业设计|毕设|比赛|竞赛|实验|设计|项目|作品|[一二三]作|研究计划|建模|算法|模型|仿真|创新训练|报告|[aA]rxiv|专利|实习|[Pp][Pp][Tt]')
special=re.compile(r'大创|[一二三]作|毕设|课设|科创|数[模竞]|[国美]赛|读书报告|毕业设计|实习|专利|研究计划|创新训练|课程设计|参赛|建模|[a-zA-Z][a-zA-Z0-9_\-]{2,}')
stop=set('ppt offer summer camp rank top the how what why gpa cet985 cet cet6 cet4 hit ccf'.split())
def windows(t):
    prev=-160
    for m in ask.finditer(t):
        i=m.start()
        if i-prev<95 or not work.search(t[max(0,i-80):i+80]):continue
        yield i
        prev=i
def scan():
    rows=[]
    for sid in ids:
        if sid in skip:continue
        family = ids[sid]['family']
        z = paths_by_id[family]
        if z.keys() & {'used','named','review'}:continue
        t = docs[sid]['text']
        if not oral.search(t):continue
        pos=list(windows(t))
        if not pos:continue
        names=defaultdict(list)
        for i in pos:
            for m in special.finditer(t[max(0,i-85):i+85]):
                key=m.group().lower()
                if key not in stop:
                    names[key].append(i)
        repeated=sum(max(x)-min(x)>=250 for x in names.values())
        rows.append(dict(source_id=sid,family=family,profile=';'.join(sorted(z)),windows=len(pos),repeat_terms=repeated,
                         length=len(t),comments=sum(d['kind']=='comment' and d['thread_id']==sid for d in docs.values())))
    return sorted(rows,key=lambda r:(-r['repeat_terms'],-r['windows'],r['source_id']))
if __name__=='__main__':
    if len(sys.argv)==1:
        rows=scan()
        w=csv.DictWriter(sys.stdout,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    elif sys.argv[1]=='thread':
        for sid in sys.argv[2:]:
            print(dict(paths_by_id[ids[sid]['family']]))
            for i,d in docs.items():
                if d['thread_id']==sid:
                    print(i,d['title'],d['sha'],d['meta'],'\n'+d['text'])
    elif sys.argv[1]=='screen':
        for row in scan()[int(sys.argv[2]):int(sys.argv[3])]:
            sid=row['source_id']
            t=docs[sid]['text']
            print(sid,docs[sid]['title'])
            print('  '.join(f'[{i}]'+t[max(i-20,0):i+35] for i in windows(t)))
    elif sys.argv[1]=='zoom':
        for j,row in enumerate(scan()):
            sid=row['source_id']
            t=docs[sid]['text']
            if not re.search('保研|推免|夏令营|入营|优营|预推|九推|考核', t+docs[sid]['title']):continue
            a=re.compile('问我|问了|问及|被问|追问|问到|让我|叫我|提问|拷打|发问|老师问|你.{0,3}(?:项目|论文)')
            ps=[m.start() for m in a.finditer(t) if work.search(t[max(0,m.start()-100):m.start()+100])]
            if ps:
                print(j,sid,row['profile'],docs[sid]['title'][:30],' '.join(t[max(i-10,0):i+22] for i in ps[:8]))
