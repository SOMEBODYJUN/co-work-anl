# 数据工具与最小语义增量

在项目根目录按 `START_WORK.md` 设置 `A` 和 `DB` 后，调用形式为：

```sh
python "$A/knowledge.py" --db "$DB" search '四非|双非' --scope claim
```

每一轮派发前先生成两个席位各自的 context packet。packet builder 只做确定性的文件组装和哈希，不调用模型，也不改变数据库。它把认知传承全文、共同提示词、角色提示词、当前输入、当前分类、上一轮交接（小型控制文件直接内联，其余文件列出路径和哈希）和 Review 可见的 Research 路径放入同一个 `context.md`，主机的原生 Agent 调用使用这个文件作为上下文入口。

```sh
python "$A/knowledge.py" packet --repo "$PWD" --run "$P" \
  --role research --stage pilot --out "$P/packets/research"
python "$A/knowledge.py" packet --repo "$PWD" --run "$P" \
  --role review --stage pilot --out "$P/packets/review"
```

`--stage formal` 用于单篇轮次，`--stage synthesis` 会额外注入 `prompts/synthesis.md`。这一步不是把所有历史全文塞进上下文，当前轮 `input/` 只包含准备工具选定的材料，历史知识通过只读查询按判断需要取回。Review 的 packet 必须在 Research 写出 `research.md` 后生成。

下表列出可用命令后缀。Research 和 Review 使用查询工具；Main 负责提交。

## 查询
| 命令后缀 | 用途 |
|---|---|
| `status` / `categories` | 进度及动态分类词典 |
| `search '四非\|双非' --scope claim` | 字面 OR 查旧/现行观点，包含未分类历史认识 |
| `search --category CAT-000001 --scope claim` | 通过分类召回已关联观点；可再附关键词 |
| `search --category CAT-000001 --scope observation` | 取同类已保存观察 |
| `search '笔试\|面试' --scope report` | 找报告候选 |
| `search '优营' --scope source` | 按原文块检索 |
| `search '实际author_key_hash' --scope author` | 查同作者线索（原元数据中的标识，不自动合并人物） |
| `claim ACTUAL_ID` / `claim ACTUAL_ID@2` | 观点、对应报告、观察、历史版本、关系 |
| `observation ACTUAL_OBSERVATION_ID` | 观察全文、类别、关联观点与原文块 |
| `report ACTUAL_REPORT_ID@2` | 完整指定报告、直接引用和依赖 |
| `trace ACTUAL_REPORT_ID@2` | 递归依赖及去重底层原文块 |
| `block '实际块ID'` / `thread ACTUAL_THREAD_ID` | 精确引用及完整正文/评论和元数据 |
| `round 1` | 指定轮次的 Research、Review、知识增量和交接 |
| `search '关键词' --scope legacy` / `legacy ACTUAL_ID` | 旧原件，保留原始版本标签 |
| `search '关键词' --scope semantic` | 搜索尚未升级为稳定观点/类别的开放语义记录 |

`search` 提供字面匹配及类别索引，返回候选及片段。`--limit`、`--offset` 可分页。块编号、版本、类别和观点 ID 从实际查询结果读取。论文与观察采用 `[src:块ID]` 引用原文，论文之间采用 `[report:报告ID@版本]` 引用具体版本。代码自动登记引用关系。初始词典尚未提交或新类别尚未入库时，可使用类别名称、定义、例证及相关关键词组织检索；已有分类关联通过 `--category` 查询。

## 预调查落库
Research 先写 `research.md`；Review 继承并复核研究成果，写 `review.md` 与最终 `decision.json`。`input.json` 由准备工具生成。`decision.json` 的格式如下：
```json
{
  "categories": [
    {"ref":"@example_category","name":"示例类别","definition":"从真实样本归纳的定义"}
  ],
  "handoff": {"research":"实际发现", "review":"实际纠偏", "next":"首轮如何用分类"}
}
```
上述为格式示例。分类可附边界、例证、用途、`parent` 和 `notes`。预调查的 `ref` 可省略，代码分配类别 ID；需要通过 `parent` 指向同轮类别时，为被引用类别显式提供 `@alias`。若需要补样，使用 `prepare-pilot --from-plan 原input.json --include 实际thread_ID --out 新目录`，将已有研究与复核接续到补充样本，在最终扩充目录保存完整研究、复核和词典后提交。`pilot-commit` 提交初始词典。

