# DG 第 45–67 页来源映射入口

阅读版 `source-transcript.md`、`study-notes.md` 由 `assemble.py` 从三段首读稿顺接。组装调整了图片的相对路径和标题级别，因此**原逐单元 JSON 的行号、目标文本哈希仍指向各代理原目录的正文**；A 合并到整稿时需按整稿版本重算行号、目标哈希及审计台账，不得将本索引当作整稿审计通过。

| 物理页 | 首读原稿 | 首读学习稿 | 逐单元映射 | 图像与实查 |
| --- | --- | --- | --- | --- |
| 45–52 | [源文](agents/rebuild-045-052/source-transcript.md) | [学习稿](agents/rebuild-045-052/study-notes.md) | [161 来源、356 目标](agents/rebuild-045-052/source-map.json) | [页区观察](agents/rebuild-045-052/observation.md)、[图像索引](agents/rebuild-045-052/details.json) |
| 53–60 | [源文](agents/rebuild-053-060/source-transcript.md) | [学习稿](agents/rebuild-053-060/study-notes.md) | [122 来源、300 目标](agents/rebuild-053-060/source-map.json) | [页区观察](agents/rebuild-053-060/observations.md)、[图像索引](agents/rebuild-053-060/detail-index.json) |
| 61–67 | [源文](agents/rebuild-061-067/source-transcript.md) | [学习稿](agents/rebuild-061-067/study-notes.md) | [107 来源、99 目标](agents/rebuild-061-067/source-map.json) | [页区检查](agents/rebuild-061-067/page-region-checks.json)、[图像索引](agents/rebuild-061-067/evidence/inventory.json) |

三段合计 390 个来源单元、755 个段内目标标识；每段的 `SHA256SUMS` 保存了自身当前版本的精确文件指纹。历史 `milestones/` 是分批推送快照，不是额外页段，也不能重复纳入整稿。第 67 页为空白物理页，只保留页区观察，没有正文来源内容单元。
