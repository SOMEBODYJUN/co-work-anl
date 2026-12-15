from pathlib import Path
import hashlib,os,json,sys
from collections import Counter
import csv
P,N,V,R,O=(Path(os.environ[k]) for k in ('P','N','V','R','O'))
B=R/'research/B/20261213_quant_study'
full={N:'SHARED_CONTEXT_v3.md SHARED_CONTEXT_v1.md BATCH1_SYNTHESIS.md BATCH2_SYNTHESIS.md',
      P:'README.md HANDOFF.md START_WORK.md ROADMAP.md ACCEPTANCE.md DESIGN_EVIDENCE.md REPLAY.md TASK_CLAIMS.csv TASK_INDEX.json prompts/00_COMMON.md prompts/01_WORK_A.md prompts/02_WORK_B.md prompts/07_MEASUREMENT.md prompts/08_MATHEMATICS.md teaching/CASEBOOK.md tools/replay.py evidence/history/b_research_cards.md evidence/experiments/direction/direction_probe.py evidence/experiments/direction/probe/direction_probe.json',
      V:'output/A_B_Review_20261214.md output/ROOT_EVIDENCE_NOTES.md',
      R:'AGENTS.md prompts/CURRENT_DECISIONS.md research/knowledge_transfer/01_研究认知传承.md research/knowledge_transfer/02_历轮研究认识与修正.md',
      B:'RESUME.md TECHNICAL_STATUS.md MEASUREMENTS.md joint_followup/structure/measure.py joint_followup/conditional/src/entryconditional/data.py joint_followup/conditional/results/coverage.csv continuation/interaction_next/assemble_next.py continuation/interaction_next/attribution.py continuation/options_joint_next/RESULTS.md final_conditions/RESULTS.md continuation/naming_selection/RESULTS.md continuation/naming_selection/results/naming_by_scope.csv continuation/naming_selection/results/scoped_totals.csv continuation/naming_selection/results/summary.csv continuation/grouped_factor_followup/results/cases.csv continuation/options_joint_next/results/clock.csv'}
parts={P:'evidence/history/coverage.json evidence/history/report.md evidence/experiments/direction/probe/direction_strata.csv',
       B:'joint_followup/conditional/src/entryconditional/model.py joint_followup/conditional/src/entryconditional/run.py continuation/interaction_next/RESULTS.md continuation/interaction_next/compare.py continuation/interaction_next/results/cells.csv continuation/interaction_next/results/coverage.csv continuation/interaction_next/results/units.csv continuation/interaction_next/evidence.psv continuation/interaction_next/origins.psv continuation/gate_contrast_next/results/paths.csv final_joint/results/matrix.csv final_decision/RESULTS.md final_decision/results/cases.csv final_conditions/inputs/rank_inputs.csv final_conditions/results/rank_groups.csv continuation/gate_requirements/results/carry.csv continuation/options_joint_next/run.py continuation/options_joint_next/check.py final_conditions/evaluate.py final_conditions/check.py final_decision/evaluate.py continuation/naming_selection/replay.py'}
dest={B:'B',P:'P',N:'N',V:'V',R:'R'}
def refs(m):
    a={}
    for root,paths in m.items():
        for path in paths.split():
            t=(root/path).read_bytes()
            a[dest[root]+'/'+path]=dict(sha256=hashlib.sha256(t).hexdigest(),chars=len(t.decode('utf-8')))
    return a
def source_info():
    a={}
    for name in ['articles','comments']:
        for i,line in enumerate((R/f'data/sources/{name}.jsonl').open(newline='\n'),1):
            t=json.loads(line)
            if t['thread_id'] in {'ZH-BC82B0150B','ZH-5326252E3F','XH-7A96BDD136','XH-202B7AFE17','ZH-77855F6FA5','ZH-F000228C4B'}:
                a[t['source_id']]=dict(kind=name,line=i,sha=t['sha'],chars=len(t['text']))
    return a
summary=dict(version='initial_b3_math',model_request='gpt-6.3-astra/ultra, see parent scheduler for actual configuration',history='shared files, no claim of automatic full-history fork',B='R/research/B/20261213_quant_study',R='review_workspace/input/repository',V='review_workspace',N='next_phase_design_20261214',P='deliverables/College_Analysis_Next_Work_20261214 (reviewed preview at issue lock)',full=refs(full),targeted=refs(parts),read_full_source_text=source_info(),machine_only_or_partial_table_checks='targets/inputs.json, direction_replay/direction_probe.json, replay.sh and replay.log',limits='No blind validation, full-corpus semantic census, new prediction fit, official-rule retrieval, original republishing or remote operations. First displayed output truncated parts of knowledge_transfer/01 and A_B_Review; reread gaps. Earlier terminal broken pipe from cat ... | head -1 only; source reopened by LF. Targeted 92B7F00D9A checked family label only, no identity inferred.',trials=['bash replay.sh','python3 -B check_targets.py "$R" "$O/targets"'],token_cost=None,fee=None)
summary['full_char_total']=sum(t['chars'] for t in summary['full'].values())
summary['article_comment_text_char_total']=sum(t['chars'] for t in summary['read_full_source_text'].values())
(O/'read_log.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(len(summary['full']),summary['full_char_total'],len(summary['read_full_source_text']),summary['article_comment_text_char_total'])
