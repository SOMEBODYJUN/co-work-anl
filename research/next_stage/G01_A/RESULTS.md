# A 全库工作进度

A01 从已完整处置的 48 串继续。第一窗新增 32 串已双路通读、锁稿并作逐串比较，另有 10 串做了定向原文处置。按来源 ID 去重，当前共 90 个完整处置。现行准备说明有 18 个知识条目。B 对本线新回复有单独采用状态。

| 覆盖状态 | 截至第一窗 |
| --- | ---: |
| 当前完整处置 | 90 |
| 已找到逐串历史研究，待与当前用途对照 | 139 |
| 其余待处理 | 2,005 |
| 采集范围 | 2,234 串，6,254 条评论 |

[覆盖表](coverage_release.csv)逐串给出指纹与已有读稿。历史去重包括三轮语言阅读、V5-p2 以及 72 篇独立读与融合产物。只把现行 A01 有实际处置的完整条目计入第一行。标题或正文空的 8 串均已读所存评论，只有标题的仍留缺件状态；不由缺文推零信息或虚填图片内容。

## 第二窗结果

双路完成 48 串，与此前补查重叠 1 串。现行完整处置 137 串，历史读稿待对照 139 串，其余待处理 1,958 串。现行知识有 20 条。复核路由会留下 12 串，本次仍然回读全窗。优营权益与确认、后续报名与候补、导师考核路径、名额获知时间和英文材料考法已进入准备说明。第三窗测试评论密集来源和更长的材料。 [第二窗锁稿、裁决与写回](batch_reports/w02/RESULTS.md)

## 第一窗结果

外校反馈、校内资格和能否补救已分开记录。新条目会在决定退出备选前核两端截止。选导师时则核出组内接触在院系筛选之前或之后的两种真实路径。英语新增了报名时能否提交成绩这一项，以及定稿后试讲突然加进简历的经历。改纲案例已用来核书目、样题与旧题适用范围。[准备说明](../A01/consumers/current_preparation.md)

全量复核未发现未选六串发生会改变本次用法的首读错用。仍发现首读和独立稿共同省略了会影响解释的细节。实际复核全窗，范围有限。[具体对照](batch_reports/w01/RESULTS.md)

## 运行

在仓库根执行，重建到新路径后比对。

```sh
D=research/next_stage/G01_A
python -B "$D/coverage.py" > ../coverage_replay.csv
cmp "$D/coverage_release.csv" ../coverage_replay.csv
python -B "$D/review_window.py" "$D/batch_reports/w01" > ../w01_routes_replay.csv
cmp "$D/batch_reports/w01/routing.csv" ../w01_routes_replay.csv
python -B "$D/review_window.py" "$D/batch_reports/w02" > ../w02_routes_replay.csv
cmp "$D/batch_reports/w02/routing.csv" ../w02_routes_replay.csv
python -B research/next_stage/A01/knowledge.py > ../preparation_replay.md
cmp research/next_stage/A01/consumers/current_preparation.md ../preparation_replay.md
```
