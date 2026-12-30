# 数据工具与增量格式

调用形式：`python3 research/A_rolling/knowledge.py --db 实际数据库 子命令`。全局参数放在子命令之前，完整参数可查各子命令的`--help`。工具用SQLite保存原始文章、评论、开放语义、分类、观察、观点、报告和已提交轮归档。

## 查询

| 命令 | 返回 |
|---|---|
| `status` | 实际来源数、知识状态、队列进度和coverage |
| `categories` | 完整类别定义 |
| `search [词甲\|词乙] --scope 范围 --category ID --limit 20 --offset 0` | 候选ID、版本/轮次与片段 |
| `thread 文章ID --format markdown` | 标题、完整正文、全部已采评论和元数据 |
| `block 块ID` | 原文块及来源、字段、字符范围 |
| `claim ID` / `claim ID@版本` | 观点、报告版本及关联 |
| `report ID@版本 --format markdown` | 完整报告与直接引用 |
| `trace ID@版本` | 递归报告依赖及去重原文块 |
| `observation 数字ID` | 观察及来源和关联 |
| `semantic 记录ID --seq 轮次` | 开放记录的自然语义、完整data及持久links |
| `round 轮次` / `legacy ID` | 已提交轮/旧研究原始归档 |

scope可选claim、report、observation、semantic、source、author、legacy。前四种可用类别筛选；source查原文块，author查原始元数据。搜索采用字面子串匹配，`|`连接同义OR词，重复`--also '动作甲|动作乙'`增加组间交集。分散在不同块的叙述可分别查询后回读完整thread。`--limit`最多500，`--offset`用于分页。

同作者候选可用实际元数据中的author_key_hash；meta有时是JSON字符串。候选经人物、时点和经历核对后再关联。类别与语义链接用于定位，未知类别和未分类记录仍可由关键词与原文检索发现。

packet提供`read_ar`函数，调用上述命令并将实际返回定位写到该席reads.jsonl。输入目录的current_claims/categories_index是路由，完整类别、语义、报告及历史版本按问题展开。原文引用、版本与产物对应由下面格式表达。

## 准备与提交

| 命令 | 作用 |
|---|---|
| `prepare-round --out 新目录` | 按当前队列准备文章/复读及研究检查点 |
| `prepare-round --out 新目录 --question 问题 --reports ID@版本 ...` | 准备具体专题和报告版本 |
| `packet --repo 根目录 --run 轮目录 --role research或review --stage formal或synthesis --out 包目录` | 生成角色阶段入口，stdout仅返回派发路径 |
| `bootstrap-research --run 轮目录` | 恢复缺少检查点的已有准备目录 |
| `finish-research --run 轮目录` | 核对研究文件并由程序完成交付状态转换 |
| `round-commit --run 轮目录` | 事务提交实际增量、归档和收据 |
| `backup --out 新文件.sqlite` | 一致快照 |
| `export --out 目录` | 从数据库生成完整可读知识与原文导出 |

角色文件写在轮根目录，论证草稿位于drafts/，定稿可位于reports/。packet目录保存输入包。finish-research管理研究文件末尾的内部状态标记；交付者只需完成研究稿并执行该命令。提交后receipt.json返回实际ID和版本，重复提交精确相同输入与产物会读回原收据。

## decision.json

Review只写本轮实际变化，下面是相互关联的格式示例；内容和来源由研究决定。没有新增semantic_records时，promotion_audit用空数组。运行kind/phase从input.json确定，日常增量无需另写。

```json
{
  "categories": [{"ref":"@category","name":"实际类别","definition":"实际定义"}],
  "reports": [{"ref":"@paper","title":"实际题目","file":"reports/paper.md"}],
  "claims": [{"ref":"@claim","title":"核心认识","summary":"有依据且范围明确的判断","report":"@paper","categories":["@category"]}],
  "observations": [{"ref":"@fact","text":"实际观察 [src:实际块ID]","categories":["@category"],"claims":["@claim"]}],
  "semantic_records": [{"id":"local-1","kind":"过程","text":"实际自然语义","source_blocks":["实际块ID"],"categories":["@category"],"status":"open"}],
  "promotion_audit": [{"semantic_ids":["local-1"],"disposition":"observation","observation_refs":["@fact"],"rationale":"实际处置依据","evidence":["[src:实际块ID]"]}],
  "handoff":"本轮净增认识、实际修订和后续入口"
}
```

### ID与版本

categories/reports/claims每项用ref：已有ID表示修订，本轮唯一`@alias`表示新建。程序分配持久ID并在收据aliases返回。新类别需要name与definition，修订只写变化字段；parent可指已有/本轮类别或null，程序检查循环。

报告用轮内相对file或字符串body。新观点需要非空summary并绑定report；旧观点未写字段继承，变化字段形成新版。报告修订后，需采用新版的观点明确写其report为该报告ID；指定旧版本用`ID@数字版本`。

引用原文用`[src:块ID]`；已提交报告用`[report:报告ID@数字版本]`；同轮待分配报告在报告正文用`[report:@alias]`，由提交解析。Research稿中的同轮草稿以相对文件路径指示，Review检查实际文件。

### 观察、语义与处置

observations用text保留事实、数值、声称、条件或有依据推断，并在text引用原文；categories/claims关联实际ID或同轮别名。可选ref供本轮处置对应；收据observation_ids与observation_refs给出实际数字ID。

semantic_records需要本轮唯一非空id、kind与自然语言text。其余JSON字段开放保存。source_blocks/categories/claims/reports数组及text内引用会解析为持久links。新正式语义须有source/report/claim链接之一或evidence_urls中的HTTP(S)来源入口。URL保留定位，不表示程序已经读取其内容。类别适用时写在该条记录中，顶层categories仅增修词典。

promotion_audit逐条覆盖本轮新增语义，各ID恰好一次。每行有semantic_ids、disposition、rationale、evidence；多个语义可以共同支持同一实际产物：

| disposition | 产物定位 |
|---|---|
| new_claim | claim_refs指本轮claims中新@别名 |
| revise_claim | claim_refs指本轮claims中实际更新的旧ID |
| observation | observation_refs指本轮观察别名，或observation_indices指observations的0起位置 |
| keep_semantic | 实际保存在semantic_records中 |
| duplicate | duplicate_of指已有`轮次:记录ID`，并保留实际重复范围 |

这些定位检查防止处置文字与写入对象脱节。处置中的claim_refs不是语义链接，需要关联时在该语义的claims/reports中表达。完整论证、支持程度和来源独立性由研究者回查。

relations仅保存实际观点关系，字段为from、to、type与可选note。handoff可以是文字或小对象，其本轮别名在提交时解析。所有旧版本和原始决定仍保留，修订写入新轮。
