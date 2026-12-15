"""Summarize programmatic and reading coverage of the first-pass B review."""
from collections import Counter
import ast, hashlib, csv, io,json,sys,tarfile,re
from pathlib import Path
root=Path(sys.argv[1]).resolve()
D=Path(__file__).resolve().parent
B=root/'research/B/20261213_quant_study'
md='''RESUME.md REPORT.md TECHNICAL_STATUS.md A_M_REQUESTS.md MEASUREMENTS.md semantic/README.md attendance/RESULTS.md attendance/independent_challenge.md attendance/targeted/RESULTS.md methods/adapter/README.md methods/adapter/SUPPORT.md methods/independent_v2/README.md reporting/README.md joint_followup/phase/README.md joint_followup/structure/design.md joint_followup/structure/transfer/RESULTS.md continuation/started_within_entry/README.md continuation/started_within_entry/extension/RESULTS.md continuation/home_recommendation/RANKING.md'''.split()
md += ['continuation/'+x+'/RESULTS.md' for x in 'report_calibration report_layers report_replication naming_transfer naming_selection comment_evidence score_rules cohort_flow cohort_exposure interaction_next gate_contrast_next joint_decision structure_transfer grouped_factor_followup'.split()]
md += ['continuation/'+x+'/DESIGN.md' for x in 'interaction_next structure_transfer naming_transfer grouped_factor_followup'.split()]
md += ['continuation/grouped_factor_followup/'+x+'.md' for x in ['BLIND','CHALLENGE']]
md += [str(x.relative_to(B)) for x in B.glob('final_*/*.md') if x.name in ['DESIGN.md','RESULTS.md','FOLLOW.md','INDEPENDENT_FACTOR_READER.md','TIMING_CHALLENGE.md']]
py='''entry/entry_model.py entry/frozen_comparison.py methods/adapter/src/entryqlib/study.py reporting/report_structure.py reporting/retrieval/rank.py continuation/grouped_factor_followup/fit.py attendance/compare.py attendance/targeted_review.py joint_followup/options/retrieve.py joint_followup/structure/measure.py continuation/interaction_next/assemble_next.py continuation/interaction_next/compare.py final_conditions/check.py final_conditions/derive.py final_conditions/evaluate.py final_decision/filter.py final_decision/evaluate.py final_joint/replay.py final_joint/follow.py'''.split()
target='''contact/signals/README.md continuation/gate_transfer/RESULTS.md joint_followup/phase/timing_value/README.md semantic/review.py continuation/structure_transfer/replay.py'''.split()
tables='''joint_followup/structure/profiles.psv continuation/interaction_next/results/units.csv continuation/interaction_next/additions.psv continuation/interaction_next/results/ruc.csv continuation/naming_selection/results/scoped_totals.csv continuation/naming_selection/results/name_evidence.csv continuation/naming_selection/results/summary.csv final_joint/actions.psv final_decision/cases.psv'''.split()
calc='''entry/initial/matrix.csv entry/initial/predictions.csv reporting/initial/matrix.csv reporting/initial/predictions.csv reporting/retrieval/locked/scores.csv semantic/reading_evidence.csv semantic/reading_notes.csv attendance/targeted/recalibrated.csv joint_followup/structure/transfer/results/ledger.csv joint_followup/structure/profiles.psv continuation/interaction_next/results/units.csv continuation/interaction_next/results/predictions.csv continuation/report_layers/results/matrix.csv'''.split()
records=[]
csv.field_size_limit(100000000)
for path in sorted(B.rglob('*')):
    if not path.is_file():continue
    raw=path.read_bytes()
    key=str(path.relative_to(B))
    ext=path.suffix
    r=dict(path=str(path.relative_to(root)),size=len(raw),sha256=hashlib.sha256(raw).hexdigest(),type=ext or 'text',human='程序遍历，未登记为逐件语义深读')
    if key in md+py:r['human']='主体全文通读'
    if key in target:r['human']='目标段落与逻辑定位'
    if key in tables:r['human']='逐项核读关键字段'
    if key in calc:
        r['calculation']='audit.py / supplement.py'
        if key not in tables:r['human']='关键字段和选定证据定位'
    if ext=='.gz':
        with tarfile.open(fileobj=io.BytesIO(raw)) as f:
            r['members']=len(f.getmembers())
            r['member_types']=Counter(Path(x.name).suffix for x in f.getmembers() if x.isfile())
    else:
        data=raw.decode('utf-8-sig')
        r['logical_newlines']=data.count('\n')
        if ext in ('.tsv','.psv','.csv'):
            reader=csv.reader(io.StringIO(data),delimiter={'.tsv':'\t','.psv':'|','.csv':','}[ext])
            fields=next(reader,[])
            widths=Counter()
            for row in reader:widths[len(row)]+=1
            r.update(fields=fields,widths=widths,rows=sum(widths.values()))
        elif ext=='.py':
            t=ast.parse(data)
            r['functions']=[(n.name,n.lineno) for n in ast.walk(t) if isinstance(n,(ast.FunctionDef,ast.ClassDef))]
        elif ext=='.json':
            body=json.loads(data)
            r['json_form']=type(body).__name__
            r['json_keys_or_n']=list(body)[:30] if isinstance(body,dict) else len(body) if isinstance(body,list) else 1
        elif ext=='.md':
            r['headings']=[x[:110] for x in data.split('\n') if x.startswith('#')][:40]
        else:r['text_char_count']=len(data)
    records.append(r)
v={'base':'repository','scope':str(B.relative_to(root)),'n':len(records),'human':Counter(x['human'] for x in records),'method':'B 目录枚举、读取每个文件全字节并算 SHA256。除归档查成员外均解码，表格按分隔符遍历所有行看宽度和字段，代码 AST，JSON 结构解析，Markdown 提取标题，其他文本按字符读取。语义通读与复算限于单独标出的对象；个别另作抽查未记入通读。主体通读不意味逐行校算。未运行上游套件、全链或联网取证。','types':Counter(x['type'] for x in records),'related':[{'path':k,'scope':'关联入口与背景通读'} for k in 'AGENTS.md README.md HANDOFF.md prompts/CURRENT_DECISIONS.md prompts/WORK_B_DRAFT.md research/knowledge_transfer/01_研究认知传承.md verification/READING_REVIEW.md research/review/20261214_AB/REVIEW.md'.split()]+[{'path':'data/current/application_analysis_wide.csv','scope':'读取全表，审核入口、证据和参加列'},{'path':'data/sources/articles.jsonl','scope':'逐行解析全部，按 source_id 和码点核对；正文深读含 XH-A65F0F8AB9、XH-7A96BDD136、XH-4A1A47F0EA，引用定位见两张 evidence.csv 和正文。'},{'path':'data/sources/comments.jsonl','scope':'逐行解析全表，定点回查 semantic/reading_evidence.csv'}],'records':records}
print(v['n'],v['human'],v['types'])
print([k for k in md+py+target+tables+calc if not (B/k).exists()])
(D/'coverage.json').write_text(json.dumps(v,ensure_ascii=False,indent=1)+'\n')
