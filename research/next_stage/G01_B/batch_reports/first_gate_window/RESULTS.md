# 新增三份材料可核四场，作品备考计分零场

这一窗只扩展已经过独立接手的单场编码与结果层级检查。用冻结的已编码正文 ID 和一条近邻查询扫了 2,234 篇正文，得 13 个待查来源。定向回读三篇自述及其三条采集评论，选材强调作品、题型和结果能否定位。余下 10 篇按标题及命中语境逐串处置，含统考、求职、评委通用建议和多校合述。原文位置见[排除表](excluded.psv)。这 10 篇没有可纳入本窗的具体推免作品关卡。检索命中不能估计覆盖率，不能把三篇当代表性抽样。

| 来源 | 可核的真实观察 | 缺口 |
| --- | --- | --- |
| ZH-1FB52A56B3 | 浙大夏营确实参加面试，后来获优营 | 文末问项目的段落不指明哪场，无法填浙大的追问、作品和个人面试结果 |
| ZH-1339832528 | 华师预推有笔试和面试，招考面试问本人简历项目 | 未指明作品及问题，无独立口试成绩。保留原文「华师」，不强展开学校 |
| ZH-4FFB2EF183 | 复旦两个面试组分别考矩阵证明、英文介绍与有向图 | 是当次抽题。本人提到整体通过，两个面试组均缺个人单组结果 |

复算有四行、四场、三来源。两场有具体任务，均为复旦的当场试题。作品定位、作品题计分和个人独立结果均为零。可计分行数为零的八个比较均应为空，无备考清单优势。两路判读一致。另一席 /root/opportunity_finish 未见本批输出而回读这三份材料与 3 条评论，复核确认未具名面试项目、复旦个人抽题和项目总结果各属不同层次。

从仓库根运行。区分本窗输出与工具包含的开发输出。

```sh
D=research/next_stage/G01_B/batch_reports/first_gate_window
OUT=$(mktemp -d)
python3 -B "$D/screen.py" > "$OUT/candidates.csv"
cmp "$D/candidates.csv" "$OUT/candidates.csv"
python3 -B research/next_stage/B03/gate_joint/run.py "$OUT/trial" --heldout "$D/input"
cmp "$OUT/trial/run.json" "$D/results/run.json"
for file in coverage comparison matrix; do
    awk 'NR==1 || /(^|,)heldout,/' "$OUT/trial/$file.csv" > "$OUT/$file.csv"
    cmp "$OUT/$file.csv" "$D/results/$file.csv"
done
awk 'NR==1 || /^W0[1-4],/' "$OUT/trial/evidence.csv" > "$OUT/evidence.csv"
cmp "$OUT/evidence.csv" "$D/results/evidence.csv"
```

[全查询结果](candidates.csv) · [本窗逐关矩阵](results/matrix.csv) · [原文位置](results/evidence.csv)
