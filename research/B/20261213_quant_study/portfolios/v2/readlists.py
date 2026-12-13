"""Rebuild listed project reports and exact evidence offsets. Standard library, Python 3.10+."""
import argparse,csv,json,hashlib,itertools,sqlite3
from pathlib import Path
from collections import Counter,defaultdict
from statistics import mean

HERE=Path(__file__).resolve().parent
STUDY=Path('research/B/20261213_quant_study')
OLD=Path('research/B/v0.9_recovered/data/document_report_indicator_matrix.csv')

def csvdata(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))

def write(p,rows):
    with p.open('w',encoding='utf-8',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=rows[0].keys(),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def checksum(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def inputs(root):
    paths=['data/sources/articles.jsonl','data/sources/comments.jsonl','data/current/current_fusion.sqlite',
           OLD,STUDY/'portfolios/leads/candidates.csv',STUDY/'portfolios/v1/bags.csv']
    fp={str(p):checksum(root/p) for p in paths}
    docs={r['source_id']:r for p in paths[:2] for r in map(json.loads,(root/p).open())}
    assert len(docs)==8488
    with sqlite3.connect((root/paths[2]).resolve().as_uri()+'?mode=ro&immutable=1',uri=True) as conn:
        wide=Counter(k for ids, in conn.execute('select source_docs from application_analysis_wide') for k in json.loads(ids))
        b9=Counter(k for k, in conn.execute('select doc_id from frozen_b9_events'))
    leads={r['source_id'] for r in csvdata(root/paths[-2])}
    v1={r['source_id'] for r in csvdata(root/paths[-1])}
    # Same conservative union rule as reporting/report_structure.py. No identity merge.
    groups={s:s for s,d in docs.items() if d['kind']=='article'}
    def find(s):
        while groups[s]!=s:
            groups[s]=groups[groups[s]]
            s=groups[s]
        return s
    keys={}
    def bind(s,key):
        groups[find(s)]=find(keys.setdefault(key,s))
    for s in sorted(groups):
        d=docs[s]
        m=json.loads(d['meta'])
        if isinstance(m,str):m=json.loads(m)
        if m and m.get('author_key_hash'):bind(s,('author',m.get('platform'),m['author_key_hash']))
        normalized=''.join(d['text'].split())
        if normalized:bind(s,('body',hashlib.sha256(normalized.encode()).hexdigest()))
    for r in csvdata(root/OLD):
        if r['doc_id'] in groups: bind(r['doc_id'],('legacy',r['group_id']))
    fam={k:find(d['thread_id']) for k,d in docs.items()}
    passed={fam[i] for i in set(wide)|set(b9)|set(v1) if i in fam}
    ids={s:dict(family=fam[s],lead=int(s in leads),in_v1=int(s in v1),wide=wide[d['thread_id']],
                b9=b9[d['thread_id']],family_in_prior=int(fam[s] in passed)) for s,d in docs.items()}
    return docs,ids,fp

def unpack(path,docs,ids):
    events=[];spans=[];slices=[]
    def locate(needle,a=0,b=None):
        b=len(text) if b is None else b
        assert text.count(needle,a,b)==1,(s,needle,a,b,text.count(needle,a,b))
        return text.index(needle,a,b)
    for line in path.read_text().splitlines():
        if not line or line.startswith('#'):continue
        if line.startswith('@'):
            s,phase,field,has,opening,follow,end=line[1:].split('|')
            d=docs[s]
            text=d['text']
            start=locate(opening)
            post=locate(follow,start)
            stop=len(text) if end=='$' else locate(end,post)
            b=s+'_'+phase
            idx=0
            prev=start-1
            slices.append(dict(source_id=s,source_sha=d['sha'],**ids[s],bag=b,phase=phase,
                               discipline=field,has_subsections=has,listing_start=start,postscripts_start=post,
                               postscripts_end=stop,thread_comments=sum(r['thread_id']==s and r['kind']=='comment' for r in docs.values())))
            continue
        raw,tab,act,tag,heading,extra=line.split('|')
        idx+=1
        event=b+'_'+str(idx).zfill(2)
        assert len(tab)==2 and len(act)==2 and set(tab+act)<=set('10?+-.')
        start0=locate(raw,start,post)
        assert start0>prev,(s,raw)
        prev=start0
        anchors=[('table',raw,start0)]
        if heading!='-':
            assert has=='1'
            anchors.append(('subsection',heading,locate(heading,post,stop)))
        if extra!='-':
            anchors.extend(('support',x,locate(x)) for x in extra.split('~'))
        for typ,q,st in anchors:
            spans.append(dict(event=event,source_id=s,source_sha=d['sha'],role=typ,
                              field='text',start=st,end=st+len(q),quote=q))
        events.append(dict(event=event,bag=b,source_id=s,family=ids[s]['family'],phase=phase,
                     field=field,anchor=raw,table_entry=tab[0],table_participation=tab[1],
                     entry=act[0],first_assessment=act[1],tag=tag,
                     subsection=int(heading!='-') if has=='1' else None))
    assert len({r['event'] for r in events})==len(events)
    return events,spans,slices

def ratio(x,n):
    return round(x/n,6) if n else None

def summarize(events):
    out=[]
    for bag in dict.fromkeys(r['bag'] for r in events):
        allrows=[r for r in events if r['bag']==bag]
        for scope in ['raw','listed','restricted','direct']:
            rows=allrows
            if scope!='raw':
                rows=[x for x in rows if x['entry']!='.']
            if scope=='restricted':
                rows=[x for x in rows if x['tag'] not in ('visit','ineffective','grouped','phase_unclear','talk','mutually_exclusive','lab_first','reassigned','return')]
            if scope=='direct':
                rows=[x for x in rows if x['entry'] in '01']
            for layer in ['all','subsection','short']:
                if layer!='all' and rows[0]['subsection'] is None:continue
                rr=[x for x in rows if layer=='all' or x['subsection']==int(layer=='subsection')]
                if not rr:continue
                key='table_entry' if scope=='raw' else 'entry'
                ck='table_participation' if scope=='raw' else 'first_assessment'
                y=[x for x in rr if x[key] in '1+']
                n=[x for x in rr if x[key] in '0-']
                e=Counter(x[ck] for x in y)
                n1=e['1']+e['+']
                n0=e['0']+e['-']
                out.append(dict(bag=bag,family=rr[0]['family'],scope=scope,layer=layer,rows=len(rr),
                       yes=len(y),no=len(n),unknown=len(rr)-len(y)-len(n),known_entry=ratio(len(y),len(y)+len(n)),
                       lower=ratio(len(y),len(rr)),upper=ratio(len(rr)-len(n),len(rr)),
                       participated_yes=n1,participated_no=n0,participated_unknown=e['?'],not_applicable=e['.'],
                       uptake_lower=ratio(n1,len(y)-e['.']),uptake_upper=ratio(n1+e['?'],len(y)-e['.']),
                       off_list_exam=sum(x[ck] in '1+' for x in n)))
    return out

def main(root,out):
    docs,ids,fp=inputs(root)
    file=HERE/'rows.txt'
    rows,spans,slices=unpack(file,docs,ids)
    sums=summarize(rows)
    out.mkdir(parents=True,exist_ok=True)
    for name,table in [('events',rows),('spans',spans),('slices',slices),('comparisons',sums)]:
        write(out/(name+'.csv'),table)
    stat=dict(sources=len(set(x['source_id'] for x in rows)),families=len(set(x['family'] for x in rows)),
              bags=len(slices),table_rows=len(rows),evidence=len(spans),
              files={**fp,'rows.txt':checksum(file),'readlists.py':checksum(Path(__file__))})
    (out/'inputs.json').write_text(json.dumps(stat,indent=2)+'\n')
    return rows,sums
if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('root',type=Path)
    cli.add_argument('out',type=Path)
    args=cli.parse_args()
    main(args.root,args.out)
