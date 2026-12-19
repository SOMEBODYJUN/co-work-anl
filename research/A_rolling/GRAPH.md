# Main Agent · 原生图编排

Main 依照 `graph.json` 通过宿主实际提供的子 Agent 工具运行节点。每个 Agent 节点都具有明确的输入目录、角色提示词和输出路径。图是宿主执行契约；数据库工具承担数据节点。

## 预调查

```mermaid
flowchart TD
    A[Prepare sample] --> B[Research: discover categories]
    B --> C[Review: check and refine categories]
    C --> D[Publish initial dictionary K0]
    D --> E[Formal research]
```

Research 先完成样本研究及分类草稿，保存 `research.md`。每个席位由 `knowledge.py packet` 生成独立 `context.md`，其中注入认知传承全文、共同/角色提示和当前输入清单。Review packet 只能在 `research.md` 存在后生成。Review 先独立通读样本并形成初步理解，再打开 Research 稿检查并补充分类、现实推断、开放语义和例证，输出 `review.md`、`decision.json`。Main 提交初始词典，进入正式阶段。

## 正式研究

```mermaid
flowchart TD
    A[Prepare article N and K previous] --> B[Research]
    B --> C[Review research and original sources]
    C --> D[Publish knowledge K N]
    D --> E{Next task}
    E -->|Next article| A
    E -->|Specific synthesis question| F[Prepare selected reports and K N]
    F --> B
    E -->|Scope complete| G[Checkpoint and export]
```

| 节点 | 输入 | 输出 |
|---|---|---|
| Prepare | 已提交知识、下一研究任务 | `input.json`、`input/` |
| Research | `packets/research/context.md`、完整原文或专题报告、分类、上一轮交接和查询工具 | `research.md`、必要的 `drafts/` |
| Review | `packets/review/context.md`、同一原文或专题报告、知识、Research 原稿及草稿路径 | `review.md`、`decision.json`、必要的最终论文 |
| Publish | 两席成果及最终增量 | SQLite 新知识状态、`receipt.json` |
| Next | 当前已提交状态、研究交接 | 下一篇、具体综合任务或完成 |

## 每轮原生执行

1. Main 执行 prepare，获得共同输入目录。
2. 运行 `knowledge.py packet --role research --stage pilot|formal|synthesis`，调用 Research 子 Agent 使用生成的 `packets/research/context.md`；获得实际研究文件。
3. Research 完成后运行 `knowledge.py packet --role review --stage pilot|formal|synthesis`，调用 Review 子 Agent 使用新的 `packets/review/context.md`。Review 先独立读原始材料形成初步判断，再打开本轮 Research 稿复核、深化和定稿；Main 不在派工描述中预先转述 Research 结论。获得实际复核及最终知识增量。
4. Main 调用提交工具，保存结果及 checkpoint。下一轮从已提交状态准备资料。

专题综合复用步骤 2–4，并给两个角色加载 `synthesis.md`；以根目录 `input.json` 中的专题问题和报告版本为研究对象，替代单篇正文及块划分步骤。Main 按实际研究问题选择具体报告和研究题。

长文及大样本可在同一研究角色内分段读完、继续同一研究稿。宿主中断时，从已经保存的实际文件及研究进度接续对应节点。节点调用依据宿主实际工具签名，研究资产及角色输出按项目规则保存。
