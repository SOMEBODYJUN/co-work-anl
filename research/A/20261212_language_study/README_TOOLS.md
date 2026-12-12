# Work A 原文检索与候选连接

从仓库根运行。在仓库外新建目录，避免提交缓存。下列命令使用工作环境 Python 3.12.16、SQLite 3.53.1（需 FTS5 trigram）。字面、整串和作者键只需标准库。全功能复建沿用本环境的科学计算包，下方固定安装新增包，完整实测版本见 `tools/requirements-tools.txt`。

```sh
R=research/A/20261212_language_study
S=$(mktemp -d ../a-search.XXXXXXXX)
export A_SEARCH_DB="$S/all.sqlite" PYTHONDONTWRITEBYTECODE=1
python -m venv --system-site-packages "$S/v"
P="$S/v/bin/python"
"$P" -m pip install --disable-pip-version-check --only-binary=:all: recordlinkage==0.16 pytest==8.4.2 jellyfish==1.2.1 --report "$S/install.json"
"$P" "$R/tools/corpus.py" build
"$P" "$R/tools/corpus.py" enrich
"$P" "$R/tools/corpus.py" search 数学专业夏令营经历 --scope title --limit 1
"$P" "$R/tools/corpus.py" search 数学专业夏令营经历 --scope title --channel near --limit 2
"$P" "$R/tools/corpus.py" search --seed ZH-52B17682D8
"$P" "$R/tools/corpus.py" search --seed ZH-52B17682D8 --channel union
"$P" "$R/tools/corpus.py" thread ZH-6EE06AADEA
"$P" "$R/tools/measure_tools.py" "$A_SEARCH_DB"
```

全新 Python 环境无上述基础包时，用 `"$P" -m pip install --only-binary=:all: -r "$R/tools/requirements-tools.txt" --report "$S/install.json"` 替代安装行。换新缓存路径可重建。开发时 search/thread 默认 `--mask holdout`，屏蔽 24 个输入所在的完整来源族（34 篇、103 评论），`--mask future` 连 dev2 一起屏蔽（78 篇、220 评论）。依抽样脚本从同平台同键、非空正文去空白完全相同的传递闭包计算。屏蔽在输出和分页前，索引、BM25 统计、排序邻域使用全库无监督信息，属于传导式检索。冻结后获准全库回读可用 `--mask none`。近重复或跨键联系仍需研究者识别。

## 如何读结果

- `search 词1 词2` 默认同一 source 全命中，可用 `--any` 取并集、`--kind article|comment`、`--scope title|text`。三字以上用 FTS5 trigram 和 BM25，再逐字段原样核对，短词必要时扫描。区分大小写。每词每字段取首次命中，`field[start:end]` 是原始 Python 字符切片。sha 沿用原件字段，不能当作正文单独的 SHA。thread 接正文或评论 ID，返回整串现存正文和评论，保留文件次序；采集的评论作者标志均为空。
- `--channel near` 用 256 字重叠 32 字的片段和字符二、三元组 HashingVectorizer 余弦，取每来源最高分且至少连续两字相同的片段，给最长共享原文锚点。多词以空格拼接，不做 AND。哈希碰撞、通词、短标题都可能影响排序。它不能直接理解同义或反例，研究者应主动改写问题。用 `--origin reader` 或 `--origin guided` 标明查询来源，后续追查用 `--parent 前次查询编号`，自行保留输出、回读与修订。用 `--limit`、`--offset`、`--distinct-threads` 控制回读预算。
- `search --seed ID` 默认同平台同正文作者键，评论 ID 先定位所属正文。实名和账号哈希不作为字段输出。原文按原样返回，引用时继续保护匿名。超过 20 篇的键禁用，当前单一高频键关联 102 篇，舍弃 5,151 对，保留 1,114 对。阈值是防止大块淹没的经验选择，也可能漏掉真实续篇。缺键 89 篇。SQL 结果与实际 Block 逐对相符。
- `--seed ID --channel blocking` 并入规范标题（NFKC、casefold、保留字母数字，至少 4 字）和去空白正文（至少 20 字）完全相等，`sorted` 按规范标题不同值相邻 ±2，`union` 合并并保留渠道。结构候选仅有字段依据，无虚构引文坐标。同键可能包括售题帖，不能自动推定同人或本人申请。继续用 thread 原文与新问题裁决。

## 上游和核验

