"""Check frozen retrieval outputs, source slices and B cross-references. No writes by default."""
from pathlib import Path
import csv, json, sys, hashlib
from collections import defaultdict

D=Path(__file__).resolve().parent
R=D.parents[3]
B=D.parents[1]/'B03'
S=D/'search_runs'

def digest(buffer): return hashlib.sha256(buffer).hexdigest()
def sha(path): return digest(path.read_bytes())
def load(path): return json.loads(path.read_text())
def rows(path): return list(map(json.loads,path.open()))
def psv(path):
    with path.open(encoding='utf-8-sig',newline='') as f:
        return list(csv.DictReader(f,delimiter='|'))
def encode(obj): return json.dumps(obj,ensure_ascii=False,indent=1)+'\n'

def verify(out=None):
    def emit(name,txt):
        if out: (out/name).write_text(txt)
        else: assert (D/name).read_text()==txt,name
    manifest=load(S/'inputs.json')
    for name,expected in manifest['inputs'].items(): assert sha(R/name)==expected,name
    source_tables=[R/'data/sources'/f'{name}.jsonl' for name in ('articles','comments')]
    docs={d['source_id']:d for p in source_tables for d in rows(p)}
    assert len(docs)==8488
    threads=defaultdict(list)
    for s,r in docs.items(): threads[r['thread_id']].append(s)
    assert len(threads)==2234
    def anchors(sid,labels):
        found=[]
        for role,q,*number in labels:
            s=sid+f':comment-{number[0]:04d}' if number else sid
            d=docs[s]; t=d['text']
            assert d['thread_id']==sid and q and t.count(q)==1,(s,q)
            i=t.index(q)
            found.append(dict(source_id=s,sha=d['sha'],role=role,field='text',start=i,end=i+len(q),quote=q))
        return found
    def total(sid): return sum(len(docs[s]['text'])+len(docs[s]['title']) for s in threads[sid])
    q=rows(S/'queries.jsonl')
    logs=load(S/'calls.json')
    assert len(q)==len(logs['queries'])==28
    ranks=defaultdict(dict)
    for result,log in zip(q,logs['queries']):
        assert result['id']==log['id'] and result['total_threads']==len(result['ranks'])<=result['limit']
        for rank,(pos,s,anchors_q) in enumerate(result['ranks'],1):
            assert rank==pos and result['id'] not in ranks[s]
            ranks[s][result['id']]=pos
            for field,a,b,match in anchors_q: assert docs[s][field][a:b]==match
    queue={r['sid']:r for r in rows(S/'queue.jsonl')}
    for sid,r in queue.items():
        assert r['ranks']==ranks.get(sid,{}) and r['chars']==total(sid) and r['sha']==docs[sid]['sha']
        assert sid in ranks or r['old_queue']
    assert not set(ranks)-set(queue)
    shown=rows(S/'shown.jsonl')
    for r in shown:
        s=r['sid'];article=docs[s]
        assert queue[s]['spans']==r['spans']
        assert len(article['title'])+sum(len(article['text'][a:b]) for a,b in r['spans'])==r['shown_chars']
    full=rows(S/'reads.jsonl')
    notes=load(D/'reading_notes.json')
    selected=load(D/'selection.json')
    assert [r['sid'] for r in full]==list(notes)==list(selected)
    assert set(notes)-{r['sid'] for r in shown}=={'ZH-E815385590'}
    assert len({queue[s]['family'] for s in notes})==len(notes)
    # Later B deliveries are audited after source adjudication, never treated as an untouched cohort.
    earlier=B/'final_joint';later=B/'portfolio_gate_check'
    bpaths=[earlier/'rows.psv',earlier/'evidence.psv',earlier/'PRIOR.md',later/'observations.psv',
            later/'RESULTS.md',B.parent/'B01/projects/matrices/scope_299.csv',
            D.parent/'same_work_followup/B03_reply.json']
    by_j={r['row']:r for r in psv(bpaths[0])}
    by_p={r['id']:r for r in psv(bpaths[3])}
    assert by_j['J21']['question']=='?' and by_j['J21']['complete']=='0' and by_j['J21']['known_topic']=='I'
    assert by_j['J21']['source_id']=='ZH-6B914725D8'
    assert all(by_j[s]['question']=='O' for s in ['J11','J24','J25'])
    assert [by_p[k]['started'] for k in ('P03','P04')]==['1','0']
    assert by_p['P06']['object_link']=='unclear'
    hits=[]
    for r in full:
        sid=r['sid']; ref=queue[sid]; note=notes[sid].copy()
        assert [p['source_id'] for p in r['parts']]==threads[sid]
        assert r['chars']==total(sid)
        sections=[]
        for part in r['parts']:
            doc=docs[part['source_id']];txt=doc['text']
            assert digest(txt.encode())==part['text_sha256'] and doc['sha']==part['sha']
            assert len(txt)==part['body_chars'] and len(doc['title'])==part['title_chars']
            start=0
            for a,b in part['spans']:
                assert start==a<=b<=len(txt) and b-a<=4500
                sections.append(f"{doc['source_id']} {doc['year']} {doc['title'] if a==0 else ''} [{a}:{b}]\n{txt[a:b]}\n")
                start=b
            assert start==len(txt)
        view=''.join(sections)
        assert digest(view.encode())==r['view_sha256'] and len(view)==r['view_chars']
        evidence=anchors(sid,note.pop('spans'))
        hit=dict(source_id=sid,source_sha=docs[sid]['sha'],family=ref['family'],chars=r['chars'],comments=len(r['parts'])-1,
                 origin='guided',read_status='full_thread',ranks=ref['ranks'],earlier_preview=ref['earlier_followup_preview'],
                 legacy_prior=ref['family_in_prior'],legacy_tags=ref['tags'],old_frame=ref['old_frame'],
                 B03_final_joint=[k for k,v in by_j.items() if v['source_id']==sid],
                 B03_portfolio_gate_check=[k for k,v in by_p.items() if v['source_id']==sid],
                 strict_pair=False,context_pair=False,**note,evidence=evidence)
        hits.append(hit)
    decisions=''.join(json.dumps(h,ensure_ascii=False,separators=(',',':'))+'\n' for h in hits)
    emit('relation_decisions.jsonl',decisions)
    action='# 面试前先核对手上的材料\n\n根据八串经历整理。事项只用于追问与准备，不能代替相应年份的招生通知。\n'
    for h in hits:
        action+=f"\n- {h['action']}（{h['source_id']}）\n"
    action+='\n[每串情境与原文坐标](relation_decisions.jsonl)\n'
    emit('prepare.md',action)
    check=[]
    for s,r in load(D/'challenge.json').items():
        check.append(dict(thread=s,read='full_thread',chars=total(s),opinion=r['opinion'],
                          documents=[dict(source_id=d,sha=docs[d]['sha'],text_chars=len(docs[d]['text']),
                                          title_chars=len(docs[d]['title'])) for d in threads[s]],evidence=anchors(s,r['spans'])))
    assert not set(notes)&{r['thread'] for r in check}
    emit('challenge_evidence.json',encode(check))
    stats=dict(query_calls=len(q),ranked_hits=sum(x['total_threads'] for x in q),ranked_threads=len(ranks),queue=len(queue),
        from_prior_queue_only=sorted(set(queue)-set(ranks)),preview_threads=len(shown),preview_chars=sum(r['shown_chars'] for r in shown),
        thread_calls=len(full),threads=len(hits),comments=sum(h['comments'] for h in hits),source_chars=sum(h['chars'] for h in hits),
        thread_view_chars=sum(r['view_chars'] for r in full),query_output_chars=sum(x['output_chars'] for x in logs['queries']),
        thread_output_chars=sum(r['cost']['output_chars'] for r in full),search_wall_s=logs['wall_s'],
        thread_cli_wall_s=round(sum(r['cost']['wall_s'] for r in full),6),repeat_display=['ZH-1494BB8D37 text[2200:3750]'],
        preview_only=len(shown)-len(hits)+1,not_opened=len(queue)-len(shown)-1,
        anchors=sum(len(h['evidence']) for h in hits),decisions_chars=len(decisions),strict_pairs=0,context_pairs=0,
        excluded_from_search_budget=dict(challenge_threads=len(check),challenge_comments=sum(len(c['documents'])-1 for c in check),
                  challenge_source_chars=sum(c['chars'] for c in check),challenge_anchors=sum(len(c['evidence']) for c in check)),
        actor='/root/a_link_search',actual_model=None,actual_reasoning_effort=None,tokens=None,fee=None)
    assert stats['preview_threads']<=60 and stats['preview_chars']<=32000
    assert stats['threads']==8 and stats['source_chars']<=66000
    emit('receipt.json',encode(stats))
    result=load(D/'reply_notes.json')
    result.update(reply_path=str((D/'relation_decisions.jsonl').relative_to(R)),reply_sha256=digest(decisions.encode()),
                  previous_reply_sha256=sha(bpaths[-1]),dependencies={str(p.relative_to(R)):sha(p) for p in bpaths},
                  input_receipts={p.name:sha(p) for p in sorted(S.iterdir()) if p.is_file()})
    emit('B03_reply.json',encode(result))
    print(json.dumps(stats,ensure_ascii=False))

if __name__=='__main__':
    dest=Path(sys.argv[1]) if len(sys.argv)>1 else None
    if dest: dest.mkdir(exist_ok=False)
    verify(dest)
