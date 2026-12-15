"""Local two-wave reader. Audit trail by convention; the workspace is shared, not access-controlled."""
from pathlib import Path
from datetime import datetime, timezone
import sys, hashlib, json, re
def now():return datetime.now(timezone.utc)
def sha(data):return hashlib.sha256(data).hexdigest()
def write_x(p,data):
    with p.open('xb') as f:f.write(data)
def jsonbytes(x):return (json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
def verify(o,w):
    answer=o/f'w{w}.md';lock=o/f'w{w}.lock.json'
    if not answer.is_file() or not lock.is_file():raise SystemExit('missing answer or lock')
    info=json.loads(lock.read_bytes())
    if info['answer_sha256']!=sha(answer.read_bytes()):raise SystemExit('answer changed')
    return info
def raw(d,j):
    data=(d/f'raw/w{j}.jsonl').read_bytes()
    rows=[json.loads(x) for x in data.split(b'\n') if x]
    return data,rows
def render(rows):
    out=[]
    for x in rows:
        m=json.loads(x['meta'])
        if x['kind']=='article':
            out.append(f"\n{x['source_id']} | title {x['title']} | year {x['year']} | {x['meta']}\n{x['text']}")
        else:
            speaker=m.get('speaker_metadata',{})
            out.append(f"{x['source_id']} | reply_to={m.get('parent_comment_id')} is_author={speaker.get('is_author')} speaker_key={speaker.get('masked_nickname_hash')} replies={speaker.get('sub_comment_count')}\n{x['text']}")
    return '\n'.join(out)+'\n'
if __name__=='__main__':
    if len(sys.argv)!=4: raise SystemExit('python3 -B run.py SEAT show|lock WAVE')
    seat,action,j=sys.argv[1:]
    if not re.fullmatch('[A-Za-z0-9_-]{1,36}',seat) or action not in {'show','lock'} or j not in {'1','2'}:raise SystemExit('bad args')
    d=Path(__file__).resolve().parent;o=d.parent/'runs'/seat;o.mkdir(exist_ok=True,parents=True)
    dt=now();w=int(j)
    prev=verify(o,1) if w==2 else None
    if (o/f'w{w}.lock.json').exists():raise SystemExit('already locked')
    if action=='show':
        data,rows=raw(d,w); page=render(rows)
        meta={'utc':dt.isoformat(),'wave':w,'raw_sha256':sha(data),'display_chars':len(page),'raw_ids_and_hashes':{r['source_id']:r['sha'] for r in rows},'article_chars':sum(len(r['text']) for r in rows if r['kind']=='article'),'comment_chars':sum(len(r['text']) for r in rows if r['kind']=='comment'),'comments':sum(r['kind']=='comment' for r in rows)}
        with (o/'displays.jsonl').open('a') as f:f.write(json.dumps(meta,ensure_ascii=False)+'\n')
        print(page,end='')
    else:
        logs=[json.loads(x) for x in (o/'displays.jsonl').read_text().split('\n') if x]
        logs=[r for r in logs if r['wave']==w]
        data,rows=raw(d,w)
        if not logs or any(r['raw_sha256']!=sha(data) for r in logs):raise SystemExit('show input first; do not change inputs')
        answer=sys.stdin.buffer.read();s=answer.decode('utf-8')
        if not s.strip():raise SystemExit('empty input')
        end=now()
        meta={'wave':w,'seat':seat,'input_sha256':sha(data),'answer_sha256':sha(answer),'previous_answer_sha256':prev and prev['answer_sha256'],'chars':len(s),'over_budget':len(s)>2500 or len(logs)>2,'display_chars':sum(r['display_chars'] for r in logs),'display_calls':len(logs),'start_utc':logs[0]['utc'],'end_utc':end.isoformat(),'seconds':(end-datetime.fromisoformat(logs[0]['utc'])).total_seconds(),'tokens':None,'money':None}
        write_x(o/f'w{w}.md',answer);write_x(o/f'w{w}.lock.json',jsonbytes(meta));print(json.dumps(meta))
