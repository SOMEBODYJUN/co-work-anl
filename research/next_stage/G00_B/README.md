# Work B 独立接手入口

从一篇尚未判过的原文出发，复现一次面试备考清单比较。先读[任务](../../../plans/next_work_20261214/package/prompts/10_COLD_START.md)、[计分规则](../B03/gate_joint/DESIGN.md)和[输入格式](../B03/gate_joint/INPUTS.md)。用正文和对应串评论独立判定，记录检索条件与已接触来源。旧候选名单、曾展示原文、已有逐场编码三类曝光分别记录。按来源 ID 查重时只看命中状态，首稿锁定前不要打开旧答案、结果或验收报告。

从仓库根创建独立输入、输出目录。输入在仓库内是当前计分程序的要求。新目录不需要改原版程序、历史结果或其他人的工作。

```sh
J=research/next_stage/B03/gate_joint
G=research/next_stage/G00_B/new_material_trial
TRIAL=$(mktemp -d ./b03-cold.XXXXXXXX)
mkdir "$TRIAL/input"
for table in observations profiles evidence shared_sessions; do
    head -n 1 "$G/first_outputs/input/$table.psv" > "$TRIAL/input/$table.psv"
done
```

保存首次假设和手算预期。按[输入格式](../B03/gate_joint/INPUTS.md)填写三份表。有多个作品共用一场才填 `shared_sessions.psv`。只看到整轮通过、团队分或考官追问时，把相应的个人单关结果、作品身份、作答和考前通知分别留证。合述两场保留两场记录与合述证据，按实际可定位的具体题计分。

```sh
sha256sum "$TRIAL"/input/*.psv > "$TRIAL/first.sha256"
python3 -B "$J/run.py" "$TRIAL/run" --heldout "$TRIAL/input"
for file in coverage comparison scores pairs; do
    grep -E '^heldout,|,heldout,' "$TRIAL/run/$file.csv" || true
done
```

先核实可评分场次和来源分母，再对照自己的手算。计分把据报命中的题型与可能漏报的题型分别输出。没有可评分行时保留空均值。记录任何错误、修订、需他人介入之处和修改后另一次调用。首次输入与输出一并保存。检验完成后看[验收记录](ACCEPTANCE.md)并交出可复算的新记录。
