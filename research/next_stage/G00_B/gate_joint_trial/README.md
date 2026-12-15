# 同作追问工具试用，两个新来源

两篇各有一次本人面试可记录。只有一篇明述本人被问及简历上的经历。两篇都无法指认被问的具体作品。首跑保存了这两个边界，没有产生同作比较。**不能从空分数推出清单等效。**

## 首次判读

Main 按标题提供两个 ID、工具路径、命令和允许空样本的说明，并提示检查题主与答主。执行席 `/root/stage_training` 做过这轮方法讨论和另外三篇原文的挑战，未编写计分工具。试用前读了 DESIGN、帮助和 run.py 的表头、校验及计分逻辑。源码中能看到个别已有场次的敏感性处理。未打开本轮开发和原验证输入表或得分。两个 ID 由 Main 指定，属于知情试用。没有人工提供这两篇的填表内容或结果。

只读查询 `data/current/current_fusion.sqlite` 的 `source_documents`，按 source_id 取 text、title、kind、thread_id 与 sha。两篇各仅有自身一条同串记录。全文分别为 1287、1290 字符。原文定位见 `first_run/evidence.csv` 的 T01、T02 共 15 个锚点及来源哈希。

| 场次 | 人物、材料与考核 | 可计与不可计 |
|---|---|---|
| T01 · ZH-E3C669C2AC | 本人补录进厦大夏令营。市场营销中英文合面，作者明述抓阄。学硕一词落在笔试，面试后与系主任交流。 | “比如”引出项目、建模与论文，缺乏本人哪件作品被实际问到的证据。题型未知，不能写成明确没问。群体录取回忆不给本人赋成功。 |
| T02 · ZH-3F3869E456 | 标题中的大三学生自述在北大夏令营被刷。正文是另一人向其提供建议。答主前夜把实习写入简历，次日被问在美国的经历，起初结巴，获鼓励后逐渐自然。 | O 是确实发生的经历概述题。exposure=1 仅指材料中已有此条，未证明老师读过它。实习名没有指认具体作品或本人分工，故 link=unclear，action=?。专业题回答模板不能转成实问。学校、轮次和失败均不能从标题移给答主。 |

两篇都没有考前已知的分场安排证据。T02 证明了前夜改简历的相对时间，不能据此补全实习操作、排名、六级、论文或通过情况。把“实习经历”也纳入作品会改变研究对象。若单独研究简历条目与英语问答，可使用 T02 检查考生对新条目的准备及回答困难，仍缺第二场与考核结果。

## 命令及首次输出

从仓库根运行。首次连读说明与源码时界面截断，分段查看后完成填表。帮助只列出目录参数，列名、类别和证据角色从源码确认。首次计分退出码 0，运行期间没有修表、重试或请求协助。`first.sha256` 在首跑前生成，文件本身摘要为 `0c60852fd33f84012ddd78726efd37245fe65a53c088a5940544d524825c9e37`，另存于 `first_run/run.json`。

```bash
p=research/next_stage/G00_B/gate_joint_trial
python -B research/next_stage/B03/gate_joint/run.py --help
# 首次手工填表后锁定，复跑用下方校验命令
(cd "$p" && sha256sum observations.psv profiles.psv evidence.psv > first.sha256)
python -B research/next_stage/B03/gate_joint/run.py "$p"/first_run --heldout "$p" > "$p"/attempt1.log 2>&1
echo "exit=$?" >> "$p"/attempt1.log
```

工具会同时写出开发记录。此次只看 `cohort=heldout` 及本次两个 gate。exact 与 supported 各记 2 场、0 场连接、0 场同作可评分、0 对。八条清单对照的观测指标和差值均为空。结果符合事先人工裁决。程序核对了引文唯一性，**人物和作品关系仍由使用者判断**。这次只检验输入和排除边界，G00_B 的整体能力、独立正例评分与扩量待另验。下一次应给同一作者至少两场明确提及同一作品的新原文，先锁定个人行动、问法、作答与结果，再独立手算一组已报覆盖及缺失上下界核对工具。

复跑用新目录，保留首份文件。首次调用后，主会话给同一场的多个作品记录补了场次键，增加按场去重后的覆盖量，并写了输入说明。用现行版重跑相同输入，两条边界、空分数和全部引文与首跑一致，统计表增列。`main_replay.json` 留差异。若需逐字节恢复首跑程序，在隔离副本用 `git apply --unidiff-zero` 对 `run.py` 应用 `first_run/restore_engine.patch`，其SHA已核至 `first_run/run.json`。

```bash
p=research/next_stage/G00_B/gate_joint_trial
(cd "$p" && sha256sum -c first.sha256)
python -B research/next_stage/B03/gate_joint/run.py "$p"/replay --heldout "$p"
diff -q "$p"/first_run/evidence.csv "$p"/replay/evidence.csv
diff -q "$p"/first_run/comparison.csv "$p"/replay/comparison.csv
```
