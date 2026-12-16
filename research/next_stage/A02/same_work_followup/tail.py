"""Use remaining preview budget for dispersed question locations omitted by the narrow expressions."""
from pathlib import Path
import json,sys
from search import corpus,lines

def show(out):
    rows=list(map(json.loads,(out/'queue.jsonl').open()))
    prev=list(map(json.loads,(out/'shown.jsonl').open()))
    exclude={s for d in json.loads((out/'selected.json').read_text()).values() for s in d['full']}
    exclude.update(r['sid'] for r in prev)
    seen={r['family'] for r in rows if r['sid'] in exclude}
    db=corpus.open_cache(out/'a.sqlite')
    data=[]
    picks=[]
    used=sum(r['shown_chars'] for r in prev)
    # Include older frames only after unmeasured families. Prefer work near questions.
    for r in sorted(rows,key=lambda r:('old_measured' in r['tags'],-len(r['work']),r['targeted'])):
        if len(prev)+len(data)>=48:
            break
        if r['family'] in seen or len(r['work'])<2 or not r['score']:
            continue
        sid=r['sid']
        d=db.execute('select title,text from docs where source_id=?',(sid,)).fetchone()
        first,mid,last=r['work'][0],r['work'][len(r['work'])//2],r['work'][-1]
        snippets=[(max(0,x-48),min(len(d['text']),x+89)) for x in sorted({first,mid,last})]
        view=[d['title']]+[d['text'][a:b] for a,b in snippets]
        n=sum(map(len,view))
        if n+used>18000:
            continue
        data.append(sid+' '+'\n→'.join(view))
        seen.add(r['family'])
        picks.append(dict(sid=sid,spans=snippets,shown_chars=n))
        used+=n
    print(len(prev)+len(data),used)
    lines(out/'tail.jsonl',picks)
    (out/'tail.txt').write_text('\n'.join(data)+'\n')

if __name__=='__main__':
    show(Path(sys.argv[1]))
