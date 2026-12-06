"""Build a self-contained research viewer from actual, verified native outputs.

This is a presentation projection. It performs no new semantic analysis and never
fills missing research results. All source offsets are Unicode code-point offsets.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from integrations.workbench.io import read_jsonl

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "integrations"
RUN = BASE / "experiments/pilot-v3"
QUESTION_NAMES = {
    "english_and_stages": "英语条件与申请阶段",
    "eligibility_events_and_profile": "资格、经历与个人可比性",
    "exams_skills_and_career": "具体考核、能力与就业观点",
    "conflicting_community_evidence": "社区分歧与证据边界",
}
TOOL_ROLES = [
    ["DocETL", "全文语义阅读、跨文综合、人物与事件", "真实 DSLRunner / MapOperation / ReduceOperation；74单元阅读、4组综合、5人物案例", "每个新任务由当前Work作答；未运行外部模型或优化训练"],
    ["LangExtract", "逐字证据与原文坐标", "原生 extract + UnicodeTokenizer + resolver；59条精确抽取；长文8块覆盖核对", "分块检查不等于对该长文又做了一遍完整抽取"],
    ["Content Analysis Plugin", "冻结码本、独立双编码", "实读原生skill；9类多标签、12单元两份独立编码；原生validator通过", "标签一致不是准确率；码本尚无人工金标准校准"],
    ["AICoE", "开放编码、归并与主题解释", "原生pipeline.run五阶段；6单元、22次Work任务、10个精确摘录、2个主题", "QDPX原生导出高亮整个单元；10处精确坐标另存结果"],
    ["LLMCode", "短评论开放编码", "原生coding.code_texts及string_to_codes；13评论、17个逐字代码", "真实开发例句；未运行嵌入聚类、训练或桌面界面"],
    ["SocialSciKit", "一致性、分歧、共识与研究工程", "原生ICRCalculator、ConsensusCoder、Exporter、project_io；两票共识、共现与工程回读", "保留摘录与复核分歧；同一模型环境两位编码者一致不能替代外部核验"],
]
CASES = [
    {"id": "XH-9552E700E0", "title": "“零科研”标题怎样被拆开核对", "body": "作者自述211测控、前3%、四六级603/529，并写到两个课题和没有论文。应分别记录研究经历与论文产出。5月中科大、清华未入营，与后来北大录取邮件属于不同阶段。评论者另述北大面试“滑铁卢”、清华93.4，不能把其经历或成绩并到帖主身上。", "lesson": "对用户有用的是背景、研究、产出、项目与阶段的可比维度；无法由这个非数学个案推算自己的录取概率。"},
    {"id": "XH-319B724CE5", "title": "“第一也失败”究竟在哪一步", "body": "材料说学妹前五学期成绩第一，合并第六学期及加分后拿不到本校保研名额。最终综合排名未给出。文中的政策变化、名额缩减、面试失常是设问，不能变成这个人的确证原因。文末的教辅推广另作标注。", "lesson": "校内推免资格、目标学校入营及录取是不同事件；此例不能登记为“专业第一被目标院校拒绝”。"},
    {"id": "XH-2999859817", "title": "补录入营后主动放弃", "body": "标题是南方科技大学数学系第二批补录入营。作者称已有自己认为更好的offer，且食宿自理，随后主动弃营。另一项目、年份和学位未知。评论里的“没收到邮件”是另一人的疑问。", "lesson": "主动选择与学校拒录必须分开；“第二批补录”也不能改写成第二期夏令营。"},
    {"id": "ZH-2515DC369B", "title": "长文前后结果变化不能被摘要抹掉", "body": "这位信息与计算科学第一、六级550+、建模国二且有两段CV科研的作者，经历多所院校和多个阶段。中大前文是高位候补，末段又称已较早拿到offer；武大早段不清“铁offer”、未继续关注，尾段又列入其他拿到的offer。两种叙述均保留，正式转正时间与凭据仍未知。", "lesson": "这是与用户部分背景相近的参照；科研方向、英语、竞赛等级和最终选择仍有差异。不能把25条结构化过程摘录当作长文全部经历的穷尽清单。"},
    {"id": "ZH-960C1AA1E9", "title": "长篇考核回忆保留先决条件", "body": "24,786字符材料由第三人整理两位学长回忆，同时补充知识讲解。实验室offer后仍须学院优营，视频及导师双选也有先决条件。采集文本缺失部分数学符号，不能据此恢复不存在的完整试题。全文阅读与8块原生分段覆盖分别记录。", "lesson": "具体题型可组织为备考线索；回忆、整理者补充和校方正式规则需要区分。"},
    {"id": "WE-BDCBE43DAA", "title": "没有原图时，评论只能证明评论者说了什么", "body": "微博正文仅留下“分享图片”。20条评论中有对设备、时序、拼接的质疑，也有假设与攻击性表述。图片未取得，无法由这些评论确认处分、资格丢失或导师拒收。", "lesson": "把缺失与分歧保存为待核线索，避免把传言经过结构化后变成既定事实。"},
]


def read(path: Path):
    return json.loads(path.read_text(encoding="utf-8"))


def rows(path: Path):
    return list(read_jsonl(path))


def build_data():
    state = read(RUN / "run.json")
    required_stages = {"docetl", "langextract", "llmcode", "aicoe", "content-analysis", "socialscikit", "synthesis", "cases"}
    stages = state.get("stages", {})
    if (state.get("status") != "complete" or not isinstance(stages, dict)
            or set(stages) != required_stages or any(s.get("status") != "complete" for s in stages.values())):
        raise ValueError("Cannot publish a report while native stages are incomplete")
    units = rows(BASE / "corpus/pilot/units.jsonl")
    held_units = rows(BASE / "corpus/heldout/units.jsonl")
    evidence = rows(RUN / "evidence.jsonl")
    held_evidence = rows(BASE / "experiments/heldout-v1/docetl/results.jsonl") + rows(BASE / "experiments/heldout-v1/langextract/results.jsonl")
    by_id = {r["evidence_id"]: r for r in evidence}
    sources = {u["document_id"]: u for u in units + held_units}
    for row in evidence + held_evidence:
        if row.get("evidence_span"):
            raw = sources[row["document_id"]]["text"]
            start, end = row.get("char_start"), row.get("char_end")
            if type(start) is not int or type(end) is not int or not (0 <= start < end <= len(raw)):
                raise ValueError("Invalid evidence bounds: " + row["evidence_id"])
            if raw[start:end] != row["evidence_span"]:
                raise ValueError("Evidence differs from source: " + row["evidence_id"])
    findings = rows(RUN / "synthesis/findings.jsonl")
    expected_questions = {q["question_id"]: q["question"] for q in read(BASE / "workbench/study.json")["questions"]}
    actual_questions = {q["question_id"]: q["question"] for q in findings}
    if actual_questions != expected_questions:
        raise ValueError("Synthesis does not match the current research questions")
    referenced = set()
    for group in findings:
        for key in ("findings", "contradictions", "limitations", "next_checks"):
            for claim in group[key]:
                if not claim["evidence_ids"] or not all(i in by_id for i in claim["evidence_ids"]):
                    raise ValueError("Synthesis references absent evidence")
                referenced.update(claim["evidence_ids"])
    for row in rows(RUN / "cases/events.jsonl") + rows(RUN / "cases/attributes.jsonl"):
        if not all(i in by_id for i in row["evidence_ids"]):
            raise ValueError("Case references absent evidence")
    views = {r["document_id"]: r["view"] for r in rows(RUN / "readable-views.jsonl")}
    native = {r["document_id"]: r for r in rows(RUN / "docetl/native.jsonl")}
    verification = []
    for name in ("round2", "round3"):
        path = BASE / "experiments/verification" / (name + ".json")
        if path.exists():
            verification.append({"round": name, "report": read(path)})
    data = {
        "title": "数学保研语料研究系统 · 真实试运行", "date": "2026-12-06",
        "inventory": read(BASE / "corpus/inventory.json"),
        "coverage": read(RUN / "coverage.json"), "units": units, "heldout_units": held_units,
        "evidence": evidence, "heldout_evidence": held_evidence, "views": views,
        "native": native, "findings": findings, "question_names": QUESTION_NAMES,
        "people": rows(RUN / "cases/people.jsonl"),
        "attributes": rows(RUN / "cases/attributes.jsonl"),
        "events": rows(RUN / "cases/events.jsonl"),
        "cases": CASES, "tool_roles": TOOL_ROLES, "verification": verification,
        "ci": read(BASE / "experiments/verification/ci-candidate.json") if (BASE / "experiments/verification/ci-candidate.json").exists() else None,
        "claim_reference_count": len(referenced),
        "claim_source_count": len({by_id[i]["document_id"] for i in referenced}),
        "hashes": {str(p.relative_to(BASE)): hashlib.sha256(p.read_bytes()).hexdigest() for p in (
            BASE / "corpus/pilot/units.jsonl", BASE / "corpus/heldout/units.jsonl",
            RUN / "evidence.jsonl", RUN / "synthesis/findings.jsonl", RUN / "cases/events.jsonl")},
    }
    return data


HTML = r'''<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>数学保研 · 真实语料研究试运行</title>
<style>
:root{--ink:#153f41;--muted:#5e7372;--paper:#f6f3eb;--white:#fffefa;--line:#d7dfd7;--accent:#ba5a35;--pale:#e9f1e9;--gold:#f5dfad}*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;color:var(--ink);background:var(--paper);font:16px/1.8 -apple-system,BlinkMacSystemFont,"Noto Sans CJK SC","Microsoft YaHei",sans-serif}a{color:#146f70;text-underline-offset:3px}button,select,input{font:inherit}button,select{background:var(--white);border:1px solid var(--line);color:var(--ink);border-radius:7px;padding:7px 12px}button{cursor:pointer}button:hover,button:focus-visible{border-color:var(--accent);background:#fff2dd}button:focus-visible,a:focus-visible,select:focus-visible,input:focus-visible{outline:3px solid var(--gold);outline-offset:3px}button.active{background:var(--ink);color:white}.shell{max-width:1220px;margin:auto;padding:0 30px}header{padding:42px 0 30px;border-bottom:1px solid var(--line)}.eyebrow{font-size:12px;letter-spacing:2px;font-weight:700;color:var(--accent)}h1{font-size:clamp(32px,5vw,55px);line-height:1.25;font-weight:680;letter-spacing:-1px;margin:18px 0}h2{font-size:28px;line-height:1.4;margin:0 0 14px}h3{font-size:20px;margin:0 0 12px}p{margin:8px 0 16px}.lede{max-width:840px;font-size:19px;color:var(--muted)}nav{position:sticky;top:0;z-index:4;display:flex;gap:20px;flex-wrap:wrap;background:rgba(246,243,235,.97);border-bottom:1px solid var(--line);padding:14px 0}nav a{font-size:14px;font-weight:600}section{padding:44px 0;border-bottom:1px solid var(--line);scroll-margin-top:65px}.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}.card{background:var(--white);border:1px solid var(--line);border-radius:12px;padding:22px}[data-wide="true"]{grid-column:span 2}.metric strong{display:block;font-size:34px;line-height:1.2;margin-bottom:8px}.metric small{display:block;font-size:13px;color:var(--muted)}.note{background:var(--pale);border-left:3px solid #6d8d79;padding:14px 18px;margin:20px 0}.warm{background:#fbedd8;border-left-color:var(--accent)}.muted{color:var(--muted);font-size:14px}.controls{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:14px 0}.controls label{font-size:14px}.controls select{max-width:100%}.wide{flex:1;min-width:220px}input{border:1px solid var(--line);border-radius:7px;padding:7px 10px;background:var(--white);min-width:200px}.tablewrap{overflow:auto}table{width:100%;border-collapse:collapse;font-size:14px;margin:10px 0}th,td{text-align:left;vertical-align:top;padding:12px 14px;border-bottom:1px solid var(--line)}th{background:var(--pale);font-weight:600}td:first-child{font-weight:550}pre.source{font-family:inherit;font-size:15px;line-height:1.85;white-space:pre-wrap;overflow-wrap:anywhere;margin:0;max-height:440px;overflow:auto;padding:16px;background:#f9f8f3;border:1px solid var(--line);border-radius:7px}.source-pair{display:grid;grid-template-columns:1fr 1fr;gap:18px}.tag{display:inline-block;background:var(--pale);border-radius:20px;padding:2px 11px;margin:2px 5px 2px 0;font-size:12px}.pill{max-width:100%;overflow-wrap:anywhere;white-space:normal;font-size:12px;padding:3px 9px;margin:3px 5px 3px 0;border-radius:20px}.evidence-card{border-top:1px solid var(--line);padding:16px 0}.evidence-card p{margin:6px 0}blockquote{margin:9px 0;padding:8px 16px;border-left:2px solid #baccc3;background:#f3f5ee;font-size:15px;white-space:pre-wrap;overflow-wrap:anywhere}.finding{padding:16px 0;border-bottom:1px dashed var(--line)}.finding p{margin:0 0 8px}.tagline{font-size:13px;color:var(--muted)}details{margin:12px 0}summary{cursor:pointer;font-weight:600}.case-card button{margin-top:8px}.bar-row{display:grid;grid-template-columns:76px 1fr 95px;align-items:center;gap:12px;margin:15px 0;font-size:14px}.bar{height:22px;border-radius:3px;background:#e6ddd0;display:flex;overflow:hidden}.bar .unique{background:#6c9181}.legend{display:flex;gap:20px;font-size:13px}.swatch{display:inline-block;width:12px;height:12px;margin-right:6px}.list{padding-left:23px}.list li{padding:5px 0}.result-unknown{color:var(--accent)}dialog{max-width:820px;width:calc(100% - 30px);border:1px solid var(--line);border-radius:14px;padding:25px;background:var(--white);color:var(--ink);max-height:85vh;overflow:auto}dialog::backdrop{background:#193c3d80}dialog h3{overflow-wrap:anywhere}mark{background:var(--gold);color:inherit}footer{padding:32px 0 50px;color:var(--muted);font-size:13px}.hashes{font-family:monospace;font-size:11px;overflow-wrap:anywhere}.hidden{display:none}.smallcaps{font-size:12px;color:var(--accent);letter-spacing:1px}#evidenceList{max-height:800px;overflow:auto}#evidenceList:focus{outline:2px solid var(--gold)}.empty{padding:25px;border:1px dashed var(--line);color:var(--muted)}@media(max-width:800px){.shell{padding:0 18px}[data-wide="true"]{grid-column:auto}.grid{grid-template-columns:1fr}.source-pair{grid-template-columns:1fr}nav{gap:12px}nav a{font-size:12px}.controls{align-items:stretch}h2{font-size:24px}th,td{padding:10px}.bar-row{grid-template-columns:60px 1fr 85px}.metric strong{font-size:30px}}@media print{nav,.controls,button{display:none}section{break-inside:avoid}.source-pair{grid-template-columns:1fr}pre.source,#evidenceList{max-height:none}body{background:white}.shell{max-width:none;padding:0}.grid{grid-template-columns:repeat(2,1fr)}}@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
</style></head><body><div class="shell">
<header><div class="eyebrow">CO WORK · 研究系统验收记录 · 2026.12.06</div><h1>从原文到证据，再到判断</h1><p class="lede">数学保研语料研究系统的真实试运行。逐条打开文章和评论，查看清洗、分类、证据定位、申请事件，以及跨材料推理的依据。</p><div class="tagline">第二阶段：建设与验证　／　开发试点与独立验收分开　／　所有研究判断来自当前 Work 的实际阅读</div></header>
<nav aria-label="报告目录"><a href="#overview">材料与覆盖</a><a href="#cases">真实案例</a><a href="#reader">原文与分析</a><a href="#events">人物与过程</a><a href="#findings">跨文推理</a><a href="#tools">六项目协同</a><a href="#quality">纠错与复现</a></nav>
<section id="overview"><div class="smallcaps">01 · 范围先说清楚</div><h2>已经阅读什么，尚未处理什么</h2><div class="grid" id="metrics"></div><p class="note">本页展示建设期试验，不作总体录取率或学校排名推断。评论采集行、独立评论、文章、人物、申请事件和工具证据行分别计数。全量逐篇研究属于下一阶段。</p><div class="grid"><div class="card" data-wide="true"><h3>评论采集行与独立评论</h3><div class="legend"><span><i class="swatch" style="background:#6c9181"></i>独立评论ID</span><span><i class="swatch" style="background:#e6ddd0"></i>重复采集行</span></div><div id="platformBars"></div><p class="muted">条长表示原始采集行数。空正文仍保留；独立ID不等于独立申请者。406篇文章有已采集评论，并不表示其他文章在平台没有评论。</p></div><div class="card"><h3>原文完整性</h3><p>2,234篇正文与原始JSON逐篇一致。8篇文章正文为空；独立评论中20条为空。</p><p>评论均能接回母文。没有足够的回复父ID，不能把相邻评论虚构成相互回复。</p><p class="muted">曾将U+2028误当记录换行的问题已修正；原文与可读视图分开保存。</p></div></div></section>
<section id="cases"><div class="smallcaps">02 · 研究能力的具体表现</div><h2>六个真实阅读案例</h2><p>这些结论描述材料怎样叙述经历，均未被自动升级为校方已核实事实。点击案例，可查看完整原文、母文上下文和逐字证据。</p><div class="grid" id="caseCards"></div></section>
<section id="reader"><div class="smallcaps">03 · 可回到原文的判断</div><h2>文章、评论与证据浏览</h2><div class="controls"><label for="corpusSelect">材料组</label><select id="corpusSelect"><option value="pilot">开发试点 · 13篇文章 / 61条评论</option><option value="heldout">独立验收 · 3篇文章 / 10条评论</option></select><label for="kindSelect">类型</label><select id="kindSelect"><option value="all">全部</option><option value="article">文章</option><option value="comment">评论</option></select></div><div class="controls"><label for="docSelect">选择来源</label><select id="docSelect" class="wide"></select></div><div id="docHeader"></div><div id="docAnalysis" class="note"></div><div class="source-pair"><div><h3>保留原文</h3><pre id="rawText" class="source" tabindex="0"></pre></div><div><h3>可读视图</h3><pre id="viewText" class="source" tabindex="0"></pre></div></div><div id="cleaningNotes"></div><div id="parentContext"></div><div class="controls"><label for="toolSelect">工具</label><select id="toolSelect"><option value="all">全部工具</option></select><label for="searchEvidence">检索本条材料结果</label><input id="searchEvidence" type="search" placeholder="标签、观点或原文摘录"></div><p class="muted" id="evidenceCount"></p><div id="evidenceList" tabindex="0"></div></section>
<section id="events"><div class="smallcaps">04 · 不把一生经历压成一个结果</div><h2>5个来源内人物，34条申请过程摘录</h2><p>人物仅在同一来源内识别，跨平台身份尚未合并。未说明的学校、学位、时间留空；表中所有属性和事件都能返回具体证据。34条是所选过程摘录，不是长文全部活动与获奖的穷尽清单。</p><div class="controls"><label for="personSelect">选择人物</label><select id="personSelect" class="wide"></select></div><div id="personNotes"></div><div id="personAttributes"></div><div class="tablewrap"><table><thead><tr><th>时间与阶段</th><th>学校 / 项目</th><th>原文中的结果</th><th>状态与边界</th><th>证据</th></tr></thead><tbody id="eventRows"></tbody></table></div></section>
<section id="findings"><div class="smallcaps">05 · 真实 DocETL 跨工具综合</div><h2>多篇材料放在一起，能够判断什么</h2><p>每条发现、分歧和局限均有证据入口。486个分组输入位置包含跨问题重复引用，不能当作486份独立证据。综合结果实际引用<span id="refCount"></span>个证据ID、<span id="refSources"></span>个来源单元。</p><div class="controls"><label for="questionSelect">研究问题</label><select id="questionSelect" class="wide"></select></div><div id="questionText" class="note"></div><div id="findingList"></div></section>
<section id="tools"><div class="smallcaps">06 · 实际执行的开源能力</div><h2>六个项目怎样接起来</h2><p>原始资料经完整性核对与评论关联，进入DocETL全文阅读；LangExtract定位原文，LLMCode与AICoE进行开放编码，Content Analysis Plugin组织独立定性编码，SocialSciKit计算一致性并保留分歧。统一证据重新进入DocETL完成跨文综合与人物事件抽取。</p><p class="note">模型任务由原生代码产生，当前Work GPT与subagent真实作答，再回到原生流程。记录含原始请求、回答、输入摘要、上游提交、实际加载模块和产物摘要。重新执行保存的回答是重放，不算新语义分析。</p><div class="tablewrap"><table><thead><tr><th>项目</th><th>研究角色</th><th>实际调用与产物</th><th>能力边界</th></tr></thead><tbody id="toolRows"></tbody></table></div></section>
<section id="quality"><div class="smallcaps">07 · 复核推动的方法修正</div><h2>通过发现错误来检验系统</h2><ul class="list"><li><strong>长文尾段遗漏：</strong>初读只保留中大高位候补、武大结果含糊，独立全文复核找到末段offer自述；已重新生成语义版本并保留前后状态。</li><li><strong>细节改变含义：</strong>“第二批补录”不能变成第二期夏令营，“滑铁卢”不能确定最终录取结果，“拿不到校内名额”不能变成资格被撤销。</li><li><strong>先决条件与适用范围：</strong>恢复院系优营后导师双选，以及就业观点中的一线城市、大厂算法岗等限定；不把评论意见写成学校规则。</li><li><strong>证据校验：</strong>显式拒绝超出原文的字符位置、错误来源、投影篡改、未解决模型任务和引用链断裂。验证过程只读，不会掩盖错误。</li></ul><div class="grid"><div class="card"><h3>双编码没有“100%准确”结论</h3><p>12单元的代码集合一致，Jaccard与平均Kappa均为1；但24对代码中，12对摘录范围不同，5对复核标志不同，合并有13对存在至少一种分歧。</p><p class="muted">两位模型编码者不是人类金标准。首次独立编码与来源修正后的复核重绑分别记录。</p></div><div class="card"><h3>独立验收材料</h3><p>全新上下文先读3篇文章、10条评论，再与工具输出比较。DocETL得到44条逐字信号及3条空记录处置；LangExtract在其中1篇文章、2条评论上得到15条精确匹配。</p><p class="muted">这批验收只执行两项对应原生能力，未宣称六工具都在该批上运行。</p></div><div class="card"><h3>新环境复现</h3><p>固定提交、六个上游版本、Python 3.12和纯净依赖锁；独立Git对象、独立venv、空缓存、禁网络进程复跑。</p><p class="muted">本机隔离检出不等于新云主机。验收报告显示具体环境、命令、摘要和检查结果。</p><div id="verificationLinks"></div><div id="ciResult"></div></div></div><div class="note warm"><strong>进入全量阶段的用法：</strong>沿用完整原文、母文关联、待答请求和证据复核；新材料必须由Work逐条阅读。码本根据材料演进，新的例句与验收样本保持隔离。学校当年规则、真实报到与长期培养质量仍需要独立来源。</div><details><summary>复现入口与数据摘要</summary><pre class="source">python3 /path/to/work.py --repo /path/to/co-work-anl open --branch college-analyses --token-file /仓库外/token.txt --full
cd /path/to/co-work-anl
cat AGENTS.md
git submodule update --init --recursive
python3 -m integrations.native.bootstrap --venv .venv
.venv/bin/python -m integrations.workbench.offline run --run-dir integrations/experiments/replay-local --answers-from integrations/experiments/pilot-v3/exchange
.venv/bin/python -m integrations.workbench.offline verify --run-dir integrations/experiments/replay-local</pre><p>新的模型任务以退出码75暂停，由当前Work读取并回答原始请求后继续。完整交接见同分支 <a href="../method/next_stage_handoff.md">next_stage_handoff.md</a>。</p><div id="hashes" class="hashes"></div></details></section>
<footer>此页由已保存的真实结果生成，可离线使用。原文、证据与结果属于当前试点；后续全量分析、最终择校结论与公开网站均属后续阶段。<br>分支 <a href="https://github.com/SOMEBODYJUN/co-work-anl/tree/college-analyses">college-analyses</a> · <a href="research-pilot.md">文字研究报告</a></footer>
</div><dialog id="evidenceDialog" aria-labelledby="dialogTitle"><button id="closeDialog" style="float:right" aria-label="关闭证据窗口">关闭 ×</button><h3 id="dialogTitle"></h3><p id="dialogMeta" class="muted"></p><p id="dialogClaim"></p><blockquote id="dialogQuote"></blockquote><h3>原文上下文</h3><pre id="dialogContext" class="source"></pre><p id="dialogNote" class="muted"></p><button id="goSource">打开完整来源</button></dialog>
<script type="application/json" id="researchData">__DATA__</script>
<script>
"use strict";
const D=JSON.parse(document.getElementById('researchData').textContent);
const $=s=>document.getElementById(s), el=(tag,text,cls)=>{const x=document.createElement(tag);if(text!==undefined)x.textContent=text;if(cls)x.className=cls;return x;};
const platform={zhihu:'知乎',xhs:'小红书',tieba:'贴吧',weibo:'微博'};
const E=new Map([...D.evidence,...D.heldout_evidence].map(r=>[r.evidence_id,r]));
const U=new Map([...D.units,...D.heldout_units].map(r=>[r.document_id,r]));
const phase={unspecified:'阶段未明',internal_qualification:'校内资格',internal_eligibility:'校内资格',summer_camp:'夏令营',pre_recommendation:'预推免',interview:'面试',final_choice:'最终选择',camp_assessment:'营内考核',camp_entry:'入营',department_assessment:'院系考核',mentor_contact:'导师联系',mentor_offer:'导师接收',pre_admission:'预推免 / 预录取相关环节',waitlist:'候补',withdrawal:'主动退出'};
const result={offer_reported:'自述获得offer',oral_offer:'口头offer',preliminary_offer:'预录取',waiting_list:'候补',waitlist_converted:'候补转正自述',withdrew:'主动退出',final_choice:'最终自选',internal_qualification_not_obtained:'未获得校内资格',not_entered:'未入营',unknown:'结果未知',entered:'进入该申请环节',not_admitted:'未获录取',no_offer:'未获offer',excellent_camper:'优营',certificate_awarded:'获得证书',no_assessment:'未开展考核',reply_received:'收到回复'};
const field={rank:'排名',cet6:'六级',cet4:'四级',gpa:'GPA',school:'本科学校',major:'本科专业',research:'科研经历',publication:'论文',competition:'竞赛',school_tier:'学校层次',other:'其他背景',preferences:'个人偏好',rank_percent:'排名百分位',research_experience:'科研经历',university:'本科学校'};
let currentDialog=null;
function chips(target,ids){for(const id of ids){const r=E.get(id);const suffix=id.split(':').slice(-1)[0];const short=suffix.length>12?suffix.slice(0,12)+'…':suffix;const b=el('button',(r?r.tool:'证据')+' · '+short,'pill');b.title=id;b.onclick=()=>showEvidence(id);target.append(b);}}
function showEvidence(id){const r=E.get(id);if(!r)return;currentDialog=r;const u=U.get(r.document_id);$('dialogTitle').textContent=r.label||'证据';$('dialogMeta').textContent=r.document_id+' · '+r.tool+(r.evidence_span?' · 原文区间 ['+r.char_start+', '+r.char_end+')':' · 处置记录，无逐字引文坐标');$('dialogClaim').textContent=claim(r);$('dialogQuote').textContent=r.evidence_span||'无逐字摘录：仅记录处置。';const box=$('dialogContext');box.replaceChildren();if(r.evidence_span){const chars=Array.from(u.text),a=Math.max(0,r.char_start-140),b=Math.min(chars.length,r.char_end+140);box.append(document.createTextNode((a?'…':'')+chars.slice(a,r.char_start).join('')),el('mark',chars.slice(r.char_start,r.char_end).join('')),document.createTextNode(chars.slice(r.char_end,b).join('')+(b<chars.length?'…':'')));}else{box.textContent=u.text||'（原始正文为空）';}$('dialogNote').textContent=r.evidence_span?'坐标按Unicode字符计算，末端不包含。精确匹配仅证明引文来自该原文，不证明作者所说事实为真。':'本条记录说明空文、无独立主张或其他阅读处置，没有逐字证据跨度。不得当作一条事实引文。';$('evidenceDialog').showModal();}
function claim(r){const v=r.value;if(typeof v==='string')return v;if(v?.coder_evidence)return Object.entries(v.coder_evidence).map(([k,x])=>k+'：'+x.note+(x.review?'（需复核：'+x.review+'）':'')).join('；');return v?.claim||v?.attributes?.meaning||v?.interpretation||v?.description||v?.code_description||v?.note||v?.code||v?.disposition||(r.tool==='aicoe'?'开放编码：'+r.label+'。下方保留原文逐字摘录。':JSON.stringify(v));}
function sourceLabel(u){return (u.record_type==='comment'?'评论 · ':'文章 · ')+(platform[u.source?.platform]||'')+' · '+u.document_id+' · '+(u.source?.title||u.text.slice(0,45)||'空正文');}
function showSource(id){const u=U.get(id);if(!u)return;$('corpusSelect').value=D.units.some(x=>x.document_id===id)?'pilot':'heldout';$('kindSelect').value='all';$('toolSelect').value='all';$('searchEvidence').value='';populateSources(id);$('reader').scrollIntoView();}
function populateSources(preferred){const pool=$('corpusSelect').value==='pilot'?D.units:D.heldout_units;const chosen=pool.filter(u=>$('kindSelect').value==='all'||u.record_type===$('kindSelect').value);const s=$('docSelect');s.replaceChildren();for(const u of chosen){const o=el('option',sourceLabel(u));o.value=u.document_id;s.append(o);}if(chosen.some(u=>u.document_id===preferred))s.value=preferred;renderSource();}
function renderSource(){const u=U.get($('docSelect').value);if(!u)return;const h=$('docHeader');h.replaceChildren(el('h3',u.source?.title||u.document_id));const tags=el('p');for(const t of [u.document_id,u.record_type==='comment'?'独立评论':'文章',platform[u.source?.platform]||'',Array.from(u.text).length+'字符'])if(t)tags.append(el('span',t,'tag'));h.append(tags);if(u.source?.url){try{const url=new URL(u.source.url);if(['http:','https:'].includes(url.protocol)){for(const k of [...url.searchParams.keys()])if(/token|auth|session/i.test(k))url.searchParams.delete(k);const a=el('a','查看采集记录中的原始网址');a.href=url.toString();a.target='_blank';a.rel='noopener noreferrer';h.append(a);}}catch{}}
const n=D.native[u.document_id];const topic=$('docAnalysis');topic.replaceChildren();if(n){for(const t of n.topics)topic.append(el('span',t,'tag'));topic.append(el('p',n.disposition));}else{const rr=D.heldout_evidence.filter(r=>r.document_id===u.document_id&&r.tool==='docetl');const topics=[...new Set(rr.flatMap(r=>r.value?.topics||[]))];for(const t of topics)topic.append(el('span',t,'tag'));topic.append(el('p',rr[0]?.value?.disposition||'本条在独立验收中进行真实语义阅读；查看下方具体判断。'));}
$('rawText').textContent=u.text||'（原始正文为空）';const v=D.views[u.document_id];$('viewText').textContent=v?.text??(u.text||'（原始正文为空）');const c=$('cleaningNotes');c.replaceChildren();if(v){const d=el('details');d.append(el('summary','显示层清洗 '+v.edits.length+' 处 · 原文与证据坐标保持不变'));const list=el('ul',undefined,'list');for(const e of v.edits)list.append(el('li','['+e.raw_start+', '+e.raw_end+') '+JSON.stringify(e.original)+' → '+JSON.stringify(e.replacement)+' · '+e.reason));if(!v.edits.length)list.append(el('li','没有需要转换的传输字符。语义上的广告、提问或疑点保留为分析标注。'));d.append(list);c.append(d);}else c.append(el('p','独立验收显示保留原文；未另外生成可读视图转换。','muted'));
const parent=$('parentContext');parent.replaceChildren();if(u.parent_document_id){const p=U.get(u.parent_document_id);const d=el('details');d.append(el('summary','查看这条评论的完整母文上下文'));d.append(el('pre',p?.text||u.parent_text||'母文见原始单元记录。','source'));parent.append(d);}
renderEvidence();}
function renderEvidence(){const id=$('docSelect').value,tool=$('toolSelect').value,term=$('searchEvidence').value.toLocaleLowerCase();const rs=[...D.evidence,...D.heldout_evidence].filter(r=>r.document_id===id&&(tool==='all'||r.tool===tool)&&(!term||[r.label,claim(r),r.evidence_span].join(' ').toLocaleLowerCase().includes(term)));$('evidenceCount').textContent='当前 '+rs.length+' 条工具结果；同一句话由多工具抽取仍只是一份源证据。';const b=$('evidenceList');b.replaceChildren();for(const r of rs){const a=el('article',undefined,'evidence-card');a.append(el('span',r.tool+' · '+r.label,'tag'));a.append(el('p',claim(r)));if(r.evidence_span)a.append(el('blockquote',r.evidence_span));const note=el('div',undefined,'controls');note.append(el('span',r.status==='review'?'需复核 / 处置记录':'原文定位已通过','muted'));const x=el('button','查看原文位置','pill');x.onclick=()=>showEvidence(r.evidence_id);note.append(x);a.append(note);b.append(a);}if(!rs.length)b.append(el('p','当前筛选没有结果。','empty'));}
function renderPerson(){const id=$('personSelect').value,p=D.people.find(x=>x.person_id===id);const note=$('personNotes');note.replaceChildren(el('p',p.description));for(const n of p.limits)note.append(el('p',n,'muted'));const attrs=$('personAttributes');attrs.replaceChildren();const list=el('div',undefined,'card');for(const a of D.attributes.filter(x=>x.person_id===id)){const row=el('p',(field[a.field]||a.field)+'：'+a.value);chips(row,a.evidence_ids);list.append(row);}attrs.append(list);const b=$('eventRows');b.replaceChildren();for(const e of D.events.filter(x=>x.person_id===id)){const tr=el('tr');tr.append(el('td',(e.time_text||'时间未知')+' / '+(phase[e.phase]||e.phase)),el('td',(e.school||'学校未具名')+(e.program?' · '+e.program:'')+(e.degree?' · '+e.degree:'')),el('td',e.outcome_text));const s=el('td');s.append(el('span',result[e.result_type]||e.result_type,e.result_type==='unknown'?'result-unknown':'tag'));s.append(el('p',e.note,'muted'));tr.append(s);const t=el('td');chips(t,e.evidence_ids);tr.append(t);b.append(tr);}}
function renderFindings(){const g=D.findings.find(x=>x.question_id===$('questionSelect').value);$('questionText').textContent=g.question;const list=$('findingList');list.replaceChildren();for(const [k,title]of [['findings','材料支持的发现'],['contradictions','矛盾与不同口径'],['limitations','推断边界'],['next_checks','下一步需要核查的证据']]){list.append(el('h3',title));for(const f of g[k]){const row=el('div',undefined,'finding');row.append(el('p',f.text));const c=el('div');chips(c,f.evidence_ids);row.append(c);list.append(row);}}}
function init(){const metrics=[['2,234','文章完成原文与格式核对','全量语义分析尚未执行'],['6,254','独立评论ID','来自6,834行采集记录，20条空正文'],['13 + 61','开发试点：文章 + 评论','六工具协同；74单元全文语义阅读'],['3 + 10','独立验收：文章 + 评论','新上下文；包含真实空正文'],['390','开发试点工具结果行','378条含逐字证据，不等于独立事实数'],['5 / 26 / 34','来源内人物 / 属性 / 事件','所选案例结构化摘录，非全部经历穷尽']];for(const[v,l,s]of metrics){const c=el('div',undefined,'card metric');c.append(el('strong',v),el('div',l),el('small',s));$('metrics').append(c);}const max=Math.max(...Object.values(D.inventory.platforms).map(x=>x.csv_rows));for(const[k,p]of Object.entries(D.inventory.platforms)){const row=el('div',undefined,'bar-row');row.append(el('span',platform[k]));const holder=el('div'),bar=el('div',undefined,'bar');bar.style.width=(p.csv_rows/max*100)+'%';bar.title=p.unique_comment_ids+'个独立评论，'+p.exact_duplicate_rows+'行重复';const unique=el('div',undefined,'unique');unique.style.width=(p.unique_comment_ids/p.csv_rows*100)+'%';bar.append(unique);holder.append(bar);row.append(holder,el('span',p.unique_comment_ids+' / '+p.csv_rows));$('platformBars').append(row);}for(const c of D.cases){const card=el('article',undefined,'card case-card');card.append(el('h3',c.title),el('p',c.body),el('p',c.lesson,'muted'));const b=el('button','查看原文与分析 →');b.onclick=()=>showSource(c.id);card.append(b);$('caseCards').append(card);}for(const t of [...new Set([...D.evidence,...D.heldout_evidence].map(r=>r.tool))]){const o=el('option',t);o.value=t;$('toolSelect').append(o);}for(const p of D.people){const o=el('option',p.description);o.value=p.person_id;$('personSelect').append(o);}for(const g of D.findings){const o=el('option',D.question_names[g.question_id]);o.value=g.question_id;$('questionSelect').append(o);}for(const row of D.tool_roles){const tr=el('tr');for(const c of row)tr.append(el('td',c));$('toolRows').append(tr);}$('refCount').textContent=D.claim_reference_count;$('refSources').textContent=D.claim_source_count;const v=$('verificationLinks');if(D.verification.length){for(const r of D.verification){const a=el('a',r.round+' 独立运行记录');a.href='../experiments/verification/'+r.round+'.md';const p=el('p');p.append(a);v.append(p);}}else v.append(el('p','独立轮次报告尚未纳入当前页面快照。','muted'));if(D.ci){const c=$('ciResult');const a=el('a','GitHub新主机：'+(D.ci.conclusion==='success'?'实际通过':D.ci.status));a.href=D.ci.html_url;a.target='_blank';a.rel='noopener noreferrer';c.append(a,el('p','对应候选 '+D.ci.head_sha.slice(0,8)+'；含纯净安装、原档验证、测试与八阶段重放。','muted'));}for(const[k,h]of Object.entries(D.hashes))$('hashes').append(el('p',k+' · '+h));populateSources('XH-9552E700E0');renderPerson();renderFindings();}
$('corpusSelect').onchange=()=>populateSources();$('kindSelect').onchange=()=>populateSources();$('docSelect').onchange=renderSource;$('toolSelect').onchange=renderEvidence;$('searchEvidence').oninput=renderEvidence;$('personSelect').onchange=renderPerson;$('questionSelect').onchange=renderFindings;$('closeDialog').onclick=()=>$('evidenceDialog').close();$('goSource').onclick=()=>{$('evidenceDialog').close();showSource(currentDialog.document_id);};init();
</script></body></html>'''


def write_markdown(data, output):
    lines = ["# 数学保研语料研究系统：真实试运行与验收", "",
             "本轮完成第二阶段的系统建设与代表性真实语料试运行。六个开源项目均执行了其实际原生流程；当前Work GPT和三个并行subagent提供语义判断。完整材料、真实回答、证据和运行收据已保存。本报告展示建设与验证结果，全量语义处理留给下一阶段。", "",
             "[打开交互式原文与证据浏览页](research-pilot.html)。页面可以离线查看13篇开发文章、61条评论，以及另行保留的3篇验收文章和10条评论；点击每条证据可以回到原文位置。", "",
             "## 一、已经取得的材料和实际分析范围", "",
             "原始文章2,234篇，8篇正文为空。原始评论CSV有6,834行，核对平台原生ID后为6,254条独立评论；580行重复采集，20条独立评论为空。全部已取得评论均能关联母文，406篇文章带有已采集评论。没有回复父ID，不能重建多层回复关系。", "",
             "| 平台 | 文章 | 评论采集行 | 独立评论 | 重复行 | 空评论 |", "| --- | ---: | ---: | ---: | ---: | ---: |"]
    for k, p in data["inventory"]["platforms"].items():
        name = {"xhs": "小红书", "zhihu": "知乎", "tieba": "贴吧", "weibo": "微博"}[k]
        lines.append(f"| {name} | {data['inventory']['article_counts_by_platform'][k]} | {p['csv_rows']} | {p['unique_comment_ids']} | {p['exact_duplicate_rows']} | {p['empty_comment_bodies']} |")
    lines += ["", "上述是采集与完整性核对，不是全量语义研究。开发试点13篇文章、61条评论全部经过GPT阅读；独立验收另有3篇文章、10条评论。两组合计16篇文章、71条独立评论。独立验收含真实空记录，其处置也经过阅读。", "",
              "开发试点六工具合计390条结果、378条逐字证据；这些并非390个独立事实。四个研究问题吸收486个分组输入位置，存在跨问题重复引用。最终69项发现、分歧、局限和后查任务引用237个证据ID、48个来源单元。人物过程表是5人、26属性、34条所选过程摘录。", "",
              "依据：[完整材料清单](../corpus/inventory.json)、[实际覆盖](../experiments/pilot-v3/coverage.json)、[人物与事件](../experiments/pilot-v3/cases/)、[独立验收](../method/heldout_review.md)。", "",
              "## 二、真实文章怎样被处理", ""]
    for c in CASES:
        lines += ["### " + c["title"], "", c["body"], "", c["lesson"], "",
                  f"来源单元：`{c['id']}`。全文及每条逐字判断见交互页“原文与分析”；结构化证据见 [evidence.jsonl](../experiments/pilot-v3/evidence.jsonl)。", ""]
    lines += ["### 清洗与分类的具体含义", "",
              "原文永不按研究判断改写。程序仅生成HTML实体解码、制表符显示等可读视图，并保存与原文的坐标映射。原始JSONL按物理LF逐行读取，修复旧版将合法字符串中的U+2028拆成记录的错误；2,234篇正文逐篇回切一致。", "",
              "GPT阅读全文后区分自述经历、他人经历、提问、个人观点、宣传、缺失材料与模糊指代。分类使用多标签；广告不使其余有信息的段落被删除，短评论也不因字少、点赞少而跳过。标题、正文、评论作者与母文作者分别归属。", "",
              "本轮的语义分段能力包括原生长文分块与覆盖核对、全文阅读以及抽取到字符位置。已经核对24,786字符长文的8块完整覆盖；这项检查不能说成LangExtract对该长文进行了完整新抽取。", "",
              "## 三、多篇材料结合后的研究发现", "",
              "下面内容直接来自最终原生DocETL reduce结果，按发现、口径分歧、推断局限和后查任务保留。每条证据ID在交互页可点击，在 [evidence.jsonl](../experiments/pilot-v3/evidence.jsonl) 可机器定位。对用户的意义是建立可靠比较维度，尚不能给出学校录取概率、英语硬线或因果归因。", ""]
    for group in data["findings"]:
        lines += ["### " + QUESTION_NAMES[group["question_id"]], "", group["question"], ""]
        for key, title in (("findings", "材料支持的发现"), ("contradictions", "矛盾与不同口径"), ("limitations", "推断局限"), ("next_checks", "后续核查")):
            lines += ["**" + title + "**", ""]
            for claim in group[key]:
                lines += ["- " + claim["text"] + " 证据：" + "、".join("`" + s + "`" for s in claim["evidence_ids"]) + "。"]
            lines += [""]
    lines += ["## 四、六个开源项目的实际分工", "", "| 项目 | 研究角色 | 实际执行 | 能力边界 |", "| --- | --- | --- | --- |"]
    lines += ["| " + " | ".join(r) + " |" for r in TOOL_ROLES]
    lines += ["", "所有上游提交固定在 [manifest.json](../manifest.json)，实际入口、输入与回答绑定见各阶段receipt。相关源码适配只处理Work模型传输、纯净环境和无界面执行边界。未以自制算法替换原生编码、定位、一致性或导出流程。", "",
              "## 五、独立复核发现什么，如何改正", "",
              "独立审查不是把同一答案再读一遍便宣称通过。全新上下文先阅读留出材料形成预读记录；在开发样本上又逐项审计综合结果，查出长文尾段结果遗漏、申请阶段错配、条件遗漏和证据类型升级。旧答复保持不变，修正答复绑定新的请求和语义版本。", "",
              "- 源文完整性：纠正U+2028解析与原始行号；原文全文回切，不能为通过样式检查而改写证据空白。",
              "- 长文结果变化：中大早期候补及尾段offer、武大早期含糊及尾段offer均保留；未知的转正手续不补造。",
              "- 状态归类：主动放弃不算学校拒录；评论“滑铁卢”不强推最终结果；校内未得资格不算资格被取消。",
              "- 范围限定：导师双选的院系优营前置条件、薪酬观点的一线城市/大厂算法岗范围、第二批补录等恢复到最终结果。",
              "- 程序验证：字符上下界显式检查，拒绝Python切片默默截断造成的假通过；验证投影、综合引用、来源与请求答复一致性。verify只读，不暗中修复结果。", "",
              "双编码12个单元的代码集合完全相同，原生Jaccard与平均Kappa为1。24对代码中12对摘录范围不同、5对复核标志不同，13对至少有一种分歧。该数值只描述模型间一致性，不能当准确率或已校准的研究量表。", "",
              "独立验收批次使用DocETL处理13个单元，得到44条逐字信号与3条空记录处置；LangExtract处理其中1篇文章和2条评论，得到15条精确抽取。共16份新Work答复。该批没有运行其余四工具，不夸大验收覆盖。", "",
              "检查依据：[源文纠错](../method/source_integrity_correction.md)、[逐项语义审查](../method/synthesis_claim_audit.md)、[独立预读与验收](../method/heldout_review.md)。", "",
              "## 六、如何在新的工作环境重现", "",
              "按 [完整交接](../method/next_stage_handoff.md) 使用仓库外Token执行work.py open，必须带`--full`；初始化固定子模块，使用Python 3.12的纯净依赖锁，再运行统一入口。", "",
              "```bash", "python3 /path/to/work.py --repo /path/to/co-work-anl open --branch college-analyses --token-file /仓库外/token.txt --full", "cd /path/to/co-work-anl", "cat AGENTS.md",
              "git submodule update --init --recursive", "python3 -m integrations.native.bootstrap --venv .venv",
              ".venv/bin/python -m integrations.workbench.offline run --run-dir integrations/experiments/replay-local --answers-from integrations/experiments/pilot-v3/exchange",
              ".venv/bin/python -m integrations.workbench.offline verify --run-dir integrations/experiments/replay-local", "```", "",
              "保存的真实Work答复支持禁网络重放；重放是执行原生代码与检查一致性，不是新GPT分析。遇到新材料或提示词变更，程序生成新请求并以75退出；当前Work阅读、提交匹配原请求的实际答案后继续。", ""]
    for entry in data["verification"]:
        lines += [f"- [{entry['round']} 独立环境报告](../experiments/verification/{entry['round']}.md)：固定候选提交的独立Git对象、纯净虚拟环境和空缓存复跑，具体命令与结果见报告。"]
    if data["ci"]:
        ci = data["ci"]
        lines += ["", f"另有真实GitHub Actions新主机验证：[运行{ci['run_id']}]({ci['html_url']})，候选`{ci['head_sha']}`，实际状态`{ci['status']}`、结论`{ci['conclusion']}`。纯净安装、原档校验、工程测试和八阶段重放各步骤记录于 [CI验收记录](../experiments/verification/ci-candidate.md)。"]
    lines += ["", "本机两个独立检出目录与纯净venv不等于创建了两个新云Sandbox。上述GitHub Actions结果来自另一个实际新主机；其成功证明环境与程序流程可复现，不等于研究结论有外部事实担保。", "",
              "## 七、后续全量处理的明确交接", "",
              "本轮已证明代表性材料上的真实协同与证据回切能力。下一阶段仍需对尚未阅读的独立文章和评论逐条GPT分析，不能把格式清理当语义完成，也不能以关键词、长度或热度预先丢弃。", "",
              "以完整原文、来源内人物、申请阶段、陈述类型和证据位置组织新增任务；未核实的年份、院系、学位、导师或结局保持未知。分类码本随材料演进，例句与验收数据分离，已参与开发的样本不得再充作全新盲验。跨平台同人同事与重复转述需另作证据独立性裁决。", "",
              "对云南大学应用数学第一、建模国二、CMC省三、SCI三作、六级518这一背景，目前能建立比对字段和核查路径，不能据这批目的抽样给出录取概率。学校当年规则、导师真实培养、实习许可、长期就业与薪酬仍需独立来源。", "",
              "最终择校报告、全量统计、知识库与公开网站属于后续工作。本轮的代码、真实案例、提示词与回答、审查纠错、复现入口均已留在college-analyses分支，下一对话可以从这些实际成果接续。", ""]
    output.write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=BASE / "reports")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    data = build_data()
    serialized = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    (args.output / "research-pilot.html").write_text(HTML.replace("__DATA__", serialized), encoding="utf-8")
    write_markdown(data, args.output / "research-pilot.md")
    manifest = {"generator": "integrations.workbench.report", "semantic_analysis": False, "input_sha256": data["hashes"],
                "pilot_units": len(data["units"]), "heldout_units": len(data["heldout_units"]),
                "pilot_evidence_rows": len(data["evidence"]), "claim_reference_count": data["claim_reference_count"],
                "outputs": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (args.output / "research-pilot.html", args.output / "research-pilot.md")}}
    (args.output / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(args.output), "pilot_units": len(data["units"]), "claim_reference_count": data["claim_reference_count"]}))


if __name__ == "__main__":
    main()
