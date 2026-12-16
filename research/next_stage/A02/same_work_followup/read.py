"""Fetch each selected thread through the unchanged corpus CLI and write full, sliced views."""
from search import call, lines, write, readlists
from pathlib import Path
import sys,json,hashlib

def read(out,arm):
    path = out/('full_'+arm)
    path.mkdir(exist_ok=False)
    sel = json.loads((out/'selected.json').read_text()) if arm=='main' else {'extra':json.loads((out/'extra.json').read_text())}
    ids = list(dict.fromkeys(s for k in sel for s in sel[k]['full']))
    logs=[]
    chars={}
    for sid in ids:
        data,cost=call(out/'a.sqlite',['thread',sid])
        view=[]
        parts=[]
        size=0
        for r in data['documents']:
            text=r['text']
            title=r['title']
            size+=len(text)+len(title)
            parts.append(dict(source_id=r['source_id'],sha=r['sha'],text_sha256=hashlib.sha256(text.encode()).hexdigest(),
                              title_chars=len(title),body_chars=len(text)))
            view.append(f"{r['source_id']} {r['year']} {r['kind']} {title}\n{text}")
        chars[sid]=size
        full='\n'.join(view)
        display=[]
        for start in range(0,len(full),5000):
            fn=path/(sid+'_'+str(start)+'.txt')
            snippet=full[start:start+5000]
            fn.write_text(snippet+'\n')
            display.append(dict(name=fn.name,start=start,end=start+len(snippet),sha256=readlists.checksum(fn)))
        logs.append(dict(sid=sid,source_chars=size,parts=parts,view_chars=len(full),slices=display,**cost))
        print(sid,size,len(parts),len(display))
    for k,r in sel.items():
        assert len(r['full'])<=3 and sum(chars[s] for s in r['full'])==r['chars']<=24000
    lines(out/('full_'+arm+'.jsonl'),logs)
if __name__=='__main__':
    read(Path(sys.argv[1]),sys.argv[2])
