"""Hash inputs and check source IDs in previous work, without returning old labels."""
from pathlib import Path
import hashlib,json,re,sys,subprocess
R=Path(__file__).resolve().parents[5]
B='research/B/20261213_quant_study/'
N='research/next_stage/'
HEAD='4bac3962e25316626b53bd8a7c483aa603446e63'
ids=dict(Q='XH-C95F07BBA6',P='ZH-19D7910EDB',X='XH-5A494CD177',N='ZH-0BB66E87E6',D='ZH-EA6846DEDC')
areas=[B+d for d in ['final_decision','continuation/options_joint_next','continuation/gate_requirements','continuation/joint_decision','continuation/backup_transfer']]+[N+'B04', N+'B01/opportunities']
def sha(data):
    return hashlib.sha256(data).hexdigest()
def index():
    paths=['data/sources/'+k+'.jsonl' for k in ('articles','comments')]
    evidence=['sources.psv','rules.psv','inputs/public_sha.csv','inputs/rank_inputs.csv','inputs/language_inputs.csv','evaluate.py','check.py']
    tools=[B+'final_conditions/'+x for x in evidence]+[B+'continuation/options_joint_next/'+x for x in ['run.py','check.py','results/actions.csv','results/clock.csv']]+[B+'final_decision/evaluate.py',B+'continuation/gate_requirements/replay.py',N+'B04/window_decisions/replay.py']
    fingerprint={p:sha((R/p).read_bytes()) for p in paths+tools}
    all_docs=[json.loads(l) for p in paths for l in (R/p).open()]
    checked={}
    for key,v in ids.items():
        rows=[x for x in all_docs if x['thread_id']==v]
        assert rows[0]['source_id']==v
        author=json.loads(rows[0]['meta']).get('author_key_hash')
        checked[key]=dict(thread=v,author_candidates=[x['source_id'] for x in all_docs if author and json.loads(x['meta']).get('author_key_hash')==author],docs=[dict(source=x['source_id'],source_sha=x['sha'],text_sha=sha(x['text'].encode()),chars=len(x['text'])) for x in rows])
    existing=subprocess.check_output(['git','ls-tree','-r','--name-only',HEAD,'--',*areas],cwd=R,text=True).splitlines()
    seen={}; prior_ids={i:[] for i in ids}
    for path in existing:
        body=(R/path).read_text(errors='ignore')
        for doc in set(re.findall('[A-Z]{2}-[A-F0-9]{10}',body)):
            seen.setdefault(doc,set()).add(path)
    for k,v in ids.items():
        prior_ids[k]=sorted(seen.get(v,[]))
    assert all(not prior_ids[k] for k in 'QPX')
    return dict(base=HEAD,read_only=fingerprint,sources=checked,prior_scopes=areas,prior_files=len(existing),prior_literal_id_hits=prior_ids)
if __name__=='__main__':
    print(json.dumps(index(),ensure_ascii=False,indent=2))
