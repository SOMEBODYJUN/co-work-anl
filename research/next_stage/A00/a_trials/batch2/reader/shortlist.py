"""Keep raw windows in search_runs.jsonl. The terminal lists only concise thread-level navigation."""
from run import *
import sqlite3
def find(label,phrase,parent=None,limit=6,offset=0,cross=False):
    options=['--mask','none','--origin','reader','--limit',str(limit),'--offset',str(offset)]
    if parent: options+=['--parent',parent]
    if not cross: options+=['--distinct-threads']
    else: options+=['--cross-source-only']
    res=invoke(label,'cross' if cross else 'search',*phrase.split(),*options)
    if 'hits' not in res: return
    print(label,phrase, res.get('author_key',''),res.get('total_sources',''),res.get('total_threads'),res.get('selected_pool_threads',''))
    with sqlite3.connect(DB) as db:
        for rank,row in enumerate(res['hits'],start=offset+1):
            tid=row['thread_id']
            ttl,size=db.execute('select max(title),sum(length(title)+length(text)) from docs where thread_id=?',(tid,)).fetchone()
            print(rank,tid,size,ttl[:45])
if __name__=='__main__':
    for t in [json.loads(line) for line in (D/'locks.jsonl').read_text().splitlines()]:
        obj=json.loads((D/t['file']).read_text())
        q=obj['questions'][0]
        find(q['id']+'0','--seed '+obj['source_id'])
        for i,terms in enumerate(q['queries'],1): find(q['id']+str(i),terms)
