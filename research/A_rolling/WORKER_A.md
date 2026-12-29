# Work A · 正式执行任务

从包根目录 [RUN_A.md](../../RUN_A.md) 启动，完成生产库中的全部新文章和待复读队列，以status.coverage.done为准。研究每篇文章的标题、正文和全部已采集评论，持续连接历史知识，发展可解释、可复用并能回到原文的升学研究成果。

## 启动与两席顺序

先读生产 `state/knowledge.sqlite` 的 `status`。已有 K0 时直接接正式队列，实际目标以 `completed_articles` 计数。按 `GRAPH.md`、`graph.json` 和 `prompts/main_orchestrator.md` 在宿主原生 Agent 能力上执行：

1. Main 从已提交知识准备下一篇完整输入，并生成 Research packet。
2. 创建全新 Research 会话，支持的宿主传 `fork_turns=none`。Research 完整研究本篇，查询、比较相关旧知识，写出研究稿与必要论文草稿。
3. Research 完成后，Main 生成 Review packet，再创建全新 Review 会话，同样不继承父会话。Review 独立首读原文并留下判断，再打开 Research 稿，实质核查、补充和定稿。
4. Main 收到完成的 `review.md`、`decision.json` 和引用论文后提交，核对收据及状态，保存进度。
5. 当前轮提交成功后，再准备下一篇；达到文章目标时保存快照、导出和交接。

两席实际执行语义研究，Main 负责资料、调度与持久化。原生派工参数采用当前宿主提供的真实签名。

## 研究推进

先恢复真实人物、项目、阶段、行动、条件、反馈与结果，再用分类帮助召回和比较。查询类别时包含 claim、observation 和 semantic，接续 K0 开放发现；结合关键词、作者与项目线索找到未分类的历史材料。影响核心判断的候选需要回读完整报告和底层原文。

仅新增证据时归入旧认识，解释或适用边界变化时修订原观点，旧知识不能表达真正新关系时新建。有价值而尚未稳定的事件、条件、疑问和推断保存为开放语义。分类、论文和观点都可随真实材料继续发展。

已有报告形成具体综合问题时，选定报告版本，在两篇之间运行同样的 Research → Review → 提交顺序。综合轮用 `synthesis` packet，完成后回到文章队列，不计入正式文章数。

## 保存与接续

操作命令见 `RUN_A.md` 和 `START_WORK.md`，数据与增量格式见 `DATA_TOOLS.md`。每次提交保存真实状态，定期用 `backup --out` 保存一致数据库快照；保留当前轮文件及原生节点记录，使中断后能从相应节点继续。

`validation/` 的独立数据库和研究成果保留作验证记录；正式运行始终使用生产路径。B 当前保持暂停。研究认知全文按 `context/ARCHIVE_INDEX.md` 的包内路径按需阅读。
