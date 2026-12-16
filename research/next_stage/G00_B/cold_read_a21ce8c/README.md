# 准备数模经历时，能否把两校问的论文视为同一篇

本次试用者为 /root/cold_accept，未参与被测计分程序开发。**采纳复核版 [review/input](review/input)**。四篇自述中，能计题型的三条记录都来自同一人、两场面试。西电问数模论文的内容，山大问论文的主要工作和大创内容。作者有两次美赛及国赛经历，没有点明山大的论文是哪篇。两校各自都能准备作品概述，现有证据不能验证复用哪一篇，也不能计算这种准备对录取的影响。

## 实测和纠错

- [首读及手算](prior.md)和 [首次测量](input) 在运行前锁定。首跑先保存八件全输出的 SHA，再只读本轮 heldout。首跑摘录在 [first](first)，包含 41 条可回查的证据锚点。两种连接各自的四份清单都覆盖了已报的一类要求。全局第二项在明示口径选 I、含语境选 M。所有路线均回退。O+M 对 O+C 的已报覆盖差为 0，容许漏报的差为 −1 到 1。
- **主控在首跑后提出结果层级疑问，复核后改判。** 原表标题“参营优营”，西电另述最后放弃，山大只述面试感觉与老师反应，港中深写的是 offer。均不足以单独认定面试成绩。最初 CR01–04 写 pass，现记 ?，引文保留在 program_result。计分行中有同关结果的由明示 2、含语境 3 降为 0，真实场数由 2 降为 0。[复核覆盖表](review/coverage.csv)可查。重跑后 comparison、scores、pairs 三份完整输出分别与首跑逐字节一致。原始输入和初判未改。
- [三项事前列明的单项变化](changes.csv)均由原首稿各自重算，最后一行才是结局纠错后的主用值。强行认定同篇会多出一对，已报差 0，未报题型可使其相差 0 到 5 类。把上交的“和你做的项目有关”的算法当作作品本身的方法题，才会多出第二个来源族，O+M 相对 O+C 族等权差变为 1/2，漏报界仍跨零。只承认明问主要工作，不从“内容”推概述，则只剩一行可计。
- 问赛制、看证书、转抽题、主动展示优化算法都不等同于问作品实现。南科大帖的第一条评论属于另一方向、另一人。合并它会把另一人的在投论文并给题主。

## 实际接手范围与介入

开始于 a21ce8cab4d90bfb5cd08d02138442211f8b2b58，锁稿和首跑为 598ad7589a589e71eedb41791d8bc8d32b08b151，之间工具、开发输入及原始库无差异。run.json 的 base 是程序内置老版本号。Python 3.12.16，仓库内标准库脚本，未安装外部依赖。没有可核验的独立模型规格信息。

1. 先读根 AGENTS.md。G00_B 目录下直接读 README.md、prompts/10_COLD_START.md 都报 No such file or directory。自行定位 plans/next_work_20261214/package/prompts/10_COLD_START.md，主控协助定位工具目录。该版本 gate_joint 的使用说明是 INPUTS.md。读 DESIGN.md、INPUTS.md、run.py、leads.py、readlists.py 的加载与分族部分，执行 --help。只看过历史试验 README 的标题目录，未打开旧答案、first_outputs 或 results 内容。计分器自行加载开发集。
2. 先按作品词、面试词及问句在真实库试搜。第一批六篇由主控只判定已用。再用 [screen.py](screen.py) 屏蔽旧 B03 和 G00_B 非结果、非 first_outputs 的 PSV 中机器命中的来源族，排除质量表明确排除者。按作品相关词前后 35 字有“问”计次，得 144 篇候选。另做过“被问、问我、追问”及多面试段落检索，找同一人多场、同场多项和材料边界。主控再按 ID 去重，剔除已测的县域调研篇。未接收先验题型、算式答案或结局。未采第三方转述。
3. 在候选中定向选文，不是随机样本。四篇均曾出现在更早的宽表或事件数据中，本轮新的是 B03/G00_B 测量。逐篇读取输入相关原文，南科大三条评论全读。跨保 AI 长文回显中段曾截断，上交考核段落和作者背景完整可见。没有把不同平台的相似经历合并。[source.txt](source.txt) 依次记文章或评论 ID、族、既有宽表等标志、原库 SHA 和正文 UTF-8 SHA。
4. 原始计分命令一次成功。自写复核脚本先误用校验工作目录，随后以 splitlines 切分含特殊分隔符的 JSONL 导致 JSONDecodeError，均在复核脚本修正。改用仓库根目录校验依赖及逐行文件读取后，首跑、三项变化和纠错版均复算通过。

## 复算

从仓库根运行。输入在仓库内，新输出用独立临时目录。首跑实际目录为 ../cr_read.DJyYARnq，复算可任取新目录。check.py 验证锁稿、依赖、原文定位、完整输出哈希及所存摘录，并重做三种变化。需保留 a21ce8c 的 Git 对象来重放候选筛选。

```sh
d=research/next_stage/G00_B/cold_read_a21ce8c
python3 -B "$d/screen.py" --read ZH-67EB787AF1 XH-B7944BCD28 XH-904E2E1AC5 ZH-701715D033
scratch=$(mktemp -d)
python3 -B research/next_stage/B03/gate_joint/run.py "$scratch/full" --heldout "$d/input"
python3 -B research/next_stage/B03/gate_joint/run.py "$scratch/review" --heldout "$d/review/input"
python3 -B "$d/check.py" > "$scratch/changes.csv"
diff -u "$d/changes.csv" "$scratch/changes.csv"
```

接手文档建议补充从 ID 打开整串与校验正文的方法，说明作品的本场定位和跨场同一性需分别判断。另列一个“学校汇总表有成功标记，但面试没有单独成绩”的示例。后续若要检验改法能否迁移，需另选未教过答案、有多阶段结果的真实新题。
