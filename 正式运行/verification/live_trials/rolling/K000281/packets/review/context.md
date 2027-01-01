# A Rolling context packet

本文件提供本轮研究任务与材料入口。
移动交付目录或更换数据库后重新生成 packet；以下路径均由本次实际位置计算。

## Role and stage
role: review
stage: formal
phase: formal
repo: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1
run: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281
database: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/knowledge.sqlite
input.json: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input.json
packet output: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/packets/review

同一会话续派继承 first_read.md 已读方法和已完成研究；若为中断后新开会话恢复，请先读取 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/packets/review/first_read.md 的完整研究认知与本轮 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/review.first.md，再接续已完成的工作。
## Required reading order
1. 两席先独立通读 input.json、标题、正文和全部评论，按 first_read.md 留下首读后返回。此文件供续派使用。
2. 首读判断已形成后，续派阅读当前观点input/current_claims.json与分类索引input/categories_index.json，了解现行知识体系。根据本轮问题查找相关报告及历史版本，完整回读影响当前判断的论证和原始证据，在首读基础上发展认识。
3. 用 input/semantic_index.json 看各类与未分类线索，按问题查 semantic 全记录及原件。用日常说法、行动和相反结果在 source 全库找例，不能只查已处理文章。仅按已发布版本与原始证据核对。不要打开任何历史工作包、旧稿、旧决定或审计。
独立搜证与判断写入 review.md 后才打开本轮 research.md 和 drafts/。核对各版本、原件和推断，定稿。
本轮实际查询使用下面的带日志入口。区分工具返回的候选、亲读的证据及采用理由。


## 本席实际查询入口
每次新 shell 先执行这两行。实际检索和原文回读用本席 read_ar 命令。日志仅记录工具返回，不代表已经阅读。
```sh
cd /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1
read_ar() { python3 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/knowledge.py --db /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/knowledge.sqlite --read-log /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/review.reads.jsonl "$@"; }
```
如read_ar search '词甲|同义词' --scope source --also '动作一|动作二'。组间在同一块内取交集，漏跨块内容时拆查、用read_ar block或thread回读。首读只查原件，续派才能使用claim/report/trace/semantic等知识入口。

## Exact tool commands
```sh
cd /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1
AR_TOOL=/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/knowledge.py
AR_DB=/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/knowledge.sqlite
AR_RUN=/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281
read_ar() { python3 "$AR_TOOL" --db "$AR_DB" --read-log /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/review.reads.jsonl "$@"; }
read_ar status
cat "$AR_RUN/input.json"
read_ar search --scope claim --limit 20 --offset 0
read_ar search --scope observation --limit 20 --offset 0
read_ar search --help
read_ar thread XH-2AFCD3E486 --format markdown
```
每个新shell重新定义read_ar。它只读数据库并保存本席实际返回日志，日志不证明已读懂。
分类先完整读categories_index，再按关联读categories.json条目；当前原文thread.md完整阅读，thread.json按需核结构。专题综合按指定报告和底层原文阅读，无新文章时不虚构单篇输入。
上面的查询命令是可用入口，按研究需要选择执行；已读完整 thread.md 时无需再用 thread 命令重复载入同一全文。实质检索要用材料产生的具体问题、关键词与实际类别 ID。
search 支持 --scope claim/report/observation/semantic/source/author、--category、--limit、--offset。
从真实结果取 ID 后，用 claim、observation、semantic（可带 --seq）、report、trace、block、thread 回读完整对象；不要把搜索片段当全文。
工具与 decision.json 的完整约定：/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/DATA_TOOLS.md。
Research 与 Review 只查询已提交知识并写本轮交付；提交入库由 Main 完成。

## Current run input
```json
{
  "kind": "article",
  "base": 280,
  "seq": 281,
  "thread": "XH-2AFCD3E486",
  "question": null,
  "reports": [],
  "task": "XH-2AFCD3E486",
  "promotion_audit_required": true,
  "reading_progress": {
    "after": 280,
    "units": 0,
    "next_revisit": null,
    "remaining_revisits": 0,
    "refresh_due": false,
    "next_refresh_in": 3
  }
}
```