```sh
C=b93d97641952f8c85106be5794ca93b1f1298fbc
curl -fsSL https://api.github.com/repos/J535D165/recordlinkage/git/ref/tags/v0.16
curl -fsSL "https://codeload.github.com/J535D165/recordlinkage/tar.gz/$C" -o "$S/rl.tar.gz"
echo "fd54198549d84cb586665ce58c4c548bcd282c97e30fe295ea2761591bb7c70b  $S/rl.tar.gz" | sha256sum -c -
tar -xzf "$S/rl.tar.gz" -C "$S"
"$P" "$R/tools/verify_upstream.py" "$S"
```

本轮取得固定提交归档并核对 GitHub v0.16 标签。安装官方 wheel，43 个发布模块及 CSV 与源码一致，两个内部测试按 MANIFEST 排除。BSD-3-Clause 原件见 `tools/LICENSE.recordlinkage`。上游无改动，直接运行 FEBRL4 连接、FEBRL3 去重确定性原例和索引测试 113 项，通过日志及散列见 `logs/tools/upstream.log`。仅适配 Block、SortedNeighbourhood，不移植原例分类决策。

`logs/tools/{build,enrich}.json` 记录实建，`outputs/tools/*example.json` 为教学示例。全库 2,234 正文、6,254 评论原样逐条比对，10 项字面查询与直接扫描相符。结构候选 5,842 对（精确 1,257、排序 4,786、交集 201）。教学种子按标题字面漏资料分享，近似排第 2，却返回 989 个非种子候选。这里是已暴露教学对照，未测独立语义准确率。

`outputs/tools/measurements.json` 记录实跑增量。按文章 ID 散列分批，明确把教学资料分享留作新增、另三篇置旧批。新增 152 正文、679 评论。仅追加 FTS 和新稀疏分片，老分片字节不变。重读结构列、更新键序，仅生成新旧及新新配对，复查旧候选后撤下 301 条过窗边。增量约 0.375 秒，不含准备拆批与独立对照。四类边集和 4 个词各两种查询的来源、分数、定位均与全建相符。教学资料由缺席变为结构第 2。模拟限定同一冻结库，只测追加，不能代替真实未决问题的语义回读或外部新库更新。

执行者 `/root/a_tools_recovery2`。本次首个记录时刻 2026-12-12 11:32:43 UTC，详见原例和测量时间。阅读仓库规则、01 主文、READING_REVIEW、交接及决策、四操作、本轮协议与选样代码、上游索引和原例，原库程序建索引与对账，未读留出材料进行调参。缓存实际位于仓库外同级 a-tools。上述为开发者自测，平台 token 和金额不可见，独立使用另记。

## 独立使用发现后的遮罩修复

独立使用者按事前哈希建立1486篇旧批时，原本应屏蔽的55篇在场成员中旧算法只屏蔽53篇。原因是仅在部分缓存重算来源族，缺失桥接使两篇漏出。使用者未读取漏遮正文，先冻结全库集合做包装防护。旧版实测与源码SHA见logs/tool_user/future_mask_audit.json。

当前core的masked_threads改为由冻结全量articles及materials计算闭包，部分缓存仅决定成员是否在场，不改变族边界；API签名及原缓存schema兼容。只调整实验输入隔离，不改变候选算法。真实旧批回归见outputs/tools/mask_regression_v2.json及tools/check_mask_regression.py，两条原漏遮thread均被拒绝，分页前检索过滤复核通过。源文件SHA不符时拒绝计算，不静默使用其他版本。独立原实验固定旧源码快照，其包装与结果不回写成新版表现。

## 可选整串查询与语言对照成本

新增 `tools/thread_query.py` 复用原FTS字面核验，允许查询词分布于正文与不同评论，返回每词来源、坐标和来源串。它不合并说话者或事件。默认屏蔽future；例：

```sh
python3 research/A/20261212_language_study/tools/thread_query.py --db "$A_SEARCH_DB" 学硕 专硕 学费 --cross-source-only --origin guided
```

实际三题比较16→16、0→0、26→27，新增一串全文回读仍未解决费用比较；结果和39项全库扫描对照见 `outputs/thread_retrieval/RESULTS.md`。这是可选候选入口，尚无语义召回改善的验证。

`tools/phase_costs.py --phase dev2 --output <新文件>` 按真实first/回读/融合分别核算，路径不得已存在。按同一执行者合并重叠区间，跨臂路线也去重；单人追加与独立融合的交集材料另列。展示字符与文件字符不当作token，时间不当作精确计算预算；M1缺少时，不把它计为零成本的已完成路线。旧dev1成本记录与源码不覆盖。
