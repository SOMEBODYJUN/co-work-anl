# 当前未完成笔记的对话启动词

以下每个代码块可单独发送给一个 Chat。按远端 `tasks/<笔记ID>.json` 的实时状态接续；这里登记的是本轮分工，不代替远端认领回执。已认领的 CA07、RA13、AA 使用原 Boss 和 RUN。其余笔记由用户明确指定现在分别开工，协调者可显式 `notes claim <RUN> --note <ID>`，自动领取仍按原批次与容量执行。

## 各对话共用的执行合同

用本对话附带的 `work.py` 执行 `open --token-file` 打开 `work/notes`，先读 `AGENTS.md`、本文件和本任务 JSON；每个 Boss 使用独立 clone。新身份按本页给出的 actor 启动根目录 `work.py start`，创建或恢复指定 RUN，远端确认单份任务认领后开工。页段协作者使用自己的 Boss 身份与 clone，读协调 RUN 下已公布的分工，只向自己的页段目录提交；整份任务由协调者认领、合稿和 `notes submit`。

每个 Boss 实际调用子代理完成原图识读、公式辨认、数学分析、保真转写、复习稿、疑字恢复、内容修订和独立审阅。调用时指定 `model="gpt-6.3-astra"`、`reasoning_effort="ultra"`、`fork_turns="none"`，在任务包写明原稿路径与哈希、物理页、整页和重叠分区图、工作目录、角色和交接位置。Boss 负责调度、切图准备、按页合稿、状态及推送，内容差异请子代理回原图裁决。先保存盲读原图观察，再让审阅代理对照已有稿件。实际作者、模型、推理强度、页区和提交号据实记录，旧稿缺身份依据时从原图独立复核后再采用。

每份保留逐页保真转写和可直接复习的学习稿，完成双向来源映射、全稿独立二读、同一冻结版三轮新代理全量终审和真实审计。原稿笔误留在保真转写，数学订正在学习稿原位置说明。学习稿按知识点的依赖顺序重排左右栏和跨页证明，不把逐页转写改标题就当作复习稿；逐条检查原页正文、两个栏位、旁注、图示和题目是否都有去向。正式输出的全部本地链接（图片和普通裁图链接）必须能打开，公式须能渲染；题解与原题相邻，原图证据与程序精确重画的讲解图分别标注。按页段推送断点并接着工作，完成后执行 `notes submit`；每次报告已做页区、有效审阅轮次、问题及提交号。

## 已认领任务，发给原对话或按原身份恢复

### 抽象代数 AA，协调 Boss

```text
你负责 AA《抽代》46 个物理页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md 和 tasks/AA.json。沿用 BossNotes-f35ab47a458d、RUN notes-339254a41fdb44d1；先同步并读取最新断点，保留已有 1–12、13–24、25–35、36–46 四段的真实作者记录。分别派 gpt-6.3-astra、ultra 子代理继续未完成的原图初读、数学分析和双稿，已有未证实身份的稿先独立核图。收齐四段后合稿，安排新代理全稿二读与三轮独立终审，审计和 submit 后推送。每完成一批即保存，不等我再催。
```

### 实分析 RA13，原协调 Boss

```text
你负责 RA13《实分析13》13 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md 和 tasks/RA13.json。恢复 BossNotes-71713b087320、RUN notes-24dd3ee92a424989；以最新远端冻结稿、页区证据和复核记录为断点，核对当前正文哈希及有效终审轮次。由 gpt-6.3-astra、ultra 新子代理处理确需回原图的差异和数学证明，修订后按同一版重新累计三轮独立全稿终审。核齐审计并执行 notes submit，分批推送，报告真实进度。
```

### 交换代数 CA07，原协调 Boss

```text
你负责 CA07《交换代数7》8 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/CA07.json 和 work/notes-f86b97e0dd5e406a 下的现有交接。恢复 BossNotes-2ff3215d6446、原 RUN notes-f86b97e0dd5e406a。先核实旧的固定审阅身份和冻结版本；无法续接的审阅证据由实际新启动的 gpt-6.3-astra、ultra 子代理从原图完整重做，并真实更新参与和审计记录。逐页修复、冻结、完成当前版有效复核、真实审计和 notes submit，分批推送。
```

## 交换代数新任务

### CA09

```text
你负责 CA09《交换代数9》6 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/CA09.json。独立 clone 绑定 Boss-CA09，创建或恢复 RUN notes-ca09-team，显式 notes claim notes-ca09-team --note CA09。由 gpt-6.3-astra、ultra 子代理完成原图六区识读、两份正文、数学分析和来源映射，另派新代理全稿二读及三轮终审。审计、submit 并推送到验收完成。
```

