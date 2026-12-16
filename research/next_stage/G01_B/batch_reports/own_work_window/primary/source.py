"""Read only rows routed by the frozen list. Index 1 = first data row."""
from pathlib import Path
import json, csv, sys, datetime
D=Path(__file__).resolve().parent
R=D.parents[5]
rows={n:r for n,r in enumerate(csv.DictReader((D.parent/'candidates.csv').open(newline='')),1)}
idx={r['source']:n for n,r in rows.items()}
body={}
com={n:[] for n in rows}
for f in ('articles','comments'):
    for line in (R/'data/sources'/f'{f}.jsonl').open():
        item=json.loads(line)
        n=idx.get(item['thread_id'])
        if n is None: continue
        if f=='articles':
            assert item['sha']==rows[n]['sha']
            body[n]=item
        else:
            com[n].append(item)
for n,r in rows.items():
    assert len(body[n]['text'])==int(r['body_chars'])
    assert len(com[n])==int(r['comments'])
    assert sum(len(c['text']) for c in com[n])==int(r['comment_chars'])
if __name__=='__main__':
    i,j=map(int,sys.argv[1:3])
    a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>3 else (0,1000000)
    for n in range(i,j+1):
        item=body[n]
        print('\n@@',n,item['title'],item['year'],item['meta'],'[%d,%d)'%(a,min(len(item['text']),b)))
        print(item['text'][a:b])
        if b>=len(item['text']):
            for c in com[n]:
                m=json.loads(c['meta'])
                print(c['source_id'].split(':')[-1],m.get('parent_comment_id'),m.get('speaker_metadata',{}).get('is_author'),c['text'])
