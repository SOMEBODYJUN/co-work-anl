"""Compute finite-population bounds over reports. Usage: python -B measure.py v1/claims.txt OUT"""
from retrieve import load,db_history,checksum,writefile
from pathlib import Path
from collections import Counter
import json, re

def claims(path):
    docs=load()
    w,b,o,h=db_history(docs)
    bags={}; events=[]; quotes=[]
    for line in path.read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        if line.startswith('@'):
            id,sid,genre,phase,unit,scope,n,i,a,note,keys=line[1:].split('|')
            assert id not in bags
            doc=docs[sid]
            bags[id]=dict(bag=id,report=id[:3],source_id=sid,source_sha=doc['sha'],genre=genre,phase=phase,
                unit=unit,scope=scope,n=n,entry=i,reported_attendance=a,reading=note,
                wide_thread=w[doc['thread_id']],b9_thread=b[doc['thread_id']],legacy_count_thread=int(doc['thread_id'] in o),
                legacy_portfolio_thread=int(doc['thread_id'] in h))
            target=id
        else:
            name,entry,exam,result,keys=line.split('|')
            assert entry in ('+','1','0','?') and exam in ('+','1','0','?','.')
            assert exam not in ('+','1','0') or entry in ('1','+')
            target=id+'-'+str(1+sum(x['bag']==id for x in events)).zfill(2)
            orig=keys.split('>')[0] if '>' in keys else sid
            events.append(dict(event=target,bag=id,report=id[:3],phase=phase,scope=scope,source_id=orig,
                               source_sha=docs[orig]['sha'],name=name,entry=entry,exam=exam,later=result))
        qid,raw=keys.split('>') if '>' in keys else (sid,keys)
        for literal in raw.split('~'):
            key,_,instance=literal.partition('#')
            text=docs[qid]['text']
            hits=[m.start() for m in re.finditer(re.escape(key),text)]
            assert hits and (instance or len(hits)==1), (qid,key,hits)
            start=hits[int(instance or 1)-1]
            quotes.append(dict(id=target,source_id=qid,source_sha=docs[qid]['sha'],field='text',
                               start=start,end=start+len(key),quote=key))
    return bags,events,quotes

def rate(k,n):
    return round(k/n,6) if n else None

def measure(bags,events):
    rows=[]
    for id,bag in bags.items():
        sub=[x for x in events if x['bag']==id]
        m=len(sub)
        n=m if bag['n']=='=' else int(bag['n'].rstrip('+'))
        is_open=bag['n'].endswith('+')
        y=sum(x['entry'] in ('+','1') for x in sub)
        no=sum(x['entry']=='0' for x in sub)
        missing=m-y-no
        anon=n-m
        assert n>=m and n>0
        # 'attended_open' conditions on having sat the interview. Other scopes see README.
        if bag['entry']!='?':
            lo=hi=int(bag['entry'])
        elif bag['scope']=='attended_open':
            lo=n
            hi=None
        else:
            lo=y
            hi=n-no if not is_open else None
        assert lo>=y and (hi is None or lo<=hi<=n-no)
        row=dict(bag=id,report=id[:3],phase=bag['phase'],unit=bag['unit'],scope=bag['scope'],
                 n_lo=n,n_hi=None if is_open else n,entry_lo=lo,entry_hi=hi,named=m,
                 yes=y,no=no,unknown=missing,unnamed_lo=anon,unnamed_hi=None if is_open else anon,
                 inf=1 if bag['scope']=='attended_open' else (0 if is_open else rate(lo,n)),
                 sup=1 if is_open else rate(hi,n),named_known_fraction=rate(y,y+no),
                 exam_yes=sum(x['exam'] in ('+','1') for x in sub),
                 exam_no=sum(x['exam']=='0' for x in sub),exam_unknown=sum(x['exam']=='?' and x['entry'] in ('+','1') for x in sub),
                 exam_na=sum(x['exam']=='.' and x['entry'] in ('+','1') for x in sub))
        rows.append(row)
    return rows

def group(rows):
    out=[]
    for key in sorted(set((x['scope'],x['phase'],x['unit']) for x in rows)):
        selected=[x for x in rows if (x['scope'],x['phase'],x['unit'])==key]
        calc=lambda v: sum(x[v] for x in selected)
        d=dict(zip(('scope','phase','unit'),key))
        d.update(reports=len(set(x['report'] for x in selected)),bags=len(selected))
        d.update({v:calc(v) for v in ['named','yes','no','unknown','exam_yes','exam_no','exam_unknown','exam_na']})
        d.update(named_known_fraction=rate(d['yes'],d['yes']+d['no']),largest_named_share=rate(max(x['named'] for x in selected),d['named']))
        out.append(d)
    return out

def run(src,out):
    out.mkdir(parents=True,exist_ok=True)
    bags,ev,qs=claims(src)
    bounds=measure(bags,ev)
    tables={'bags':list(bags.values()),'named':ev,'evidence':qs,'bounds':bounds,'strata':group(bounds)}
    for name,rows in tables.items():
        writefile(out/(name+'.csv'),rows)
    stats=dict(reports=len({x['report'] for x in bounds}),sources=len({x['source_id'] for x in qs}),
               rows={k:len(v) for k,v in tables.items()},sha256=checksum(src))
    (out/'summary.json').write_text(json.dumps(stats,indent=2)+'\n')
    return tables

if __name__=='__main__':
    import sys
    run(*map(Path,sys.argv[1:]))