## Current original-material paths
- /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/thread.json
- /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/thread.md

## Current controls and previous-round sources
以下快照来自当前run/input，按Required reading order使用。完整阅读规定的索引，较大索引分段；categories.json只展开相关及相邻条目，报告正文按问题回读，文件清单不表示每个文件都须全文载入。

### categories.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/categories.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### categories_index.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/categories_index.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### claim_history.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/claim_history.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### current_claims.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/current_claims.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### last_article.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/last_article.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### previous.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/previous.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### report_manifest.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/report_manifest.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

### semantic_index.json
path: /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/semantic_index.json
File-backed control; follow the reading policy above, using pagination or relevant entries as specified.

## Input file inventory
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000281/input/categories.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/categories.json",
    "bytes": 125409,
    "run_relative_path": "input/categories.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/categories_index.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/categories_index.json",
    "bytes": 13353,
    "run_relative_path": "input/categories_index.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/claim_history.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/claim_history.json",
    "bytes": 44524,
    "run_relative_path": "input/claim_history.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/current_claims.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/current_claims.json",
    "bytes": 29393,
    "run_relative_path": "input/current_claims.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/last_article.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/last_article.json",
    "bytes": 255,
    "run_relative_path": "input/last_article.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/previous.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/previous.json",
    "bytes": 255,
    "run_relative_path": "input/previous.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/report_manifest.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/report_manifest.json",
    "bytes": 30221,
    "run_relative_path": "input/report_manifest.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/semantic_index.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/semantic_index.json",
    "bytes": 130710,
    "run_relative_path": "input/semantic_index.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/thread.json",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/thread.json",
    "bytes": 3605,
    "run_relative_path": "input/thread.json"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/input/thread.md",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/input/thread.md",
    "bytes": 1378,
    "run_relative_path": "input/thread.md"
  }
]
```


## Output contract
本轮根目录：/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281
Research 输出必须写入：/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/research.md；需要的论文草稿只能置于 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/drafts。
Review 输出必须写入：/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/review.md 和 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/decision.json；论文定稿可在 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/reports，或采纳已有草稿。
禁止把交付写入 /workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/packets 或其子目录。packets 仅保存本次只读 context.md、manifest.json 和派工清单，绝不是工作目录。即使当前 shell 位于 packets 子目录，也必须使用上面的绝对路径写入本轮根目录。
研究阶段的段落正文不得复制或追加 research-in-progress / research-complete 标记。根目录 research.md 的状态标记是另一层文件协议：Research 开始时必须有一个 in-progress，完成时必须在文件末尾留下且仅留下一个 complete。Review 和 Main 不得把这个合法的 EOF 状态标记当成正文错误或要求删除；只有标记出现在段落正文、数量错误或位置错误时才应停下修复。
Research checkpoint prefix is preserved.
Research reference guard: {"source_refs": 97, "report_refs": 10}
引用与 decision.json 格式：/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/DATA_TOOLS.md。
结构由具体材料与研究问题决定；交付有依据的现实判断、知识变化、可追溯原文和下轮入口。decision.json 的 kind/phase 若填写必须与本轮 input.json 一致，不能沿用上一轮或另一阶段的元数据。

## Research artifact to inspect after independent reading
完成独立原文阅读并保存自己的判断后，再打开以下当前轮 Research 与草稿。此 packet 不包含它们的正文。
```json
[
  {
    "path": "research/A_rolling/state/rounds/K000281/research.md",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/research.md",
    "bytes": 26361,
    "run_relative_path": "research.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/drafts/interview.md",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/drafts/interview.md",
    "bytes": 7043,
    "run_relative_path": "drafts/interview.md"
  },
  {
    "path": "research/A_rolling/state/rounds/K000281/drafts/reference.md",
    "absolute_path": "/workspace/scratch/a830e1757ff6/formal_validation/rolling_work_trial/lanes/rolling-1/research/A_rolling/state/rounds/K000281/drafts/reference.md",
    "bytes": 8888,
    "run_relative_path": "drafts/reference.md"
  }
]
```