### CA10

```text
你负责 CA10《交换代数10》6 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/CA10.json。独立 clone 绑定 Boss-CA10，创建或恢复 RUN notes-ca10-team，显式 notes claim notes-ca10-team --note CA10。由 gpt-6.3-astra、ultra 子代理完成原图六区识读、两份正文、数学分析和来源映射，另派新代理全稿二读及三轮终审。审计、submit 并推送到验收完成。
```

### CA11

```text
你负责 CA11《交换代数11》11 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/CA11.json。独立 clone 绑定 Boss-CA11，创建或恢复 RUN notes-ca11-team，显式 notes claim notes-ca11-team --note CA11。把 1–6、7–11 页交给 gpt-6.3-astra、ultra 子代理首读并互核跨段证明；再用新的独立代理完成全稿二读与三轮终审，审计、submit 并推送。
```

### CA12

```text
你负责 CA12《交换代数12》5 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/CA12.json。独立 clone 绑定 Boss-CA12，创建或恢复 RUN notes-ca12-team，显式 notes claim notes-ca12-team --note CA12。派 gpt-6.3-astra、ultra 子代理按原图全页和六区完成双稿、补证、来源映射，安排全稿独立二读与三轮终审，审计、submit 并推送。
```

## 新增实分析与多项式

### RA14

```text
你负责 RA14《实分析14》8 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/RA14.json。独立 clone 绑定 Boss-RA14，创建或恢复 RUN notes-ra14-team，显式 notes claim notes-ra14-team --note RA14。由 gpt-6.3-astra、ultra 子代理按原图完成保真转写、完整复习稿、证明补足和来源映射，另派新代理全稿二读与三轮终审，审计、submit 并推送。
```

### RA15

```text
你负责 RA15《实分析15》，原 PDF 5 页和 input/teacher/RA15/ 的 16 张部分黑板照片。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/RA15.json 和来源目录。独立 clone 绑定 Boss-RA15，创建或恢复 RUN notes-ra15-team，显式 notes claim notes-ra15-team --note RA15。派 gpt-6.3-astra、ultra 子代理分别识读 PDF 和按登记顺序识读黑板照片，再核对重叠、补充与缺拍范围；保存两份正文及每张照片的定位，安排全范围独立二读、三轮终审和审计。submit 并推送。
```

### POLY

```text
你负责 POLY《多项式》15 页。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/POLY.json。独立 clone 绑定 Boss-POLY，创建或恢复 RUN notes-poly-team，显式 notes claim notes-poly-team --note POLY。派 gpt-6.3-astra、ultra 子代理分读 1–8 和 9–15 页，核对接缝后合稿；另派新代理全稿二读及三轮终审，审计、submit 并推送。
```

## 点集拓扑 PT，三位 Boss 共用 RUN notes-pt-team

### PT-A，协调与第 1–21 页

```text
你是 Boss-PT-A，负责《点集拓扑》62 页的协调和物理页 1–21。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/PT.json。独立 clone 绑定 Boss-PT-A，创建或恢复 RUN notes-pt-team，显式 notes claim notes-pt-team --note PT 并推送认领与三段分工 1–21、22–42、43–62。立即派 gpt-6.3-astra、ultra 子代理读本段并保存双稿与来源。接收 B、C 段后核对 21→22、42→43 页接缝和原图，统一合稿；由新的代理全稿二读与三轮终审，审计、submit 并推送。
```

### PT-B，第 22–42 页

```text
你是 Boss-PT-B，只负责《点集拓扑》物理页 22–42。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/PT.json。独立 clone 绑定 Boss-PT-B；协调 RUN 固定为 notes-pt-team。确认远端任务由 Boss-PT-A 认领后，从独立 clone 派 gpt-6.3-astra、ultra 子代理读全页及六区，边界参考第 21、43 页。只把双稿、来源、疑字依据和跨页交接推送到 work/notes-pt-team/notes/PT/parts/p022-p042/，回报实际代理身份与提交号；整稿由 A 负责。
```

### PT-C，第 43–62 页

```text
你是 Boss-PT-C，只负责《点集拓扑》物理页 43–62。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/PT.json。独立 clone 绑定 Boss-PT-C；协调 RUN 固定为 notes-pt-team。确认远端任务由 Boss-PT-A 认领后，派 gpt-6.3-astra、ultra 子代理读全页及六区，边界参考第 42 页。只把双稿、来源、疑字依据和跨页交接推送到 work/notes-pt-team/notes/PT/parts/p043-p062/，回报实际代理身份与提交号；整稿由 A 负责。
```

