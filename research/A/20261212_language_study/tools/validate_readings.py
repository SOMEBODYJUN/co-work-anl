"""Validate source bytes, quotes and immutable first snapshots; not semantics."""
import argparse,hashlib,json
from pathlib import Path
STUDY=Path(__file__).resolve().parents[1]
def main(lock=False):
    phases={r['source_id']:r['phase'] for r in json.loads((STUDY/'protocol/materials.json').read_text())['materials']}
    locks_path=STUDY/'analysis/first_locks.jsonl';locks={}
    if locks_path.exists():
        with locks_path.open() as f:
            for line in f:
                if line.strip():
                    r=json.loads(line);locks[r['path']]=r['sha256']
    errors=[];rows=[];new=[]
    for arm in ('primary','independent','m0','m0_extra','m1','m2'):
        for p in sorted((STUDY/'outputs'/arm).glob('*.json')):
            rel=str(p.relative_to(STUDY));raw=p.read_bytes();digest=hashlib.sha256(raw).hexdigest()
            try:
                r=json.loads(raw);sid=r['source_id'];inp=json.loads((STUDY/'inputs'/(sid+'.json')).read_text())
                source_rows={x['source_id']:x for x in [inp['article'],*inp['comments']]}
                if r.get('source_sha')!=inp['article']['sha']:errors.append([rel,'source_sha mismatch'])
                cited=0
                for c in r.get('claims',[]):
                    for e in c.get('evidence',[]):
                        cited+=1;source=source_rows.get(e.get('source_id'))
                        if source is None:errors.append([rel,c.get('id'),'evidence source outside assigned thread']);continue
                        field=e.get('field','text');text=source.get(field,'');q=e.get('quote','')
                        if not q or q not in text:errors.append([rel,c.get('id'),'quote absent']);continue
                        if 'start' in e and text[e['start']:e.get('end',e['start']+len(q))]!=q:errors.append([rel,c.get('id'),'offset mismatch'])
                        if e.get('source_sha') and e['source_sha']!=source['sha']:errors.append([rel,c.get('id'),'evidence hash mismatch'])
                is_patch='.revision' in p.name and 'claims' not in r
                complete=None if is_patch else set(r.get('read_sources',[]))==set(source_rows)
                if complete is False:errors.append([rel,'reported read_sources differs from assigned thread'])
                if arm in ('primary','independent') and p.name.endswith('.first.json'):
                    if rel in locks and locks[rel]!=digest:errors.append([rel,'FIRST FILE MODIFIED'])
                    elif rel not in locks:new.append({'path':rel,'source_id':sid,'sha256':digest})
                rows.append({'path':rel,'source_id':sid,'phase':phases[sid],'arm':arm,'claims':len(r.get('claims',[])),'evidence_refs':cited,'read_source_ids_match':complete,'sha256':digest})
            except (ValueError,KeyError,TypeError) as e:errors.append([rel,str(e)])
    if lock and not errors and new:
        locks_path.parent.mkdir(exist_ok=True)
        with locks_path.open('a') as f:
            for r in new:f.write(json.dumps(r,ensure_ascii=False)+'\n')
    result={'scope':'Exact frozen source/hash/quote/coordinate and reported input coverage checks only; does not establish semantic support or real reading','rows':rows,'errors':errors,'new_first_files_locked':len(new) if lock and not errors else 0}
    out=STUDY/'analysis/reading_integrity.json';out.parent.mkdir(exist_ok=True);out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'files':len(rows),'evidence_refs':sum(r['evidence_refs'] for r in rows),'errors':errors,'new_first_files_locked':result['new_first_files_locked']},ensure_ascii=False,indent=2))
    return bool(errors)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--lock-first',action='store_true');a=p.parse_args();raise SystemExit(main(a.lock_first))
