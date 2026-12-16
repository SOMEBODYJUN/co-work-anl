"""Verify evidence, derive reader reports, optionally replay all corpus calls in a fresh cache."""
import argparse
import csv
import hashlib
import io
import json
import os
from pathlib import Path
import shlex
import subprocess
import tempfile

D = Path(__file__).resolve().parent
R = D.parents[5]
sha = lambda data: hashlib.sha256(data).hexdigest()
def rows(name):
    return [json.loads(s) for s in (D / (name+'.jsonl')).read_text().splitlines()]

def payload_sha(obj):
    stable = {k: v for k, v in obj.items() if k != 'seconds'}
    return sha(json.dumps(stable, ensure_ascii=False, sort_keys=True).encode())

def replay(commands):
    with tempfile.TemporaryDirectory(dir=R.parent) as tmp:
        db = str(Path(tmp)/'reader.sqlite')
        for c in commands.values():
            args = shlex.split(c['cmd'])
            assert args[:2] == ['python3', '-B']
            assert args[2] in ['research/A/20261212_language_study/tools/'+f+'.py' for f in ['corpus','thread_query']]
            if '--db' in args:
                args[args.index('--db')+1] = db
            result = json.loads(subprocess.check_output(args, cwd=R, env={**os.environ,'A_SEARCH_DB':db}))
            if c['id']=='db':
                assert result['files']==runs['db']['files'] and result['counts']==runs['db']['counts']
            else:
                assert payload_sha(result)==c['payload_sha_without_seconds'], c['id']
        print('Replayed',len(commands),'tool calls (build: input hashes and inventory, others: all fields except seconds).')

def verify():
    assert len(locks)==4 and max(x['locked'] for x in locks)<min(c['started'] for c in calls.values() if c['id'] in runs and c['id']!='db')
    assert len(calls)==len(rows('commands')) and len(runs)==len(rows('search_runs'))
    src={}
    for name,digest in runs['db']['files'].items():
        raw=(R/'data/sources'/f'{name}.jsonl').read_bytes()
        assert sha(raw)==digest
        for x in map(json.loads,raw.splitlines()): src[x['source_id']]=x
    for k,r in runs.items():
        assert calls[k]['payload_sha_without_seconds']==payload_sha(r)
        for h in r.get('hits',[]):
            for z in h.get('support',[h]):
                assert src[z['source_id']]['sha']==z['sha']
                for e in z['evidence']:
                    assert src[z['source_id']][e['field']][e['start']:e['end']]==e['match']
    for c in calls.values():
        assert c['returncode']==0
        if 'thread_id' in c:
            assert c['read_sources']=={k:v['sha'] for k,v in src.items() if v['thread_id']==c['thread_id']}
    for x in locks:
        path=D/x['file']
        assert sha(path.read_bytes())==x['sha256']
        obj=json.loads(path.read_text())
        assert calls[obj['cost']['id']]['read_sources']==obj['source_hashes']
        for c in obj['claims']: index[c['id']]=c
    assert {c['thread_id'] for c in calls.values() if c['id'].startswith('c')}=={r['thread_id'] for r in relations}
    for x in relations:
        q=runs[x['query']]
        assert q['hits'][x['raw_rank']-1-q['offset']]['thread_id']==x['thread_id']==calls[x['read_call']]['thread_id']
        index[x['relation_id']]=x
    n=0
    for x in index.values():
        for e in x['evidence']:
            orig=src[e['source_id']]
            assert orig['sha']==e['source_sha'] and orig[e['field']][e['start']:e['end']]==e['quote']
            n+=1
    for x in claims:
        assert all(y in index for y in x['support_sources']+x['counter_sources'])
        assert all(y in runs for y in x['query_ids'])
    assert len(claims)==len({c['claim_id'] for c in claims})*2
    for k in {c['claim_id'] for c in claims}:
        assert [(c['version'], c['parent_version']) for c in claims if c['claim_id']==k]==[(1,None),(2,1)]
    print(len(index),'first judgments or relations,',n,'exact anchors,',len(claims),'version rows.')