## 标准型基础 LA-CANON，两位 Boss 共用 RUN notes-la-canon-team

### LA-CANON-A，协调与第 1–14 页

```text
你是 Boss-LA-CANON-A，负责《标准型基础》28 页的协调和物理页 1–14。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/LA-CANON.json。独立 clone 绑定 Boss-LA-CANON-A，创建或恢复 RUN notes-la-canon-team，显式 notes claim notes-la-canon-team --note LA-CANON，推送 1–14、15–28 两段分工。派 gpt-6.3-astra、ultra 子代理首读本段并保存双稿与来源；收 B 段核对第 14→15 页，合稿后另派新代理全稿二读与三轮终审，审计、submit 并推送。
```

### LA-CANON-B，第 15–28 页

```text
你是 Boss-LA-CANON-B，只负责《标准型基础》物理页 15–28。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/LA-CANON.json。独立 clone 绑定 Boss-LA-CANON-B；协调 RUN 固定为 notes-la-canon-team。确认 A 认领后，派 gpt-6.3-astra、ultra 子代理按全页与六区识读，参考第 14 页。只向 work/notes-la-canon-team/notes/LA-CANON/parts/p015-p028/ 推送双稿、来源和接缝，回报实际代理身份及提交号；整稿由 A 负责。
```

## 带度量的空间 METRIC，两位 Boss 共用 RUN notes-metric-team

### METRIC-A，协调与第 1–22 页

```text
你是 Boss-METRIC-A，负责《带度量的空间》44 页的协调和物理页 1–22。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/METRIC.json。独立 clone 绑定 Boss-METRIC-A，创建或恢复 RUN notes-metric-team，显式 notes claim notes-metric-team --note METRIC，推送 1–22、23–44 两段分工。派 gpt-6.3-astra、ultra 子代理先从原图独立核读本段，再对照 work/pilots/METRIC-p001-p003/ 的三页试稿；完成双稿与来源。收 B 段核对第 22→23 页，合稿后另派新代理全稿二读、三轮终审，审计、submit 并推送。
```

### METRIC-B，第 23–44 页

```text
你是 Boss-METRIC-B，只负责《带度量的空间》物理页 23–44。用附带 work.py 的 open --token-file 打开 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/METRIC.json。独立 clone 绑定 Boss-METRIC-B；协调 RUN 固定为 notes-metric-team。确认 A 认领后，派 gpt-6.3-astra、ultra 子代理按全页与六区读本段，参考第 22 页。只向 work/notes-metric-team/notes/METRIC/parts/p023-p044/ 推送双稿、来源和接缝，回报实际代理身份及提交号；整稿由 A 负责。
```

## DG 内容质量返工（已重开，接续原 RUN）

DG 已在 `ed830cd` 重开为 `claimed`，旧验收快照在 `tasks/DG.json`。旧学习稿主体按物理页照搬转写，左、右栏的证明与题解错位；部分 `\ne` 和 `\nabla` 被断行，第 2 页双曲曲线导数漏 `b/a` 系数，第 3 页 Frenet 矩阵订正在文末。旧稿有 68 张图片，但另有两处普通文字链接指向缺失裁图；返工清单和复查工具见 `work/notes-86e9d9c07ea94a6f/notes/DG/project/qa-rebuild/`。

### DG-QA，发给原协调 Boss-DG-A

```text
你负责已重开 DG《微分几何》的质量返工，沿用 Boss-DG-A 和 RUN notes-86e9d9c07ea94a6f。用附带 work.py 的 open --token-file 同步 work/notes，读 AGENTS.md、prompts/current-assignments.md、tasks/DG.json、旧验收和 qa-rebuild/README.md；确认远端仍是 claimed 后直接接续，不重复 reopen。三位实际 gpt-6.3-astra、ultra 子代理分别从原图核读 1–22、23–44、45–67 页，在 a/、b/、c/ 存重排稿、来源覆盖和精确 SVG。学习稿按概念依赖串起左右栏与跨页证明；各原式、旁注、图示、习题都保留，数学订正与题解就地蓝色说明，重画图与原图证据分开。核对 22→23→24 页证明、p2 双曲导数、p3 Frenet 矩阵、p46–47 长度推导和所有断行公式；保真转写只依原图修视觉错误。合稿检查所有普通链接和图片链接、全文公式与双向来源映射。重新冻结，派新代理全稿二读及同一版三轮终审，重建 ledger 和审计，更新 output/DG 后重新 notes submit；按页段分批推送，旧版哈希和检查点见 qa-rebuild/。
```
