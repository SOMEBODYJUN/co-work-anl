import json,sys,hashlib
from pathlib import Path
R=Path(sys.argv[1]).resolve(); W=Path(__file__).resolve().parent
B=R/'research/B/20261213_quant_study';V=R.parents[1]
docs={}
def log(base,items,method):
    for item in items.split():
        f=base/item
        rel=str(f.relative_to(V))
        if rel not in docs:docs[rel]={'path':rel,'checks':[],'sha256':hashlib.sha256(f.read_bytes()).hexdigest()}
        docs[rel]['checks'].append(method)
log(V,'REVIEW_CONTEXT.md BATCH1_SYNTHESIS_FOR_CHALLENGE.md reviews/batch1_b/report.md reviews/batch1_context/report.md reviews/batch1_b/duplicate_evidence.csv reviews/batch1_b/ordinal_evidence.csv','全文读，作为待挑战判断与目标编号，未调用第一批脚本')
log(R,'AGENTS.md research/knowledge_transfer/01_研究认知传承.md verification/READING_REVIEW.md HANDOFF.md README.md prompts/CURRENT_DECISIONS.md data/current/README_先读这里.md','全文读')
log(B,'''attendance/RESULTS.md attendance/targeted/RESULTS.md attendance/independent_challenge.md attendance/compare.py attendance/targeted_review.py
semantic/README.md semantic/scan.py semantic/review.py
joint_followup/structure/design.md joint_followup/structure/measure.py joint_followup/structure/profiles.psv joint_followup/structure/fit.py joint_followup/structure/transfer/transfer.psv joint_followup/structure/requirements.txt
joint_followup/conditional/requirements.txt joint_followup/conditional/src/entryconditional/data.py joint_followup/conditional/src/entryconditional/run.py joint_followup/conditional/src/entryconditional/model.py
continuation/structure_transfer/assemble.py continuation/structure_transfer/replay.py
continuation/interaction_next/DESIGN.md continuation/interaction_next/RESULTS.md continuation/interaction_next/assemble_next.py continuation/interaction_next/compare.py continuation/interaction_next/attribution.py continuation/interaction_next/additions.psv''','阅读正文或实现，含核心选样、组权和版本校验')
log(B,'reporting/report_structure.py entry/entry_model.py portfolios/v2/readlists.py joint_followup/structure/upstream.json semantic/reading_notes.csv joint_followup/credentials/results/matrix.csv','定位查读取入口、分组、输入版本及相关记录')
log(R,'data/current/current_fusion.sqlite','SQLite 只读，核 facts/evidence/relations/identity_reviews/merge 类表及 applications、宽表、阶段、来源，枚举全文档关联，未逐行人工阅读')
log(R,'data/current/application_analysis_wide.csv data/sources/articles.jsonl data/sources/comments.jsonl research/B/v0.9_recovered/data/document_report_indicator_matrix.csv','程序全量解析，原文与字段按目标核读')
log(B,'''attendance/followup/matrix.csv attendance/targeted/recalibrated.csv attendance/targeted/ranked_threads.csv continuation/report_layers/results/matrix.csv
joint_followup/conditional/results/scores.csv joint_followup/conditional/results/metrics.csv joint_followup/conditional/results/support.csv
joint_followup/structure/development/predictions.csv joint_followup/structure/transfer/results/predictions.csv joint_followup/structure/transfer/results/ledger.csv joint_followup/structure/development/scores.csv joint_followup/structure/transfer/results/scores.csv
continuation/structure_transfer/results/coverage.csv continuation/structure_transfer/results/events.csv continuation/interaction_next/results/scores.csv continuation/interaction_next/results/coverage.csv continuation/interaction_next/results/cells.csv continuation/interaction_next/results/units.csv''','程序解析或重算结果对照，人工定位相关原行')
log(B,'''joint_followup/credentials/results/matrix.csv joint_followup/credentials/thresholds.psv joint_followup/eligibility/observations.psv
portfolios/leads/candidates.csv portfolios/v1/bags.csv portfolios/v1/named.csv portfolios/v2/lists/events.csv portfolios/v2/selection/extra_rows.csv portfolios/v3/results/events.csv
continuation/structure_transfer/DESIGN.md continuation/structure_transfer/extensions.psv continuation/structure_transfer/revisions.psv continuation/structure_transfer/stress.psv
continuation/interaction_next/origins.psv continuation/interaction_next/additions.psv continuation/interaction_next/evidence.psv continuation/interaction_next/upstream.json
joint_followup/structure/upstream.json''','审查副本执行时作为输入，按脚本解析或核哈希，未逐条人工阅读')
log(B,'''joint_followup/structure/fit.py joint_followup/structure/measure.py joint_followup/conditional/src/entryconditional/model.py joint_followup/conditional/src/entryconditional/data.py joint_followup/conditional/src/entryconditional/run.py
continuation/structure_transfer/assemble.py continuation/structure_transfer/replay.py continuation/interaction_next/assemble_next.py continuation/interaction_next/compare.py continuation/interaction_next/attribution.py''','在临时副本执行，按 consumer_rebuild.py 做受控版本修改')
items=sorted(docs.values(),key=lambda v:v['path'])
record=dict(files=items,count=len(items),path_base='review_workspace',source_text_manual_full=['ZH-B8404EDAE7','XH-7A96BDD136','XH-A65F0F8AB9','ZH-F000228C4B','ZH-2A7835FD64','ZH-DA4AFAA711','ZH-F9B2CC49A1'],source_text_targeted=['ZH-22288D1375','ZH-2EF2CACD17','ZH-2515DC369B','ZH-79D99E2864','ZH-7D06E30BB2','ZH-6EE06AADEA','ZH-157494CCB5','ZH-19D7910EDB','XH-6CDAE4E230','XH-9455D293E6','ZH-9997A81FDE'],additional='全仓 Python 文本仅定位相关消费者，不计全文阅读。审查目录的输出、脚本副本及临时复制但未调用的文件不计。')
(W/'coverage.json').write_text(json.dumps(record,indent=2,ensure_ascii=False)+'\n')
print(len(items))
