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

RUN_ROOT父目录可以存在，unpack的input目录、每个结果目录/文件和缓存路径必须不存在；输入原件逐字节校验，方向脚本另核4项真实输入SHA。当前工作树有新修订时不得偷偷改回旧文件以通过校验；先在包内冻结原件重放，再为新版本另记脚本/输入和差异。归档提取到新目录，不覆盖当前仓库。

检索 `metrics.csv`、方向 `direction_probe.json` 和 `direction_strata.csv` 应分别与包内 measured/probe 的对应确定性文件相同；run.json的时间与环境字段不要求字节相同。工作量应得到2234正文、6254评论、3061413整串字符。方向基线18主体23人季231项；它只核算旧标签，不等于完成B02的真实专业裁决。

## A 的首次实际操作

现有工具在 `R/research/A/20261212_language_study/tools/`，完整说明在上级README_TOOLS。只做词法读取可先用标准库；near为字符近词，需要科学计算包；结构union还需RecordLinkage。不要把near称为语义嵌入。

```bash
REPO_ROOT="$RUN_ROOT/input/repository"
export A_SEARCH_DB="$RUN_ROOT/a-cache.sqlite"
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" build
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" search 导师 名额 --mask none --distinct-threads --limit 3 --origin guided
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" thread ZH-01FABC8710 --mask none
```

最后一串是本次词法搜索实测第2项；当前版本若排名变动，以实际返回thread_id回读，并记差异。该串已经公开回读，不能作独立新题。XH-46433E12F2仍是两波试读教学串，但不在这次前三命中里，不把另开教学串当实际命中回读。独立首读者不用包内probes.json或judge/leads.md选答案；新题要由非执行者记录暴露范围及屏蔽边界。

## 已完成两波试读怎样核对

`evidence/experiments/reading/reader/`有完整输入与两版本说明；`runs/U,V/`有首稿、展示记录和锁；`runs/judge/`有原文预判、参照核对、评分和散列。看这些文件可核判断与归属。重新调用LLM属于新运行，不能以查看旧稿冒充重新实验。不要运行prepare.py重建已冻结试验目录。

## 保留但不当作可迁移入口的旧脚本

reading中的scout/prepare/replay等开发诊断包含原工作区路径，保留为历史实跑原件；它们的输出与限制已归档，未经路径适配不能宣称可直接在新机器执行。当前三个可迁移入口由tools/replay.py明确调用，原版代码随包交付。后续若需重跑旧112题点诊断，按记录映射原review_workspace和输入；先另写适配版并核对结果，不覆盖冻结脚本。本轮冷接手针对本节公开的可用入口，不能推广为所有历史代码已恢复。

## 可选近词通道：实际接手失败后的独立缓存入口

第三批在上述build缓存上直接调用near，实际报缺manifest；随后enrich因本解释器缺RecordLinkage失败。两次错误保留在review/batch3_cold/optional。检索重放的临时分片会删除，不能拿它当长期缓存。本包新增near_only.py复用原shard逻辑，已在另一独立缓存实际成功，不构造结构关系。

```bash
python3 -B "$PLAN_ROOT/tools/near_only.py" "$REPO_ROOT/research/A/20261212_language_study/tools" "$RUN_ROOT/near.sqlite"
python3 -B "$REPO_ROOT/research/A/20261212_language_study/tools/corpus.py" --db "$RUN_ROOT/near.sqlite" search 导师 名额 --channel near --mask none --distinct-threads --limit 3 --origin guided
```

该冻结库实测1067来源737串；near不是AND，不从更多命中推出更好。这个专用缓存不能用于union/sorted/blocking；确需结构通道时按原README完整安装并另建缓存。

## 第三批新增B对象核算与原有内容入口

```bash
python3 -B "$PLAN_ROOT/review/batch3_math/check_targets.py" "$REPO_ROOT" "$RUN_ROOT/target-checks"
```

该标准库脚本给开发684行、旧粗码471行、旧双投231行、旧码外BC82五项候选情景，以及1502/571/336/115/26各比较范围、B03测量、B05两种总量和时点情景。它读取旧保存预测，不重训；不能将输出当新来源模型成绩。

B04两条可直接调用的旧内容线如下，输出仍使用新目录。

```bash
python3 -B "$REPO_ROOT/research/B/20261213_quant_study/final_conditions/evaluate.py" "$RUN_ROOT/rules"
python3 -B "$REPO_ROOT/research/B/20261213_quant_study/final_conditions/check.py" "$RUN_ROOT/rules"
python3 -B "$REPO_ROOT/research/B/20261213_quant_study/continuation/options_joint_next/run.py" "$RUN_ROOT/options"
python3 -B "$REPO_ROOT/research/B/20261213_quant_study/continuation/options_joint_next/check.py" "$RUN_ROOT/options"
```

以上均已由第三批真实重放。其余方法按本题需要调用，不安装全套作前置。B02条件模型源码入口是joint_followup/conditional/src/entryconditional/run.py，pyproject声明CLI为entryconditional，参数为仓库根和新输出；依赖与安装遵守该包pyproject/requirements。该旧CLI默认评分范围不能直接回答新的跨侧问题，先按B02新对象适配。本轮没有将其全量重新训练。

## 从旧证据找到当前主张的已跑示例

```bash
python3 -B "$PLAN_ROOT/tools/claim_lookup.py" "$PLAN_ROOT/evidence/experiments/reading/logs/claim_versions.json" 就业推荐表
```

结果应通过P03和K1.1定位到K1.2，而当前statement直接字面查找为false。P09应到K2.1。这是三版本已知例的小适配，不是生产级语义检索；只返回候选，旧证据不自动支持新版。项目正式主张表须以实际effective/status和分支规则确定当前版本，不能只取最大版本号。

## 已有冻结仓库、跳过解包时

如果已经有确认过版本的只读仓库，可直接设REPO_ROOT，不必重新解包；须先创建RUN_ROOT父目录，特别是独立near缓存。

```bash
REPO_ROOT="/实际冻结仓库路径"
RUN_ROOT="/实际可写新运行根"
mkdir -p "$RUN_ROOT"
```

之后按对应命令运行，缓存和结果各用未存在的路径。正常unpack会创建这一级父目录。第四批已验证跳过unpack且父目录不存在时near构建失败；按上面准备后独立命令成功。check_targets的确定性对照是review/batch3_math/verification目录九份文件，旧targets子目录不含后加的clock_check。

## 核对交付完整性

在任务包根运行 `sha256sum -c SHA256SUMS.txt` 可核对全部内容及FILE_MANIFEST。这个检查只验证文件完整性，不替代原文理解、实际运行或能力验收。部分冻结开发日志保留旧工作区绝对路径，路径映射与可迁移入口按HANDOFF和本页执行。
