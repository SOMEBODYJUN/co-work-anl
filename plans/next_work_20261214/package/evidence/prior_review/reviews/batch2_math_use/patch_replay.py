"""Replay B's original functions, substituting only one action in a temporary review directory.
Run python -B diagnose.py followed by python -B patch_replay.py. No edits to input repository.
"""
import csv,sys,json,tempfile
from pathlib import Path
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parents[1]/'input/repository/research/B/20261213_quant_study/final_joint'))
import replay
acts=replay.read_rows(replay.INPUT,'|')
patch,=replay.read_rows(P/'J17_action_only.psv','|')
old,old_e,old_a=replay.assemble()
assert [{k:('' if v is None else str(v)) for k,v in r.items()} for r in old]==replay.read_rows(replay.HERE/'results/matrix.csv')
assert replay.windows(old)==[{k:(int(v) if k in ('days','n','too_short_lo','too_short_hi') else v) for k,v in r.items()} for r in replay.read_rows(replay.HERE/'results/windows.csv')]
with tempfile.TemporaryDirectory(dir=P) as tmp:
    replay.INPUT=Path(tmp)/'actions.psv'
    with replay.INPUT.open('w',newline='') as h:
        writer=csv.DictWriter(h,fieldnames=list(acts[0]),delimiter='|',lineterminator='\n')
        writer.writeheader()
        writer.writerows(patch if row['key']=='J17' else row for row in acts)
    new,new_e,new_a=replay.assemble()
assert [a['key'] for a,b in zip(old,new,strict=True) if a!=b]==['J17']
assert replay.windows(old)==replay.windows(new)
assert old_a==new_a
assert [z for z in old_e if z['key']!='J17']==[z for z in new_e if z['key']!='J17']
def result(rs,es):
    return {'anchors':len(es),'timing':[x for x in replay.score(rs) if x['panel'] in ('all','received_signal')],'complete4':sum(all(r[k]!='?' for k in ('eligibility','did_prepare','opened','advanced')) for r in rs)}
out={'changed':['J17'],'windows_unchanged':True,'a_anchors_unchanged':True,'old':result(old,old_e),'edited':result(new,new_e)}
(P/'J17_replay.json').write_text(json.dumps(out,ensure_ascii=False,indent=1)+'\n')
