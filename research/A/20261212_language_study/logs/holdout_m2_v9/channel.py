"""Manual judgments on stdin. From study directory use 'show N', then 'save N'.
P1 and I1 denote first listed claims, regardless of local ID. Offsets are Unicode
code points within the named field. Only first-read locks are consulted.
"""
import datetime as dt
import hashlib
import json
from pathlib import Path
import sys

clock = lambda: dt.datetime.now(dt.timezone.utc).isoformat()
read = lambda path: json.loads(Path(path).read_text())
sha = lambda path: hashlib.sha256(Path(path).read_bytes()).hexdigest()
encode = lambda item: json.dumps(item, ensure_ascii=False, indent=2) + '\n'
agent = '/root/holdout_m2_v9'
mode, n = sys.argv[1:3]
assert 20 <= int(n) <= 24
sid = [m['source_id'] for m in read('protocol/materials.json')['materials'] if m['phase']=='holdout'][int(n)-1]
raw = Path(f'inputs/{sid}.json')
assert sha(raw) == read('protocol/HOLDOUT_FREEZE_v3.json')['holdout_input_file_hashes'][sid]
src = read(raw)
docs = [src['article'], *src['comments']]
ids = [d['source_id'] for d in docs]
labels = {s:str(i) for i,s in enumerate(ids)}
refs, first, displays = {}, {}, {}
for letter,arm in [('P','primary'),('I','independent')]:
    path = Path(f'outputs/{arm}/{sid}.first.json')
    digest = sha(path)
    locks = []
    for folder in Path('logs').glob('holdout_'+arm+'*'):
        for ledger in ('ledger.jsonl','locks.jsonl',sid+'.lock.json'):
            log = folder/ledger
            if log.exists():
                lines = [read(log)] if ledger.endswith('.json') else map(json.loads,log.read_text().splitlines())
                locks += [str(log) for l in lines if l.get('path')==str(path) and l['sha256']==digest]
    assert locks, path
    refs[arm] = dict(path=str(path),sha256=digest,chars=len(path.read_text()),lock=locks)
    f = read(path)
    first[letter] = f['claims']
    view = []
    for j,c in enumerate(f['claims'],1):
        line = letter+str(j)+' '+ ' | '.join(str(v) for k,v in c.items() if k not in ('id','evidence'))
        for e in c.get('evidence',[]):
            line += ' '+labels[e['source_id']]+('t' if e.get('field')=='title' else '')+'「'+e['quote']+'」'
        view.append(line)
    displays[letter] = '\n'.join([str({k:v for k,v in f.items() if k not in ('claims','cost','read_sources','read_sha','reader','source_sha','input_sha256','manifest_article_sha256','materials_article_sha256')}), *view])+'\n'
displays['raw'] = '\n'.join(str(i)+' '+str({k:v for k,v in d.items() if k not in ('text','sha')})+'\n'+d['text'] for i,d in enumerate(docs))+'\n'
out = Path(f'outputs/m2/{sid}.json')
lock = Path(f'logs/holdout_m2_v9/{sid}.lock.json')
assert not out.exists() and not lock.exists()
state = Path('../../../../.holdout_m2_v9_'+sid)
cmd = 'python3 logs/holdout_m2_v9/channel.py '+mode+' '+n
if mode == 'show':
    keys = sys.argv[3:] or list(displays)
    with state.open('a') as file:
        file.write(json.dumps(dict(start=clock(),cmd=cmd+' '+' '.join(sys.argv[3:]),chars={k:len(displays[k]) for k in keys}))+'\n')
    for k in keys:
        print(displays[k],end='')
    sys.exit()
assert mode=='save'
record = [json.loads(r) for r in state.read_text().splitlines()]
assert set().union(*(set(r['chars']) for r in record))==set(displays)
lines = [s.strip() for s in sys.stdin if s.strip()]
process, value, unknown, *rows = lines
claims, decisions, questions = [], [], []
for row in rows:
    tag,*fields = row.split('|')
    if tag=='?':
        query,issue,test = fields
        questions.append(dict(query=query,question=issue,discriminator=test))
    elif tag=='!':
        key,reason=fields
        decisions.append(dict(alignment=key,decision_and_basis=reason))
    else:
        scope,kind,statement,*quotes=fields
        evidence = []
        for q in quotes:
            if len(q)>1 and q[0] in 'PI' and q[1:].isdigit():
                for e in first[q[0]][int(q[1:])-1]['evidence']:
                    evidence.append((int(labels[e['source_id']]),e.get('field','text'),e['quote'],e.get('start')))
            else:
                key,sep,t=q.partition(':')
                i,field=(0,'title') if sep and key=='T' else ((int(key),'text') if sep and key.isdigit() else (0,'text'))
                evidence.append((i,field,t if sep and (key.isdigit() or key=='T') else q,None))
        anchors = []
        for i,field,text,start in evidence:
            body = docs[i][field]
            if start is None:
                assert text and text in body, (i,field,text)
                start=body.index(text)
            assert text and body[start:start+len(text)]==text,(i,field,text)
            anchor = dict(source_id=ids[i],field=field,start=start,end=start+len(text),quote=text)
            if anchor not in anchors:
                anchors.append(anchor)
        assert anchors
        claims.append(dict(id='F'+str(len(claims)+1),origins=tag,scope=scope,kind=kind,statement=statement,evidence=anchors))
assert claims and questions and decisions
cost = dict(started_utc=record[0]['start'],completed_utc=clock(),article_chars=len(docs[0]['text']),comment_chars=sum(len(d['text']) for d in docs[1:]),comments=len(docs)-1,
    displayed_chars=sum(sum(r['chars'].values()) for r in record),reads=record,save_command=cmd+' < manual judgments',tokens=None,price=None,
    note='展示两稿语义内容及引文，省去行政、成本、逐条坐标等重复字段。raw 含正文及全评论。字符数为脚本展示流，非模型计费。区间含阅读、判断和写入前校验，未计共同背景及脚本准备。')
report = dict(source_id=sid,source_sha=src['article']['sha'],input_sha256=sha(raw),reader=dict(agent=agent,model='gpt-6.3-astra',effort='xhigh',configuration_source='Main confirmed spawn request; platform fingerprint unavailable',role='holdout M2 fusion after locked firsts'),read_sources=ids,
    input_first_refs=refs,process=process,claims=claims,research_value=value,uncertainties=unknown,questions=questions,queries_executed=[],
    origin_key='P/I按两份first的claims数组从1计，F为融合回读。来源指判断或线索，采纳范围以本稿为准。',fusion_decisions=decisions,cost=cost)
if '--preview' in sys.argv:
    print(process, value, unknown, sep='\n')
    for c in claims:
        print(c['id'], c['origins'], c['scope'], c['kind'], c['statement'], [e['quote'] for e in c['evidence']])
    print(*questions,*decisions, sep='\n')
    sys.exit()
with out.open('x') as file:
    file.write(encode(report))
with lock.open('x') as file:
    file.write(encode(dict(path=str(out),sha256=sha(out),artifact_chars=len(out.read_text()),agent=agent,recorded_utc=clock(),claims=len(claims),quotes=sum(len(c['evidence']) for c in claims))))
print(out, lock, read(lock))
