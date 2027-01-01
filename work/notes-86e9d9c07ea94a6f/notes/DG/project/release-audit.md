# DG 发布审计报告

- RUN：`notes-86e9d9c07ea94a6f`
- 笔记：`DG`
- 原件：`input/pdf/微分几何.pdf`
- 原件 SHA-256：`a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1`
- 原件页数：67
- 审计时间：2027-01-01T15:23:33Z

## 审计判定

**当前不能发布，也不能运行通过 `notes submit`。** 三段正式合稿的文件和页码覆盖已经核实，但正式审计所需的统一 `manifest.json`、`ledger.json`、`content-plan.json`、最终报告、发布正文和三轮终审记录尚未建立。当前状态应保持 claimed/working。

此报告不把未完成项目写成完成。它只确认已经找到的证据和缺口。

## 已核实

1. `pdfinfo` 报告 67 页，`sha256sum input/pdf/微分几何.pdf` 与登记值 `a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1` 一致。
2. `parts/p001-p022`、`parts/p023-p044`、`parts/p045-p067` 各有 `source-transcript.md`、`study-notes.md`、`source-map.md`。
3. `source-transcript.md` 与 `source-map.md` 的页码引用覆盖分别为 1–22、23–44、45–67。三段合并覆盖 1–67，p67 以空白/收束页来源记录保留。
4. 接缝证据存在。A 段 `recovery-and-handoff.md` 记录 14→15 与 22→23，B 段 `handoff.md` 记录 22→23、30→31、37→38、44→45，C 段 `handoff.md` 记录 44→45、52→53、60→61、66→67。
5. 疑字/恢复依据存在于 A 段 `recovery-and-handoff.md`，B 段代理目录的 `recoveries.md`、`recovery.md`、`unresolved.md` 等，C 段各代理的 `issues.md`、`uncertainties.md`、`recovery.md`。C 交接明确记录 14 个字形位置仍需后续复核。
6. A/B/C 的 REBUILD 参与证据和新代理参数存在，另有 `VISUAL_SECOND` 阶段一记录 `67 pages / 402 regions`。

## 未满足的发布门槛

- **统一审计台账缺失。** 运行 `python .agents/skills/math-notes-evidence-audit/scripts/audit.py check --manifest work/notes-86e9d9c07ea94a6f/notes/DG/reviews/visual-second/dg_visual_second_full/manifest.json --ledger work/notes-86e9d9c07ea94a6f/notes/DG/reviews/visual-second/dg_visual_second_full/ledger.json --report ...` 返回结构错误，原因是 `ledger.json` 不存在。
- **覆盖工具未能执行。** `tools/check_note_source_coverage.py` 对同一 review project 也因缺失 `ledger.json` 退出 1。该工具不能被伪造的空台账替代。
- **正式发布目录不存在。** 当前未找到 `output/DG/source-transcript.md` 或 `output/DG/study-notes.md`。
- **三轮终审不存在。** `VISUAL_SECOND` 只有阶段一盲读完成，`stage2.status` 仍为 `pending`。三轮 `REVIEW` 记录、冻结快照和无新发现链均未完成。
- **内容未决仍有记录。** 现有疑字/恢复记录尚未被新的二读/恢复链清零或明确封存。尤其 C 段交接列出 14 个记录位置。
- **参与元数据不齐。** 一些 A/B/C milestone `participants.json` 缺 `model`、`reasoning_effort`、`fork_turns` 或 `session_id` 字段。A 的调度 JSON 和 B 的 `participation.md` 补充了调度参数，但不能把缺失字段改写成工具返回的实际会话号。
- **A 段标准交接文件名缺失。** 已有 `recovery-and-handoff.md`，内容可用，但若后续工具或提交合同要求固定 `handoff.md`，应在协调整合时补齐并记录哈希。

## 工具运行记录

- `math-notes-evidence-audit/scripts/selftest.py`：47 项通过。
- `audit.py check`：退出 1，`INPUT_INVALID`，缺失 `ledger.json`。
- `tools/check_note_source_coverage.py`：退出 1，缺失 `ledger.json`。
- 三段 TeX checker：各退出 2，目录没有 `.tex` 文件。这是格式工具的无适用输入结果，不是数学审计通过。
- 局部代理验证脚本有成功记录，例如 B 的 `rebuild-023-030/verify.py`、`rebuild-038-044/verify.py` 和 C 的 `rebuild-045-052/verify.py`。另有脚本因以工作目录相对路径运行或假定旧路径而失败，不能纳入通过证据。

## 结论

- 覆盖结论：**三段正式合稿在工作区文件层面覆盖物理页 1–67。**
- 发布结论：**未达 `notes submit` 前置条件，不能提交。**
- 数学结论：本审计不证明数学零错、零遗漏或疑字已解决。
- 视觉结论：阶段一 67 页/402 区已记录，但阶段二对照和三轮终审仍待完成。
