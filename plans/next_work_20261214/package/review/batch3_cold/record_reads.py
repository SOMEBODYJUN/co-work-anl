import json,hashlib,os
from pathlib import Path
N,P,R,V,T,A,B,C=(Path(os.environ[i]) for i in ('N','P','R','V','T','A','B','C'))
F=C/'first/view'
records=[]
def log(root,items,kind='full',scope='common',prefix=None):
 for item in items:
  p=root/item; raw=p.read_bytes()
  records.append(dict(path=str((prefix or root)/item),local_first_copy=str(p.relative_to(C)) if prefix else None,bytes=len(raw),unicode_chars=len(raw.decode('utf-8-sig')),sha256=hashlib.sha256(raw).hexdigest(),review=kind,scope=scope))
log(N,['SHARED_CONTEXT_v3.md','SHARED_CONTEXT_v1.md','BATCH1_SYNTHESIS.md','BATCH2_SYNTHESIS.md'])
log(R,['AGENTS.md','prompts/CURRENT_DECISIONS.md','research/knowledge_transfer/01_研究认知传承.md','research/knowledge_transfer/02_历轮研究认识与修正.md'])
log(V,['output/A_B_Review_20261214.md','output/ROOT_EVIDENCE_NOTES.md'])
log(F,['README.md','HANDOFF.md','START_WORK.md','ROADMAP.md','ACCEPTANCE.md','DESIGN_EVIDENCE.md','REPLAY.md','TASK_CLAIMS.csv','prompts/00_COMMON.md','prompts/01_WORK_A.md','prompts/02_WORK_B.md'],prefix=P)
log(F,['TASK_INDEX.json']+[str(i.relative_to(F)) for i in sorted((F/'prompts').glob('*.md'))[3:]],scope='handoff',prefix=P)
log(P,['teaching/CASEBOOK.md','tools/replay.py','evidence/history/b_research_cards.md','evidence/experiments/direction/direction_probe.py','evidence/experiments/retrieval/replay.py','evidence/experiments/workload/corpus_load_probe.py'],scope='handoff')
log(T.parent,['SNAPSHOT.json'],scope='handoff')
log(A,['RESUME.md','README_TOOLS.md'],scope='handoff')
log(B,['RESUME.md','TECHNICAL_STATUS.md','MEASUREMENTS.md'],scope='handoff')
log(A,['tools/corpus.py'],'selected CLI and query sections, including lines 205–end','other')
log(A,['tools/corpus_extra.py'],'lines 1–225','other')
log(B,['entry/initial/matrix.csv'],'header and first 2 rows','matrix')
log(B,['joint_followup/structure/transfer/results/ledger.csv'],'header/lines 2,97 seen, all rows processed in direction','matrix')
log(P,['evidence/history/history_trace.csv'],'header + first 2 rows, all 179 primary refs checked by SHA','history')
log(P,['teaching/evidence.jsonl'],'first 4 displayed, all 12 coordinates and hashes checked by script','teaching')
log(P,['evidence/experiments/retrieval/report.md'],'matched lines on character budget','other')
log(T.parent,['FILES.csv'],'all files verified by script, head displayed','verification')
log(T,['data/sources/articles.jsonl','data/sources/comments.jsonl'],'programmatic scan plus full five selected threads identified in log/*.out and optional/linked.out','corpus')
log(C,['log/search.out','log/thread.out','log/XH-F3D0ED1E27.out','log/ZH-01FABC8710.out','log/ZH-0547A138D1.out','run/workload.json','run/direction/direction_probe.json','run/retrieval/run.json','optional/linked.out','optional/author.out','optional/recovered.out'],scope='results')
log(C,['run/retrieval/metrics.csv','run/direction/direction_strata.csv'],'byte match and first rows only','results')
log(C,['run/retrieval/ranks.json'],'timing difference inspected, full parsed comparison excluding only query_seconds','results')
common=[r for r in records if r['scope']=='common']
assert len(common)==21 and common[0]['sha256']=='bee84d138cb21528c3e06814f4c89e6cac0e3140779da726512379fa01def72e'
d=dict(agent='/root/design_b3_cold',configuration='主控指定 gpt-6.3-astra / ultra，以主控实际派工日志为准。共同背景文件，非自动全历史fork。',common_count=len(common),common_unicode_chars_excluding_BOM=sum(r['unicode_chars'] for r in common),other_third_batch_reports_read=False,initial_reading_provenance='V/ROOT_EVIDENCE_NOTES.md 初次探路未见，依据SHARED_CONTEXT_v1的完整路径使用 V/output/ROOT_EVIDENCE_NOTES.md。该情况与P入口无关。',tokens=None,fees=None,intervention='首次锁稿前未向主控提问，未获答案。初见SHA上报后主控确认另行处理，不计入本席首次结果。',entries=records)
Path('read_log.json').write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n')
print(len(records),len(common),d['common_unicode_chars_excluding_BOM'])
