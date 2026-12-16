"""Run from the reader directory with A_SEARCH_DB outside the repository."""
from pathlib import Path
from datetime import datetime, timezone
import subprocess, os, time, sys, json, hashlib, shlex
D=Path(__file__).resolve().parent
R=D.parents[5]
A=Path('research/A/20261212_language_study/tools')
DB=Path(os.environ['A_SEARCH_DB']).resolve()
assert not DB.is_relative_to(R)
sha=lambda data: hashlib.sha256(data).hexdigest()
now=lambda:datetime.now(timezone.utc).isoformat()
def append(path,item):
    with (D/path).open("a") as f:
        print(json.dumps(item,ensure_ascii=False),file=f)
def invoke(label,*args):
    query=args[0]=='search'
    cmd=['python3','-B',str(A/'corpus.py'),*args]
    if args[0]=='cross':
        cmd=['python3','-B',str(A/'thread_query.py'),'--db',str(DB),*args[1:]]
        query=True
    start=now()
    stamp=time.perf_counter()
    p=subprocess.run(cmd,cwd=R,capture_output=True,text=True)
    result=json.loads(p.stdout) if p.returncode==0 else dict(error=p.stderr)
    cost=dict(id=label,cmd=shlex.join(cmd),started=start,ended=now(),elapsed_seconds=round(time.perf_counter()-stamp,6),
              tool_seconds=result.get('seconds'),returncode=p.returncode,stdout_chars=len(p.stdout),stderr_chars=len(p.stderr))
    raw={k:v for k,v in result.items() if k!='seconds'}
    cost['payload_sha_without_seconds']=sha(json.dumps(raw,ensure_ascii=False,sort_keys=True).encode())
    if 'documents' in result:
        docs=result['documents']
        cost.update(thread_id=result['thread_id'],title_chars=len(docs[0]['title'] or ''),article_chars=len(docs[0]['text']),
                    comments=len(docs)-1,comment_chars=sum(len(x['text']) for x in docs[1:]),read_sources={x['source_id']:x['sha'] for x in docs})
        DB.with_name('reader_b2_'+result['thread_id']+'.json').write_text(p.stdout)
    append('commands.jsonl',cost)
    if query or args[0]=='build':
        append('search_runs.jsonl',dict(id=label,output=result))
    if not query or p.returncode:
        print(p.stdout if not p.returncode else p.stderr,end='')
    return result
def read(t):
    return json.loads(DB.with_name('reader_b2_'+t+'.json').read_text())['documents']
if __name__=='__main__':
    invoke(*sys.argv[1:])
