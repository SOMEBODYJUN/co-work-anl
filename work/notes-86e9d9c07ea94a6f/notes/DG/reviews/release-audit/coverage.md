# DG 发布覆盖检查

- RUN：`notes-86e9d9c07ea94a6f`
- 原件：`input/pdf/微分几何.pdf`
- 原件 SHA-256：`a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`
- `pdfinfo` 页数：67
- 检查时间：2027-01-01T15:23:33Z

## 结论

**保真转写和来源映射的三段正式合稿覆盖物理页 1–67。** 三段的 `source-transcript.md` 和 `source-map.md` 均存在，脚本化页码引用覆盖各自完整范围，范围合并为 1–67，无页洞。学习稿均存在且包含对应段的内容和页段索引/页注，但没有统一逐物理页 ledger，不能仅凭标题计数宣称每个学习稿行都已完成双向审计。

## 分段结果

|段|物理页|source-transcript|study-notes|source-map|交接|
|---|---:|---|---|---|---|
|A|1–22|存在，41235 bytes，页引用 22/22|存在，41057 bytes，页引用 7/22|存在，23375 bytes，页引用 22/22|缺失|
|B|23–44|存在，39729 bytes，页引用 22/22|存在，95202 bytes，页引用 11/22|存在，6188 bytes，页引用 22/22|存在|
|C|45–67|存在，23759 bytes，页引用 23/23|存在，56257 bytes，页引用 15/23|存在，321985 bytes，页引用 23/23|存在|

## 逐段文件哈希

|段/文件|SHA-256|
|---|---|
|A/source-transcript.md|`e6fd3e656f94df42dbbe6c84123b99fc36dfc3c2918837dc58b6d6d47768c5bf`|
|A/study-notes.md|`7b33554dd47b8abedfb6df5171254e4d585a66b82d9a89b8a6877b616f92d24f`|
|A/source-map.md|`167b6900ecd468f9d29995860eafe4a5db88ffb309067271e74f8b93a2772323`|
|B/source-transcript.md|`4b82163617529d29bfbe98576af80711e1225679f5b5de439cf7535a445ab2fa`|
|B/study-notes.md|`8f921c73871b36892cbdacdd8c6dcb48af507b9a479877c789738ad84349c9ba`|
|B/source-map.md|`3f58d540ca49645057e3b0eaa8d361f6aff8a2dc91c1cf5b1032ff5854134e8e`|
|C/source-transcript.md|`476fa8128778e7177ef665366c9bf2bf127b93d8171d622e730c7c9d75c257f3`|
|C/study-notes.md|`41ac913608c20e5ef45411fcf31a790262ccb778b65901374bd6d4065f1276d8`|
|C/source-map.md|`36f2586a1873f4f2001b1e9a02e84b0ad81a3e5724b32bec76857ded599119a6`|

## 发现的覆盖限制

- A 段没有名为 `handoff.md` 的标准文件，现有 `recovery-and-handoff.md` 提供实际疑字与交接内容。
- B、C 段有 `handoff.md`。B 的 `handoff.md` 引用 `participation.md`，该文件实际存在。
- 三段没有统一的 `source-target-map.json`、`manifest.json`、`ledger.json` 或发布目录 `output/DG/`。因此当前覆盖结论是工作区三段合稿的文件/页码覆盖结论，尚不是 `notes submit` 可接受的正式审计结论。
- p67 在 C 段记录为空白/收束页，已保留来源状态，不能算作漏页。
