# A 独立接手复验

按 [原任务入口](entry.md) 的操作与共同背景开展另一道新题。种子改为 `ZH-C2FAAF586E`，正文原件 SHA 为 `2b68ff1226af4f77bec62cb14c31c7b50c239d446ff3afeb76eff55fddbac881`。原入口的第一题及其研究答案已保存在原位置。排除名单只用于筛除后续候选。

| 禁止作为追加回读的来源 |
| --- |
| ZH-B9DCEB9556 |
| TI-70DBCC23E5 |
| ZH-7A765383E4 |
| ZH-0A6F611BD9 |
| ZH-DCD3A8A8A4 |

从 Git 仓库根运行，每位执行者取得一个新缓存目录。

```sh
A_CACHE_DIR=$(mktemp -d ../a-g00-cache.XXXXXXXX)
A_CACHE="$A_CACHE_DIR/corpus.sqlite"
A_TOOLS=research/A/20261212_language_study/tools
python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" build
python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" thread ZH-C2FAAF586E --mask none
```

先锁定种子全读和自主问题，然后实查最多三串、10,000字。工作焦点依原文选择，交付对制度、申请或选择的具体认识及证据边界。若材料只够形成条件问题，保留问题与已经做过的查证。写入 `research/next_stage/G00_A/first_outputs/retest/`，保留首稿、散列、检索记录、回读量和可使用的结果。记录入口问题及主控介入。