def report(v):
    lines=['# 数学升学与就业准备札记','', '首读版 · 仅据四串原文' if v==1 else '补证版 · 经验、题解与建议分开使用',
           '', '这份札记供回顾和准备使用。活动日期取自原帖，不作本届通知。文末编号可回查第一稿与逐串裁决。','']
    seen=[]
    for x in claims:
        if x['version']!=v: continue
        lines.extend(['## '+x['question'],''])
        if v==2:
            old=next(o for o in claims if o['claim_id']==x['claim_id'] and o['version']==x['parent_version'])
            lines.extend(['**首读依据**　'+old['statement'],''])
        lines.extend([x['statement'],'','**准备时可以这样做**　'+x['consumer_action'],''])
        if v==2: lines.extend([x['unresolved'],''])
        refs=x['support_sources']+x['counter_sources']
        lines.extend(['依据与边界　'+'、'.join(refs),''])
        seen.extend(refs)
    lines.extend(['## 回查索引',''])
    for label in dict.fromkeys(seen):
        x=index[label]
        lines.append('- '+label+'　'+x['evidence'][0]['source_id']+'　'+x.get('evidence_type',''))
    return '\n'.join(lines)+'\n'

def csvtext(values):
    f=io.StringIO()
    writer=csv.DictWriter(f,fieldnames=list(values[0]),lineterminator='\n')
    writer.writeheader()
    writer.writerows(values)
    return f.getvalue()

def derive():
    outputs={'prepare-before.md':report(1),'prepare-current.md':report(2)}
    changes=[]
    for old,new in zip(claims[::2],claims[1::2]):
        assert old['claim_id']==new['claim_id']
        changes.append(dict(claim_id=new['claim_id'],from_consumer='prepare-before.md',to_consumer='prepare-current.md',
            before=old['consumer_action'],after=new['consumer_action'],why=new['reason'],owner='/root/a_batch2_reader'))
    outputs['consumer_changes.csv']=csvtext(changes)
    visits={}
    for k,q in runs.items():
        for i,h in enumerate(q.get('hits',[]),1+q.get('offset',0)):
            visits.setdefault(h['thread_id'],[]).append(f'{k}@{i}')
    used={c['thread_id']:c['id'] for c in calls.values() if 'thread_id' in c}
    outputs['queue.csv']=csvtext([dict(thread_id=t,query_rank=' '.join(l),read_call=used.get(t,'待回读')) for t,l in visits.items()])
    costs=[]
    for stage,prefix in [('build','db'),('seed','s'),('queries',''),('candidates_1','c1'),('candidates_2','c2')]:
        selected=[c for k,c in calls.items() if (k.startswith(prefix) if prefix else (k in runs and k!='db'))]
        total=lambda key:sum(c.get(key,0) for c in selected)
        costs.append(dict(stage=stage,calls=len(selected),threads=sum('thread_id' in c for c in selected),titles=total('title_chars'),
            body=total('article_chars'),comments=total('comments'),comment_chars=total('comment_chars'),raw_stdout_chars=total('stdout_chars'),
            tool_seconds=round(total('tool_seconds'),6),process_seconds=round(total('elapsed_seconds'),6),started=selected[0]['started'],ended=selected[-1]['ended'],
            tokens=None,amount=None))
        if stage.startswith('candidates'):
            assert len(selected)<=8 and sum(total(k) for k in ('title_chars','article_chars','comment_chars'))<=12000
    outputs['costs.csv']=csvtext(costs)
    print('Raw window slots',sum(map(len,visits.values())),'unique',len(visits),'pending',len(set(visits)-set(used)))
    return outputs

if __name__=='__main__':
    cli=argparse.ArgumentParser()
    cli.add_argument('--write',action='store_true',help='create absent reports; default only compares')
    cli.add_argument('--replay',action='store_true')
    args=cli.parse_args()
    calls={x['id']:x for x in rows('commands')}
    runs={x['id']:x['output'] for x in rows('search_runs')}
    claims,locks,relations=map(rows,['claim_changes','locks','relation_decisions'])
    index={}
    verify()
    for name,data in derive().items():
        if args.write and not (D/name).exists():
            with (D/name).open('x') as f: f.write(data)
        assert data.encode()==(D/name).read_bytes(),name
    if args.replay: replay(calls)
