"""Record files of this review. Does not mark programmatic tests as semantic reading."""
from pathlib import Path
import json,hashlib
N=Path(__file__).resolve().parents[1]
B=N.parent
P=B/'deliverables/College_Analysis_Next_Work_20261214'
V=B/'review_workspace'
R=V/'input/repository'
L=[]
def capture(files, label):
    for p in files:
        b=p.read_bytes()
        L.append(dict(file=str(p.relative_to(B)),sha256=hashlib.sha256(b).hexdigest(),lines=b.count(b'\n')+int(not b.endswith(b'\n')),scope=label))
capture([N/(s+'.md') for s in ('SHARED_CONTEXT_v4','SHARED_CONTEXT_v1','BATCH1_SYNTHESIS','BATCH2_SYNTHESIS','BATCH3_SYNTHESIS')]+[R/'AGENTS.md',R/'prompts/CURRENT_DECISIONS.md',R/'research/knowledge_transfer/01_研究认知传承.md',R/'research/knowledge_transfer/02_历轮研究认识与修正.md',V/'output/A_B_Review_20261214.md',V/'output/ROOT_EVIDENCE_NOTES.md']+[P/(s+'.md') for s in ('AGENTS','README','HANDOFF','START_WORK','ROADMAP','ACCEPTANCE','FIRST_WORK_ORDERS','DISPATCH','COORDINATION','DESIGN_EVIDENCE','REPLAY')]+[P/'TASK_CLAIMS.csv']+[next((P/'prompts').glob('0'+str(i)+'*')) for i in range(3)],'共同清单全文')
assert len(L)==26 and L[0]['sha256']=='ddb10ec9960b83a4bf4684f55e5919990084028e862d8f09bd92592607fee9d4'
capture([P/'TASK_INDEX.json']+[p for p in sorted((P/'prompts').glob('*.md')) if p.name[:2] not in ('00','01','02')]+[P/'review/CONVERGENCE.md',P/'evidence/history/b_research_cards.md',P/'evidence/experiments/direction/direction_probe.py',P/'evidence/experiments/workload/corpus_load_probe.py',*sorted((P/'tools').glob('*.py'))]+[N/('batch3_'+s)/f for s in ('goal','cold') for f in ('issues.json','report.md')],'角色全文')
capture([R/'research/A/20261212_language_study/tools/corpus.py',P/'evidence/history/history_trace.csv']+list(sorted((P/'archive/design/preview_before_batch3').glob('*.md')))+list(sorted((P/'archive/design/preview_before_batch3/prompts').glob('*.md'))),'取相关段落比对或程序定位，非全文复读')
capture([P/'archive/design/SHARED_CONTEXT_v1.md',P/'evidence/experiments/reading/logs/claim_versions.json',R/'data/sources/articles.jsonl',R/'data/sources/comments.jsonl',R/'data/current/application_analysis_wide.csv',R/'research/B/20261213_quant_study/joint_followup/structure/transfer/results/ledger.csv',R/'research/B/20261213_quant_study/joint_followup/conditional/results/direction_switches.csv',P/'review/batch3_math/check_targets.py'],'程序扫描、执行或核指纹，非全文复读')
with open('read_log.json','x') as f:
    json.dump(dict(common_count=26,scope="第四批独立工单核查。共同清单与第三批既有报告。无同批他席报告。初始目录和原件保持只读。",files=L),f,ensure_ascii=False,indent=2)
print(len(L))
