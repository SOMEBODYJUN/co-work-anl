# 上下文自包含与可搬迁交付核对

## 结论

当前 packet 可从包内文件独立组装，显式使用真实数据库；Research / Review 可在 `fork_turns=none` 的新会话中仅凭 packet 和包内入口开始工作。组装器不连接数据库、不调用模型、不安排 Runtime、不提交语义知识。此次验证属于上下文与文件交付验证，不证明研究语义准确率或方法迁移效果。

## 真实历史正文恢复

恢复源：附件内 `A_Rolling_Complete_Review_Package/pre_survey_100_run/batches/batch_10/packets/research/context.md`。源 packet 实际 SHA-256：`9a674e864aafe524c04ea12fe90c2051909ef664fd6da427d8e870105ec3000b`；随附 manifest SHA-256：`2a421da1983fc70097e6b614da1749df2530789b4311665b3369d6da29446864`。

以 packet 顶层包装标题为边界，逐字提取12份已内嵌正文，共 122022 字节。每份正文与旧 manifest 中对应条目的字节数及 SHA-256 完全一致。恢复正文放在 `research/A_rolling/context/archives/<历史原路径>`，未改写原有字句、换行、命令或历史结论。

恢复内容包括01、02、05、06、WORK_A_DRAFT，以及round01四项阅读操作、20261212的READER_ENTRY/CONTEXT/DEV2_OPERATIONS、V5报告与README、20261217采用决定。两份现有cognition_history导航索引也与旧manifest一致。另核对了附件内11个packets/research/manifest.json（含一个诊断运行），上述12份正文各只有一个SHA版本；没有任何manifest将03/04标为内联，附件中也无03/04同名全文文件。完整逐项哈希、原标题和提取开始行见 `research/A_rolling/context/archives_manifest.json`。

03、04未内嵌全文，也不在当前附件实际文件中；03旧manifest为201939字节、04为964392字节。保持真实索引，不生成同名替代全文，不从索引虚构历史。导航和资料边界集中写在 `context/ARCHIVE_INDEX.md`，不要求每篇执行者另找缺件。

## 首读与按需上下文

`context/RESEARCH_GUIDE.md` 为本次根据现存正文整理的首读指南，共 3819 字符。它不是历史逐字原件。内容覆盖完整现实过程、作者/评论者与语用、阶段继承、事实/作者解释/研究推断、具体机制与可区分的补证、跨帖身份与条件比较、分类召回和知识修订、独立复核。包含传承中的正面推断操作例，而非仅用防御性清单代替研究。

每次build从指定repo重新读取当前common、role和必要的synthesis overlay，再内联认知入口与共享指南。完整核心/实践正文与索引保持按需可读，按manifest验证原件，避免把全部历史全文塞进每篇会话。大的类别或交接控制文件保持完整文件入口，小文件内联；input.json始终内联。

`pilot_previous.json` 列为控制文件；上一篇的复制文件无论位于 `input/previous/` 或 `previous/` 都列入manifest。`phase=pilot_consolidation` 在stage=pilot时原样保留并给出汇合阅读说明。所有当前原文文件列明位置与哈希；完整阅读thread.md，thread.json用于按需核对元数据，同一正文无需重复载入。

## 数据库、工具与搬迁

`build(..., db=...)` 与packet.py的`--db`支持真实数据库；knowledge.py的packet子命令已由数据工具负责人转接该参数。省略时仅使用所指定包中的state/knowledge.sqlite，存在性检查失败就明确停止，不静默使用别处数据库。manifest记录实际数据库路径、哈希及来源（显式/包内默认）。

工具命令使用本次repo/run/db的绝对路径并作shell引用，可处理路径中的空格。列出真实可执行的status、categories、search以及当前thread/report/trace/round入口，并指向包内DATA_TOOLS。移动包后重新生成packet即可，代码不依赖导入模块时的旧repo位置或旧全局PROMPT_ROOT。

## 验证记录

命令（在项目根运行）：

```sh
python -m unittest discover -s research/A_rolling/tests -p test_packet.py -v
```

最后一次执行结果：8 tests，全部OK（约3.3秒）。这些测试创建隔离的合成数据库和研究稿，不向正式数据库写入样本认识。实际覆盖：

1. 使用knowledge真实prepare/commit/query接口走pilot → formal → synthesis，分别生成Research/Review packet；synthesis带入指定报告版本和overlay。
2. 把packet中的shell查询块实际执行，读取对应输入、分类、thread、report/trace与历史round。
3. 移到含空格的新目录后，修改该副本common并重新生成，确认读取移动后当前提示词、run和实际DB；旧路径不再出现在新packet中。
4. 独立packet.py CLI及knowledge.py packet CLI均实际传递指定--db。
5. 重复组装的packet及manifest逐字一致；数据库哈希前后不变。
6. Review缺稿、空稿或仅空白稿会在写packet前失败；正常Review只列Research/草稿路径和哈希，两个正文sentinel均未进入context。
7. 小型pilot_previous内联，大型版本保留完整文件路径；pilot_consolidation被识别；run/previous复核稿列入来源记录。
8. 缺失DB或归档正文哈希变化会在派发前失败；03/04无伪造完整原件。

## 首个实际派发入口保留

实际首篇Research packet位于 `research/A_rolling/pilot/articles/01/packets/research/context.md`，初始生成后已交Main用于fresh会话。该文件SHA-256为 `7177a5bacdaa187ae8d5058e7f567809ab3ed7838003879b618da5eeccd05608`，大小 25054 字节。

之后按Main要求精简每篇重复的档案边界提示，并将重复正文阅读改为按需核对；未覆盖已派发01的context或manifest，以保留实际调用证据。首篇是传承例对应的真实校准，不宣称未见材料盲测。后续packet使用更新后的组装器。

## 修改边界

本任务修改packet.py、tests/test_packet.py、cognition_packet.md、context目录及本审计说明；未修改knowledge.py、prompts或其他执行文档。数据库CLI转接与提示词适配分别由其他负责者完成。
