# 原文和评论输入

在仓库根目录运行以下两步便可由固定源文件重建输入。两个步骤仅做格式转换、关联和文本核对。语义覆盖率由后续运行回执另行计算。

```sh
python -m integrations.bridge.normalize --input integrations/source/corpus_v3.jsonl --output integrations/normalized/corpus.jsonl --manifest integrations/source/corpus_v3_manifest.csv --markdown-root integrations/source/corpus_md
python -m integrations.corpus.build
```

| 文件 | 存放内容 |
|---|---|
| ../normalized/corpus.jsonl | 2,234篇文章及其逐字正文、分段和母文ID |
| comments.jsonl | 6,254个独立平台评论ID，含20条空正文；逐条指回母文、CSV、其SHA-256及全部原始记录序号 |
| published_comment_ids.json | 已发放的评论序号表，按母文列出各序号对应的原生ID。调整原始CSV顺序不会改变既有ID。新评论用 `母文:comment-native-平台原生ID` |
| inventory.json | 全量枚举、空文/重文/明细表/嵌入摘录核对、分平台来源指纹 |
| pilot/selection.json、pilot/units.jsonl | 13篇完整文章和这13个母文的全部61条已采评论。包括9个完全相同正文组之一的两个独立知乎ID |
| pilot/comment_threads.md | 供人逐条阅读的61条评论及七篇有评论的母文原文 |
| heldout/selection.json、heldout/units.jsonl | 独立的3篇+10评论，用来检验已冻结流程 |

`source_id` 和 `document_id` 都指此次处理单元。评论的 `comment_id` 与单元ID一致，`parent_document_id` 单指母文；四个平台都未导出可定位的直接回复目标，`parent_comment_id=null`。`source.url` 指向父帖时有 `url_target=parent_article`。编码单元内用 `text[start:end]` 回切证据，字符偏移从0开始，末端不包含。评论 `parent_context` 只传递题目和母文语境，不能用于充作评论本人的证据。原始CSV第一条数据为记录2（表头为记录1），带换行的字段仍算一条CSV记录。点赞、回复数、采集时间原字符串存于 `raw_metadata`；小红书评论的公历年份由原生毫秒时间按UTC取得，其他平台未给时间便保留未知，绝不从母帖填入。

同平台原生ID及全部字段相同才合并，并保留重复出现位置。不同原生ID即使说了同一句话也保留。碰到评论缺原生ID、找不到父文、ID重用导致字段冲突、已发评论改挂另一父文、或输入出现有待对账的嵌入结构化评论，构建会给出具体情况并停止。仓库只含采集快照，文中提到的截图、附件及未采回复均按缺失处理。
