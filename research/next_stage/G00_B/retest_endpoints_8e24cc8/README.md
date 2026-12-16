# 换题验证单关结果能否独立判定

同一试用者 /root/cold_accept 依据上一题复核意见，换用 XH-C56EFBBF74《26保研经验分享》。问题是**前关通过、后关落选，以及另段出现学校 offer 时，两次面试各能确认什么**。首判见 [prior.md](prior.md)，首跑实值在 [matrix.csv](matrix.csv)。

| 场次 | 本人所述 | 保留的单关结果 |
|---|---|---|
| 中科院数学所入营线上面试 | 明说通过，随后被笔试淘汰，未进入后续面试 | pass |
| 武大数统院夏令营面试 | 专业只问一题复分析，未给题干和作答。另段提到武大 offer，预推免另有评分规定 | ? |

两场都没有可定位作品。两个口径均观察到 2 行，计分行和配对均为 0。逐项核对 7 个引文定位、8 个分组比较的空均值和空差界，符合手算。原始矩阵保留一个 pass，因此可评分且有结果为零不能解释为无人通过。此次支持在新题上区分录取阶段，不能验证备考效果或同作连接。

开工和锁稿时版本 8e24cc8，Python 3.12.16。读新 G00_B 入口，沿用已读的冷启动要求和 B03 的 DESIGN、INPUTS。从原库搜面试、笔试通过及未进入下一关等表述，再以 [source.py](source.py) 的收紧条件核查，候选 2 篇。该篇在早期 v1 清单中，曾否出现在先前批量检索回显无法排除。这次第一次定向读全文，串内无评论。仅机器核对 B03/G00_B 历史非 results 的 PSV 来源族是否命中，未读旧判读内容。主控指明复测的错误类别，未给来源、答案或运行救援。初探正则有转义警告，收紧检索脚本已消除。计分和复核均一次通过。

从仓库根运行。首次输出仅取本题行，完整运行的八件文件以 full.sha256 校验。run.json 的 base 为原程序固定的开发版本。 历史候选检索依赖锁稿时的 Git 提交；只有当前提交的浅检出可用保存的 source.txt 查看当时筛选结果，并直接运行以下其余计分与校验命令。

```sh
d=research/next_stage/G00_B/retest_endpoints_8e24cc8
scratch=$(mktemp -d)
python3 -B "$d/source.py" --read
(cd "$d" && sha256sum -c pre_run.sha256)
python3 -B research/next_stage/B03/gate_joint/run.py "$scratch/retest" --heldout "$d/input"
manifest="$PWD/$d/full.sha256"
(cd "$scratch/retest" && sha256sum -c "$manifest")
python3 -B "$d/check.py" "$scratch/retest"
```
