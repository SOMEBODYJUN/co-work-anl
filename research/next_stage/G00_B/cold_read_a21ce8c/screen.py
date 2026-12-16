"""From repo root. Screen raw articles using only source identifiers for overlap."""
import hashlib, re, sqlite3, sys, subprocess
sys.path.insert(0, 'research/next_stage/B03')
import leads

REV='a21ce8cab4d90bfb5cd08d02138442211f8b2b58'
def git(*args):
    return subprocess.check_output(['git', *args]).decode()
def blocked():
    paths=git('ls-tree','-r','--name-only',REV,'research/next_stage/B03','research/next_stage/G00_B').splitlines()
    previous=set()
    for path in paths:
        if not path.endswith('.psv') or set(path.split('/')) & {'results','first_outputs'}: continue
        previous.update(m for m in re.findall(r'(?:XH|ZH|TI)-[0-9A-F]{10}',git('show', REV+':'+path)) if m in leads.ids)
    return {leads.ids[s]['family'] for s in previous}
def search():
    with sqlite3.connect((leads.R/'data/current/current_fusion.sqlite').as_uri()+'?mode=ro&immutable=1',uri=True) as c:
        ai={s for s, in c.execute('select doc_id from source_quality where exclude_from_strict_view=1')}
    old=blocked()
    print('masked',len(old))
    pool=[]
    for s,d in leads.docs.items():
        if d['kind']!='article' or s in ai or leads.family(s) in old: continue
        t=d['text']
        if not re.search('保研|推免|夏令营|优营|入营|预推|九推',d['title']+t): continue
        if not re.search('面试|面经|院面|组面|导师面|私面|考核|复试|答辩',t): continue
        works='课题|实验|论文|比赛|竞赛|调研|项目|大创|课设|专利|作品|获奖|研究|科研|实践|实习|创新|建模|毕设|毕业设计|发表|汇报|PPT|简历'
        n=sum(1 for w in re.finditer(works,t,re.I) if '问' in t[max(w.start()-35,0):w.end()+35])
        if n:
            pool.append((-n,s,leads.ids[s]['family_in_prior'],len(t),t.count('问'),d['title'][:58]))
    print('candidates',len(pool))
    for row in sorted(pool)[:60]:print(*row)
    return {sid for _,sid,*_ in pool}

def show(pool, sources):
    for s in sources:
        assert s in pool, s
        for k,d in leads.docs.items():
            if d['thread_id']!=s: continue
            print(k,leads.ids[k]['family'],leads.ids[k]['family_in_prior'],d['sha'], hashlib.sha256(d['text'].encode()).hexdigest())
            if '--read' in sys.argv: print(d['title'],d['text'],sep='\n')

if __name__=='__main__':
    pool=search()
    show(pool,[arg for arg in sys.argv[1:] if arg!='--read'])
