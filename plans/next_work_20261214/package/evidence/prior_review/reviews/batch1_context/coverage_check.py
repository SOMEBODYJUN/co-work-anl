"""Historical slice inventory plus the current files used as comparators. Run from any cwd."""
import ast,collections,csv,hashlib,json,re,sqlite3,sys
from pathlib import Path
OUT=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else OUT.parents[1]/'input/repository'
csv.field_size_limit(100000000)
A='research/A/20261212_language_study/'
B='research/B/20261213_quant_study/'
full=set('''AGENTS.md README.md START-HERE.md HANDOFF.md MISSING.md
research/TECHNICAL_PRIORITY.md research/agent-design/README.md research/agent-design/spec-template.json
research/review/20261214_AB/REVIEW.md research/B/v0.9_report.md research/B/v0.9_recovered/README.md
prompts/history/assistant/R047_01.md prompts/history/assistant/R085_02.md prompts/history/assistant/R095_01.md
verification/history/ROUND3_READING_CORRECTION.md
research/A/round01/README.md research/A/round01/OPERATIONS_ACTUALLY_USED.md
research/A/round02/README.md research/A/round03/README.md
research/A/v5_p2/README.md research/A/v5_p2/HANDOFF_PATCH_REPORT.md research/A/v5_p2/SOURCE_REPAIR_REPORT_P2.md
research/A/v5_p2/RESEARCH_REPORT_V5.md
research/A/v5_p2/agent/MECHANISM_OPERATIONS.md research/A/v5_p2/agent/QUANT_HANDOFF.md'''.split())
for glob in ['prompts/*.md','prompts/history/user/*.md','research/knowledge_transfer/0[125]*.md','research/knowledge_transfer/README.md','verification/*.md','archives/college-analysis/workspaces/*/TASK.md','archives/college-analysis/workspaces/*/journal.md','studios/*/*.md','data/current/README*.md','scripts/*.py','research/B/v0.9_recovered/analysis/run_*.py']:
    full|={str(p.relative_to(R)) for p in R.glob(glob)}
for f in ['factor_holdout_metrics','semantic_role_held_document_metrics','phase_update_metrics','hierarchical_metrics']:full.add('research/B/v0.9_recovered/analysis/'+f+'.csv')
for f in ['REPORT.md','RESUME.md','tools/select_materials.py']+['protocol/'+g+'.md' for g in ('CONTEXT','EXPERIMENT','HOLDOUT_METHOD_v3','READING_CONTRACT','READER_ENTRY','FUSION_CONTRACT')]:full.add(A+f)
for f in ['REPORT.md','TECHNICAL_STATUS.md','WORK_A_ACCEPTANCE.md','A_M_REQUESTS.md','reporting/README.md','semantic/README.md','semantic/scan.py']:full.add(B+f)
target={
 'research/A/v5_p2/runtime/runner.py':'add_source 和导入分支，来源 meta 字符串风险与冻结库实况分开',
 'research/synthesis/20261211_full_report.md':'主文 1–265 及对应处置台账。附录未按原排版逐字重读',
 'research/synthesis/history_disposition.jsonl':'101条教训及处置状态。程序读全部字段',
 'research/knowledge_transfer/03_101项历史具体教训.md':'开头示例、典型项、撤销记录与全台账对照',
 'research/knowledge_transfer/04_历史复盘原文选录.md':'按 R 号及主题检索，重点 11708–11745、12260–12270、15727–15753。未逐行重读全部历史对话',
 'research/A/round03_report.md':'跨文错合及同人反转、资格、放弃等，特别是第三节',
 'data/sources/articles.jsonl':'程序全量。重点回读五篇双条件命中文、B840、19D，其他含 6EE、9997、2515、DC467、C8 等原文片段，定位见 diagnostic.json',
 'data/current/current_fusion.sqlite':'只读，事实、证据、人物、申请宽表、来源元数据及语义别名诊断，见 diagnostic.py',
 'research/A/v5_p2/state/knowledge.sqlite':'只读，来源 meta 与历史查验',
 A+'protocol/materials.json':'所有72篇标题、分层、分组及历史排除数',
 B+'semantic/candidate_index.csv':'逐正文复核词式标志。评论全量解析，未人工逐句复核',
 B+'semantic/joint_coverage.csv':'P_self 和 P_self_in_entry_groups 科研与论文同组、同阶段词、同对象',
 B+'semantic/family_links.csv':'字段名及候选映射',
}
for f in ['entry/initial/matrix.csv','final_joint/results/matrix.csv','joint_followup/options/results/paths.csv','joint_followup/options/results/evidence.csv','joint_followup/structure/development/anchors.csv','joint_followup/structure/development/ledger.csv','joint_followup/structure/transfer/results/anchors.csv','joint_followup/structure/transfer/results/ledger.csv']:
    if (R/(B+f)).is_file():target[B+f]='按正文号码检索已用路径或变量片段'
