# 正式稿排版与证据修复记录

旧正式转写：`21dd159611dcb19318add3d4f2ca56319f6b75a80ee3ddf67588be1120840095`。第 1–22 页内容代理 `/root/dg_a` (`gpt-6.3-astra`, `ultra`) 对整页与重叠分区、定向高分辨率图核读后，确认下列旧版公式排版损坏。新转写只恢复原笔的乘法或 TeX 分隔符，原文内容不删。

| 旧稿行 | 原页位置 | 旧版 | 核图后的排版 |
| --- | --- | --- | --- |
| 1235 | 17 左上 | `R^2,qquad r` | `R^2,\qquad r` |
| 1341 | 19 左上 | `(ds)^2,qquad -dr` | `(ds)^2,\qquad -dr` |
| 1440 | 21 左中 | `e=\cos\theta,e_1+\sin\theta,e_2` | `e=\cos\theta\,e_1+\sin\theta\,e_2` |
| 1523 | 22 右中 | `\partial_\alpha n,qquad r_\alpha` | `\partial_\alpha n,\qquad r_\alpha` |

普通文字链接遗漏的第 45、46 页两张原笔裁图已从原 PDF 按 bbox 补出，文件见 `../c/crop-map.md`。第 48–50 页既有裁图误裁，原件快照留在 `original-evidence/`，新图的页码、坐标与 SHA-256 亦见该对照表。新修订会导致旧 `ledger.json` 和旧验收报告的正文哈希过期；须在主题学习稿合并后重新锁定与终审。
