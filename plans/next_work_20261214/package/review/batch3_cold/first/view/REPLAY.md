# 运行与重放入口

## 环境

标准库重放使用Python 3.12。字符扫描、方向比较和原稿查看不需下载模型。检索重放另需numpy 2.3.5、scipy 1.17.0、scikit-learn 1.8.0及支持FTS5 trigram的SQLite；本次实际SQLite为3.55.0。这些是实跑版本，不声称其他版本必不兼容。

先设两个真实路径：任务包根 `PLAN_ROOT`，新输出目录 `RUN_ROOT`。变量只是示例名字，不使用HOME等系统变量。下面假定已在任务包根打开终端，可直接按实际目录填写RUN_ROOT。

```bash
PLAN_ROOT="$PWD"
RUN_ROOT="/你的可写目录/college-plan-check"
python3 -B "$PLAN_ROOT/tools/replay.py" unpack --out "$RUN_ROOT/input"
python3 -B "$PLAN_ROOT/tools/replay.py" workload --repo "$RUN_ROOT/input/repository" --out "$RUN_ROOT/workload.json"
python3 -B "$PLAN_ROOT/tools/replay.py" direction --repo "$RUN_ROOT/input/repository" --out "$RUN_ROOT/direction"
python3 -B "$PLAN_ROOT/tools/replay.py" retrieval --repo "$RUN_ROOT/input/repository" --out "$RUN_ROOT/retrieval"
```

所有输出必须不存在；输入原件逐字节校验，方向脚本另核4项真实输入SHA。当前工作树有新修订时不得偷偷改回旧文件以通过校验；先在包内冻结原件重放，再为新版本另记脚本/输入和差异。归档提取到新目录，不覆盖当前仓库。

检索 `metrics.csv`、方向 `direction_probe.json` 和 `direction_strata.csv` 应分别与包内 measured/probe 的对应确定性文件相同；run.json的时间与环境字段不要求字节相同。工作量应得到2234正文、6254评论、3061413整串字符。方向基线18主体23人季231项；它只核算旧标签，不等于完成B02的真实专业裁决。

## A 的首次实际操作

现有工具在 `R/research/A/20261212_language_study/tools/`，完整说明在上级README_TOOLS。只做词法读取可先用标准库；near为字符近词，需要科学计算包；结构union还需RecordLinkage。不要把near称为语义嵌入。

```bash
REPO_ROOT="$RUN_ROOT/input/repository"
export A_SEARCH_DB="$RUN_ROOT/a-cache.sqlite"
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" build
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" search 导师 名额 --mask none --distinct-threads --limit 3 --origin guided
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" thread XH-46433E12F2 --mask none
```

最后一串是本包已经公开的教学/回看来源，不能作独立新题。独立首读者不用包内probes.json或judge/leads.md选答案；新题要由非执行者记录暴露范围及屏蔽边界。

## 已完成两波试读怎样核对

`evidence/experiments/reading/reader/`有完整输入与两版本说明；`runs/U,V/`有首稿、展示记录和锁；`runs/judge/`有原文预判、参照核对、评分和散列。看这些文件可核判断与归属。重新调用LLM属于新运行，不能以查看旧稿冒充重新实验。不要运行prepare.py重建已冻结试验目录。

## 保留但不当作可迁移入口的旧脚本

reading中的scout/prepare/replay等开发诊断包含原工作区路径，保留为历史实跑原件；它们的输出与限制已归档，未经路径适配不能宣称可直接在新机器执行。当前三个可迁移入口由tools/replay.py明确调用，原版代码随包交付。后续若需重跑旧112题点诊断，按记录映射原review_workspace和输入；先另写适配版并核对结果，不覆盖冻结脚本。本轮冷接手针对本节公开的可用入口，不能推广为所有历史代码已恢复。
