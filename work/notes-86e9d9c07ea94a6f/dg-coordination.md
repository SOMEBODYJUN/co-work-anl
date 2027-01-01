# DG 协调断点 · Boss-DG-A

## 已核实

- 分支：`work/notes`；协调身份：`Boss-DG-A`；RUN：`notes-86e9d9c07ea94a6f`。
- 任务：`tasks/DG.json`，第 6 批，67 个物理页。原件 `input/pdf/微分几何.pdf`，38,608,921 字节，SHA-256 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`；`pdfinfo` 确认 67 页，与任务登记一致。
- DG 已由远端事务确认认领，队列提交 `fe21563666bf6ab566767f31760954a87aa8eb4b`；本 RUN 下已有 `notes/DG/assignment.json`。认领时远端报告第 3 批仍有任务，DG 的明确认领结果及归属以该事务为准。已首读 1–18 页。
- 本地为稀疏检出，目前只物化 DG 原件；`notes status` 对其余目录登记源会报缺失，这是检出范围造成的，不能误报为远端原件丢失。当前未提供旧 Markdown，按 `previous_notes_status: not_provided` 处理。
- 环境检查：PyMuPDF、Pillow、jsonschema 可用；审计技能自检 47 项通过。第 1–18 页已经逐页整图与六区首读，尚未独立审计。

## 已分配角色与将来路径

| 角色 | 负责物理页 | 计划页段目录 | 接缝责任 |
| --- | --- | --- | --- |
| Boss-DG-A · 协调 | 1–22 | `work/notes-86e9d9c07ea94a6f/notes/DG/parts/p001-p022/` | 看第 23 页作参考，交第 22 页末式与图号给 B |
| Boss-DG-B · 中段 | 23–44 | `work/notes-86e9d9c07ea94a6f/notes/DG/parts/p023-p044/` | 接第 22 页右栏，交第 44 页记号与末句给 C |
| Boss-DG-C · 后段 | 45–67 | `work/notes-86e9d9c07ea94a6f/notes/DG/parts/p045-p067/` | 接第 44 页，核实末页收束位置 |

以上是预定分工，B、C 尚未收到已确认认领的 RUN，也没有开始工作的证据。各页段应分别保存保真转写、复习稿提议、原图定位、疑字依据和跨页交接；只有真正完成并推送的页段才能报告覆盖范围与提交号。

## 接续顺序

1. `python work.py notes queue` 核实第 6 批与空位；从原 RUN 继续，不另建身份。必要时为待认领原件补齐稀疏检出，逐个核实登记指纹。
2. `python work.py notes claim notes-86e9d9c07ea94a6f --note DG`；收到远端确认后保存 `assignment.json`、本协调分工与原件指纹，并将 RUN 和确认提交号交给 B、C。
3. 按每页整图、六个重叠高清分区和定向裁图做真实识读；每段更新两份正文及来源定位后分别 checkpoint、推送。A 负责第 1–22 页，并复核第 23 页接缝。
4. 汇总 B、C 段，检查页序和交界；另由新参与者做全稿第二遍及冻结后连续三轮全量独立复核。真实审计合格才发布 `output/DG/` 并执行 `notes submit`。

当前停点：DG 已认领；物理第 1–18 页完成作者首遍整图和六区阅读，双稿与来源定位已写入 `notes/DG/parts/p001-p022/`。下一个是第 19 页；第 19–22 页、与第 23 页的接缝、第二遍和三轮独立复核仍未开始。第 1–2 页批次已推送为 `4253c0c`，第 3–6 页批次已推送；第 7–10 页批次已推送；第 11–14 页批次已推送；第 15–18 页批次待推送。