## 正式轮：只提交增量
完整研究过程保存在 `research.md`、`review.md` 及论文文件。Review 将最终知识变化写入 `decision.json`。下例展示各类增量的结构；实际使用时只写需要发生的变化，ID 取自实际查询或本轮局部别名：
```json
{
  "categories": [
    {"ref":"@newcat","name":"新类别","definition":"其含义","notes":"按实际需要"}
  ],
  "reports": [
    {"ref":"@paper","title":"新研究论文","file":"reports/paper.md"},
    {"ref":"R-000123","file":"reports/revised.md"}
  ],
  "claims": [
    {"ref":"@claim","title":"新认识","summary":"清楚完整的观点摘要","report":"@paper","categories":["@newcat"]},
    {"ref":"C-000123","summary":"修订后的观点摘要","report":"R-000123"}
  ],
  "observations": [
    {"text":"实际观察和推断 [src:REAL_SOURCE#text:0001]","categories":["@newcat"],"claims":["@claim","C-000123"]}
  ],
  "semantic_records": [
    {"id":"entry-1","kind":"event_or_condition","text":"保留材料中的新事件、条件或推断，不强行套入现有类别","source_blocks":["REAL_SOURCE#text:0001"],"status":"open"}
  ],
  "relations": [
    {"from":"@claim","to":"C-000123","type":"限定","note":"具体原因"}
  ],
  "handoff": {
    "research":"本轮净增认识和关键旧知识",
    "review":"真实纠偏及已采用内容",
    "next":"下轮应继承的线索或具体综合问题、报告入口"
  }
}
```
- `ref` 为真实旧 ID（修改/修订）或本轮唯一的 `@alias`（新建），代码自动分配真实 ID。别名只在本轮有效，receipt.json 及下一轮 previous.json 保存真实映射。
- `categories`：新类提供 name/definition；修改旧类可只提供改变的字段，其他定义保留。可选 parent 可用实际 ID 或本轮 alias。
- `reports`：提供 `file`（相对本轮目录的实际 Markdown 文件）或 `body`（短报告直接字符串）。修改已有报告生成新版本；若某观点应采用该新版本，在 claims 中指向报告 ID。旧版本及依赖不覆盖。引用指定旧版本 `[report:ID@数字版本]`；同轮新报告可用 `[report:@alias]`。报告修订时引用有效旧版本，或在新文保留有效旧证据，视研究实际需要。
- `claims`：新观点至少有摘要与报告；旧观点可只写修改项，未写字段继承。只新增支持证据且摘要无变化时，不必重复写 claim，直接在 observations 中关联已有 ID。真正不同的认识才新建。
- `observations`：按语义保存可复用事实/观察及真实来源；`categories` 将其连入类别，`claims` 可连到零个或多个已有/新观点。有价值但不适合单独立论的信息仍可保存。完整阅读的处置与复核保存在 `research.md` 和 `review.md`。
- `semantic_records`：开放语义的最小保存口。每项只要求唯一的 `id`、自然语言 `kind` 和 `text`，其他字段原样保存在 JSON 中，因此新事件、主体、条件、关系、反例、未知和推断不会被旧 schema 压扁。它们先可用 `search --scope semantic` 召回，待多轮重复出现并形成稳定定义后再升级为 `observations`、`claims` 或 `categories`。不要为每种新语义立刻改表。
- `relations`：有实际关系才写，关系类型由研究判断决定，不强制枚举。
- `handoff`：自然语言或小对象，不要求定长；必须让下一轮知道研究、纠偏和真实变更。专题综合用具体问题和报告引用说明即可。

空的增量数组可以省略。只有证据归入或没有实质知识变化的轮次，也可以正常提交研究成果与交接。数据库保存 Research、Review、最终增量以及论文原稿。`reports` 的 `file` 可以直接指向 Review 确认采用的 `drafts/` 文件。

## 知识提交与读取

`pilot-commit` 与 `round-commit` 以 SQLite 事务保存一轮研究、分类及知识增量，自动分配 ID 和版本、建立引用索引，并生成收据。查询接口读取已提交知识，`prepare-round` 生成下一轮所需材料，`export` 输出可阅读的 Markdown 及历史研究记录。
