# 公开七步之外的实际调用

以下是本席做的额外测试。第一个原命令序列都成功，见上级 log 目录。不要在已有输出上重跑。完整额外命令和错误保留在 calls.tsv、try.sh、link.sh 与对应的 .err 文件。两条失败均为本地扩展使用，非七步失败。

## 为当前环境单建近词缓存

在本席目录，用已经解出的仓库，另选未使用的缓存名。

```bash
TOOLS="$PWD/run/input/repository/research/A/20261212_language_study/tools"
NEW_DB="$PWD/run/another-near.sqlite"
python3 -B optional/near_only.py "$TOOLS" "$NEW_DB"
python3 -B "$TOOLS/corpus.py" --db "$NEW_DB" search 导师 名额 --channel near --mask none --distinct-threads --limit 3 --origin guided
```

这段本地适配直接调用原工具的 build、shard 和 signature，沿用包内知情检索脚本的近词分片流程。near 使用的依赖已存在。脚本拒绝占用已有路径，不改变原件。它只供近词、字面和普通同作者查询，结构 union、blocking 和 sorted 仍需按原 README 安装并在全新缓存上另跑 enrich。enrich 如果在建立 .extra 后中断，直接重试旧路径会撞上已有目录。保留失败现场，用另一个新路径恢复。

首次在仅有 build 的缓存上直接搜 near 报错，随后试 enrich，当前解释器缺 recordlinkage。额外脚本成功建专用分片，guided 近词命中1067来源737串，前3项是“换导师”“换导师”“好导师”，一项也未直接展示“名额”。这与字面合取的199来源196串用途不同。只看了三项片段，未作相关性判定。没有从网络安装依赖。

## 实际同作者候选回读

原字面检索的第2串用原工具 --seed 命中1个同作者候选。原命令在 try.sh，回读在 link.sh。两串均有正文且无采集评论。validate_link.py 逐段回到原始 articles.jsonl 核对，结果见 validation.json。

ZH-01FABC8710 第474行 text[958:1215] 与 ZH-06E17F9CC0 第523行 text[224:488]，天津大学与中科大两段去空白后252个字符逐字一致。保留两处定位，对此经历只给一次来源支持，不能把同学写进作者的结果。后篇 text[955:1065] 另建议有实力者可以在春季和夏令营时分别联系。该建议可以形成核查时点的候选问题，不能转写成作者曾按此做或因此获得机会。这样既避免重复计数，也保留了后篇的额外信息。

以上是导引查询后的定向回查，未核实全项目新颖性，未执行正式写回或入算。没有改动已锁的 first/guided.md。