for f in ['063','076','089','092','095','096']:target['prompts/history/design/R'+f+'.md']='对应用户批评及设计建议的重点段落'
for p in R.glob('prompts/history/assistant/*.md'):
    k=str(p.relative_to(R))
    if k not in full:target[k]='首段开头及主题词定位'
rows=[]
for p in sorted(R.rglob('*')):
    if not p.is_file():continue
    key=str(p.relative_to(R))
    old=not key.startswith((A,B))
    if not old and key not in full|set(target):continue
    obj={'path':key,'scope':'outside_current_A_B' if old else 'current_comparator','review':'full' if key in full else ('targeted' if key in target else 'programmatic')}
    if key in target:obj['human_or_diagnostic_focus']=target[key]
    x=p.read_bytes();obj['bytes']=len(x);obj['sha256']=hashlib.sha256(x).hexdigest()
    if p.suffix=='.sqlite':
        conn=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
        obj['tables']={name:conn.execute('select count(*) from "'+name.replace('"','""')+'"').fetchone()[0] for (name,) in conn.execute("select name from sqlite_master where type='table'")}
        obj['quick_check']=conn.execute('pragma quick_check').fetchone()[0];conn.close()
    else:
        s=x.decode('utf-8-sig')
        obj['lines']=len(s.split('\n'))
        if p.suffix=='.csv':
            with p.open('r',encoding='utf-8-sig',newline='') as z:
                reader=csv.reader(z);cols=next(reader,[]);obj['columns']=len(cols);cnt=collections.Counter(len(row) for row in reader);obj['rows']=sum(cnt.values());obj['widths']=dict(cnt)
        elif p.suffix=='.json':
            v=json.loads(s);obj['root_type']=type(v).__name__;obj['items']=len(v) if hasattr(v,'__len__') else 1
        elif p.suffix=='.jsonl':
            v=[json.loads(line) for line in s.split('\n') if line.strip()];obj['rows']=len(v);obj['types']=dict(collections.Counter(type(row).__name__ for row in v))
        elif p.suffix=='.py':
            tree=ast.parse(s);obj['function_count']=sum(isinstance(v,(ast.FunctionDef,ast.AsyncFunctionDef)) for v in ast.walk(tree))
        else:
            obj['headings']=len(re.findall('^#+ ',s,re.M));obj['terms']=dict(collections.Counter(re.findall('科研|招生|申请|联合|推断|回读|对照|候补|校内|因子|学习|证据|反例',s)))
    rows.append(obj)
assert not (full|set(target))-{v['path'] for v in rows},(full|set(target))-{v['path'] for v in rows}
doc=next(R.glob('research/knowledge_transfer/03*')).read_text()
hist=[json.loads(x) for x in (R/'research/synthesis/history_disposition.jsonl').read_text().split('\n') if x.strip()]
histids=re.findall(r'^## (H\d{3})',doc,re.M)
assert histids==[r['ledger_id'] for r in hist] and len(hist)==101
ret={'scope':'研究包 repository 相对路径。覆盖本席分工，排除现轮两个目录后全量扫描，现轮只列用于对照的文件，其他席独立审 A/B。另全文读 REVIEW_CONTEXT.md。','methods':{'full':'本席阅读整篇或表格内容，分段输出，非逐项重做','targeted':'程序扫描加人工对焦段落、字段或案例，见 human_or_diagnostic_focus','programmatic':'仅程序核读，未宣称人工逐字。全部文件算SHA，JSON与JSONL逐项解析，CSV逐行解析查宽度，Python AST 解析，文本逐份读取并统计标题、主题词，SQLite只读逐表行数和quick_check。'},'history':{'ids_order_match':True,'statuses':dict(collections.Counter(v['current_disposition_status'] for v in hist))},'scopes':{scope:dict(collections.Counter(r['review'] for r in rows if r['scope']==scope)) for scope in ['outside_current_A_B','current_comparator']},'files':rows}
(OUT/'coverage.json').write_text(json.dumps(ret,ensure_ascii=False,indent=2)+'\n')
print(ret['scopes'],ret['history'])
