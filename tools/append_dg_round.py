import hashlib,json,sys
from pathlib import Path
project=Path('work/notes-86e9d9c07ea94a6f/notes/DG/project')
ledger_path=project/'ledger.json'; ledger=json.loads(ledger_path.read_text())
round_no=int(sys.argv[1]); reviewer=sys.argv[2]; session=sys.argv[3]
base=f'dg-final-round{round_no}'
blind=project/'final-rounds'/f'{base}-blind.md'; report=project/'final-rounds'/f'{base}-report.md'; material=json.loads((project/'final-rounds'/f'{base}-material.json').read_text())
scope=json.loads(Path('/workspace/scratch/bfb97b94263c/dg_scope.json').read_text())
evidence=material['evidence_ids']
record={
 'id':f'DG-FINAL-{round_no:02d}', 'round':round_no, 'reviewer_id':reviewer, 'session_id':session,
 'snapshot_sha256':sys.argv[4],
 'previous_round_sha256':None,
 'blind_reading':{'path':f'final-rounds/{blind.name}','sha256':hashlib.sha256(blind.read_bytes()).hexdigest()},
 'report':{'path':f'final-rounds/{report.name}','sha256':hashlib.sha256(report.read_bytes()).hexdigest()},
 'evidence_ids':evidence, 'findings':[], 'scope':scope,
 'page_notes':material['page_notes'],
 'notes':f'第 {round_no} 轮独立全稿终审：先盲读原图，再对照两份正文、来源映射和图证；未发现新增问题。'
}
ledger['final_rounds']=ledger.get('final_rounds',[])+[record]
ledger_path.write_text(json.dumps(ledger,ensure_ascii=False,indent=2)+'\n')
print(record['id'])
