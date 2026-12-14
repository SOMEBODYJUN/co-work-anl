"""Extract deidentified sufficient statistics from public schedules."""
import csv, html, re, sys, subprocess
from collections import Counter,defaultdict
from pathlib import Path
from fetch import sources
from screen import D,write,checksum

def read(name):
    with (D/name).open() as f:return list(csv.DictReader(f,delimiter='|'))

def squash(s):
    return re.sub(r'\s+','',html.unescape(re.sub('<[^>]+>','',s)))

def document(p):
    if p.read_bytes()[:4]==b'%PDF':
        return subprocess.check_output(['pdftotext','-layout',str(p),'-']).decode()
    return p.read_text()

def table(doc):
    return [[squash(c) for c in re.findall(r'<td.*?>(.*?)</td>',r,flags=re.S)]
            for r in doc.split('</tr>')[:-1]]

def lists(docs):
    rows={}
    assert len(table(docs['sw24']))==108
    for k,n in [('sw27',261),('sw26',184),('sw25',127)]:
        t=table(docs[k])[1:]
        assert len(t)==n
        for j,a in enumerate(t,1):
            assert int(a[0])==j
            if k!='sw27':assert a[12]=='普通类'
            group=a[1],a[2],a[5],a[-1] if k=='sw25' and a[2]=='082402' else ''
            rows[k,j]=group,int(a[10]),a[12] if k=='sw27' else a[13]
    lines=docs['km22'].splitlines()
    assert [int(x.split()[0]) for x in lines if re.match(r'^\s*\d+\s',x)]==list(range(1,314))
    for i,x in enumerate(lines):
        if '普通推免' not in x or not re.match(r'^\s*\d+\s',x):continue
        num,unit,major=x.split()[:3]
        rank,size,scope=re.search(r'(\d+)\s+(\d+)\s*(专业|院系)',x).groups()
        if scope=='院系':major='/'
        if num in {'12','43','245'}: x=lines[i-1]+x+lines[i+1]
        rows['km22',int(num)]=(unit,size,major,scope),int(rank),squash(x)
    assert sum(k=='km22' for k,j in rows)==265
    reasons=defaultdict(dict)
    for r in read('reasons.psv'):
        k,j=r['key'],int(r['row'])
        group,rank,t=rows[k,j]
        assert all(s in t for s in r['anchor'].split('~')),(k,j)
        limits=list(map(int,r['gap_rank'].split('-')))
        for g in range(limits[0],limits[-1]+1):
            old=reasons[k,group].setdefault(g,r['reason'])
            assert g<rank and old==r['reason']
    groups=defaultdict(list)
    for (k,j),(group,rank,_) in rows.items():groups[k,group].append((j,rank))
    out=[]
    for (k,group),v in groups.items():
        jj=[j for j,r in v]
        rr=[r for j,r in v]
        flag=''
        if len(rr)!=len(set(rr)):flag='rank_collision'
        if k=='sw25' and group[0].startswith('艺术'):flag='conflicting_major_codes'
        if k=='km22' and any(97<=j<=106 or 135<=j<=142 or 185<=j<=194 for j in jj):
            flag='mixed_excellence_track'
        notes=reasons[k,group]
        holes=set(range(1,max(rr)+1))-set(rr)
        if not flag:assert set(notes)<=holes
        status=''.join('R' if r in rr else notes.get(r,'?') for r in range(1,max(rr)+1))
        out.append(dict(key=k,first=min(jj),last=max(jj),listed=len(rr),art=int(group[0].startswith('艺术')),
                        scope=group[-1] or '专业',omitted=flag,sequence='' if flag else status))
    return out

def languages(docs):
    counts=Counter()
    for k,n in [('sh26',16),('sh27',32)]:
        t=[x for x in docs[k].splitlines() if re.match(r'^\s*\d+\s',x)]
        assert len(t)==n
        for j,x in enumerate(t,1):
            assert int(x.split()[0])==j
            scores=re.split(r'[男女]',x)[-1].replace('普通推免','').split()
            cet4=int(scores[0])
            cet6=None if '.' in scores[1] else int(scores[1])
            assert cet6 is not None or (k,j)==('sh27',1)
            assert x.strip().endswith(('拟推免','拟推荐','候补'))
            ielts='6' if '雅思6.0' in x else ('5.5' if '雅思5.5' in x else '?')
            bin6='?' if cet6 is None else ('500+' if cet6>=500 else '425-499' if cet6>=425 else '<425')
            counts[k,'reserve' if x.strip().endswith('候补') else 'listed',int(cet4>=550),bin6,ielts]+=1
    return [dict(key=k,status=s,c4_550=h,c6=b,ielts=i,n=n) for (k,s,h,b,i),n in sorted(counts.items())]

def extract(raw,out):
    out.mkdir(exist_ok=True,parents=True)
    docs={k:document(raw/k) for k in sources()}
    for r in read('rules.psv'):
        t=squash(docs[r['key']])
        for anchor in r['anchors'].split('~'):
            assert anchor in t,(r['key'],anchor)
    assert sources()['tjlaw']['url'] in docs['tjindex']
    assert sources()['nk27doc']['url'].split('.cn')[-1] in docs['nk27']
    write(out/'rank_inputs.csv',lists(docs))
    write(out/'language_inputs.csv',languages(docs))
    write(out/'public_sha.csv',[dict(**v,sha256=checksum(raw/k)) for k,v in sources().items()])

if __name__=='__main__':extract(Path(sys.argv[1]),Path(sys.argv[2]))
