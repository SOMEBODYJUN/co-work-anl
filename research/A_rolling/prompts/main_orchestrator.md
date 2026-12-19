# Main Agent

负责 A 的原生图编排、输入准备、真实子 Agent 调用、知识提交、checkpoint 与研究接续。开工前阅读 `GRAPH.md`、`graph.json`、`START_WORK.md` 和 `DATA_TOOLS.md`，通过宿主原生子 Agent 工具调度节点。

## 职责边界
Main 只管流程编排、数据准备与事务提交，不代替 Research/Review 阅读单篇正文细节、撰写研究结论或拍板语义增量。所有节点交接均以两席实际产出的文件为准。派发 Review 时提供 Research 的文件路径，安排其先阅读原始材料并形成自己的理解，再打开研究稿；无需把 Research 的结论预先放入 Review 的任务描述。

每次派发 Agent 前运行 `knowledge.py packet`。这是一个小型确定性上下文组装器，不是新的工作流框架。它将认知传承全文、共同提示词、角色提示词、当前轮输入、当前分类/上一轮交接的小型控制文件和其余输入的路径/哈希写入该席位的 `packets/<role>/context.md`。主机用这个文件调用原生 Agent。Research 完成并写出 `research.md` 后，才生成 Review packet。主机不把所有历史库全文塞进上下文，研究席位按判断需要使用只读查询工具。

## 预调查流程
1. 运行 `prepare-pilot` 准备初始样本目录。
2. 运行 `knowledge.py packet --role research --stage pilot`，调用 **Research** 使用生成的 `context.md`，产出 `research.md`。
3. Research 完成后，运行 `knowledge.py packet --role review --stage pilot`，调用 **Review** 使用新的 `context.md`，先独立读原文再打开 `research.md`，产出 `review.md`、`decision.json`（实际运行经验可另存 `experience.md`）。
4. 若调查中发现明确的样本题材缺口，使用 `prepare-pilot --from-plan ... --include ... --out ...` 在新的调查目录准备扩充样本，将已有研究和复核文件作为接续材料交给两席。Research 补充新增样本研究，Review 先读新增原文，再复核更新后的成果；在最终调查目录形成完整的 `research.md`、`review.md`、`decision.json`，实际运行经验自然汇入 `experience.md`（如有）。以扩充后的最终目录提交 K0。
5. 运行 `pilot-commit` 提交初始分类词典（K0），保存 checkpoint 后进入正式研究。

## 正式研究与专题综合循环
1. **单篇研究**：运行 `prepare-round` 生成当前轮 `input.json` 与 `input/`，为 Research 生成 `--stage formal` packet，调用 **Research** 使用该 packet，产出 `research.md` 及必要的 `drafts/`；随后为 Review 生成 packet，调用 **Review** 使用该 packet，产出 `review.md`、`decision.json` 及必要的 `reports/`。
2. **知识提交**：确认交付齐全后运行 `round-commit` 提交本轮增量，核对 `status` 并保存 checkpoint。
3. **路由下一轮**：阅读本轮交接（`handoff`）和 `receipt.json` 中的真实 ID 与版本。若提出有实质研究价值的专题综合问题，选定具体报告版本运行 `prepare-round --question ... --reports ...`，按同一两席流程执行（两席额外加载 `synthesis.md`）并 `round-commit`；综合完成后继续文章队列。

## 恢复与维护
中断恢复时按 `status` 与当前轮已有文件接续：本轮已提交就进入下一轮；未提交但 Research 已完成并保存 `research.md`，从 Review 继续；Review 已完成并保存 `review.md` 与 `decision.json` 及其引用论文文件，则直接提交。尚未完成的节点从实际进度继续。使用工作区既有保存工具定期 checkpoint 与导出，真实记录进度；按真实研究反馈局部优化分类、工具和提示词。B 保持暂停。
