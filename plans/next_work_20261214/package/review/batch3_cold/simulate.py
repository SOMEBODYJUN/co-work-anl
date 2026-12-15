from pathlib import Path
import json,csv
base=Path('first/view')
trial=Path('trial')
with (base/'TASK_CLAIMS.csv').open(encoding='utf-8-sig',newline='') as f:
 rows=list(csv.DictReader(f))
c=rows[0]
assert c['task_id']=='C00' and c['status']=='ready' and not c['claimed_by']
snap=json.loads((trial/'input_manifest.json').read_text())['archive']['commit']
c.update(status='blocked',claimed_by='/root/design_b3_cold（仅本地接手试验）',input_version=snap+'（归档基线）',output_directory='trial/',next_checkpoint='正式工作树核真实HEAD和两边在办事项，互读同一份CURRENT后解阻',blocker='本席仅获无.git归档，不触碰外部工作树，未由正式A/B主控互读',completion_evidence='本地试验材料 CURRENT.md、input_manifest.json、../checks.json、../first/guided.md，正式C00未验收')
with (trial/'TASK_CLAIMS.csv').open('w',encoding='utf-8-sig',newline='') as f:
 writer=csv.DictWriter(f,fieldnames=list(c));writer.writeheader();writer.writerows(rows)
assert len(rows)==13 and not any(r['claimed_by'] for r in rows[1:])
print('1 simulated C00, 12 unchanged, 0 live claims')
