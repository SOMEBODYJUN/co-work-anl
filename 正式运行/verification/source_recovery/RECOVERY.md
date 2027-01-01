# K280 基线恢复核查

可从 K280 后接续。原文共 2,234 篇，预调查 14 篇，正式提交 147 篇，按原文 ID 去重后已覆盖 161 篇。130 次复读均已提交，剩余新篇 2,073 篇，顺序首篇为 `XH-2AFCD3E486`。本次只恢复历史提交，未派发新篇。

## 恢复依据

源分支 `rebuild/research-v2` 的 `c862c158` 位于 `college-analyses/A_Run_20261229_K134/research/A_rolling/`。该提交已保存 K280 的轮目录，`state/knowledge.sqlite` 实际止于 K256。复制该库和 `state/rounds/K000257` 至 `K000280` 后，用同一版本 `knowledge.py` 的 `round-commit` 实现逐轮提交。K257–264 是最后 8 次复读，K265–280 是 16 篇新文，共增加 15 条语义。24 轮的输入、交付、原收据与入库记录逐一相符。恢复轮的存储时间和路径来自隔离副本。

| 独立复验起点 | 比对结果 |
| --- | --- |
| 同一源提交的 `checkpoints/20261231T052132Z/knowledge.sqlite`，止于 K170 | 重放 K171–280，18 张表逐行一致。 |
| `college-analyses` 分支 `db52738f` 的 `research/A_rolling/state/knowledge.sqlite`，止于 K134 | 重放 K135–280，146 份收据相符。唯一归档差异在 K143，目录版 `decision.json` 少了库内存档中的 `"phase": "formal"`。只在核验副本采用当时入库原件重放该轮后，18 张表逐行一致。 |

逐表比对仅略去 `rounds.folder` 与 `rounds.created`。K0–280 连续，281 轮存档均能由输入和交付重算出原校验值。SQLite 完整性、外键检查通过。历史原件保持原样。

## 资料和知识

- 与 `db52738f` 下 `data/sources/articles.jsonl` 和 `comments.jsonl` 对照，2,234 篇文章与 6,254 条评论逐条相符。13,957 个原文块按顺序可还原所有标题和正文。
- K135–280 配发的 `input/thread.json` 均与数据库一致。K259、265、267、269、273 的 `thread.md` 与重建文本仅有行尾制表符差异。
- 451 条语义中有 370 条开放，连同 `meta.semantic_annotations` 的历史分类补注，可重现全部 3,622 个语义链接。41 个现行 Claim 有 171 个历史及现行版本，均指向可读的报告版本。42 份报告共 133 版，逐版追溯均返回原文块。另有 29 条观察。

## 研究记录缺口

K268、269、271、272、273、274、275、276、279 的 `research.md` 在主控检查点之后只有完成标记，缺少实质研究稿及 Research 独立首读文件。这 9 轮保有 `audit.md`、`review.first.md`、`review.md` 和 Review 检索记录。其中 K268 没有新增语义，其余 8 轮各留 1 条。后续研究采用这些材料时，应回查原文及评论，并独立核实推断。

在 K135–280 的 146 个源目录中，39 个缺 `research.first.md`（含上述 9 个），3 个缺 `review.first.md`。K136–280 缺逐轮 `dispatch.jsonl` 与 `main_review.md`。仅凭现有归档无法确认每次派工的会话独立性和实际阅读过程。恢复保留原覆盖口径，不补写历史稿件或派工记录。
