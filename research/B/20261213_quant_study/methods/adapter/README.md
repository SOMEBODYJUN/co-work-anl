# 按来源组隔离的 Qlib 入口实验

问题是同类研究在另一批报告里能否重算，以及把报告长度的异常值影响压低后，活动入口判断是否更好。申请人、院系或项目细节有的只在结果帖里提到，全篇长度更是事后变量。以下是**回顾性报告诊断**，不能作为提交前录取概率。

## 单独安装、调用及复查

从研究目录 `research/B/20261213_quant_study` 执行。构建根放到仓库外的新目录。首次构建需下载锁定的 Python 依赖，后续适配器运行无需行情、模型权重、服务或网络。

```sh
Q=$(mktemp -d)
bash methods/setup_qlib.sh "$Q/build"
V="$Q/build/venv/bin"
cp -R methods/adapter "$Q/pkg"
"$V/python" -m pip install --no-build-isolation --no-deps "$Q/pkg"
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 "$V/python" -B -m pytest -q -p no:cacheprovider "$Q/pkg/tests"
"$V/entryqlib" entry/initial "$Q/replay"
diff -ru methods/adapter/results "$Q/replay"
```

上游来源、原始测试日志、源码散列、编译及下载步骤见 [上游说明](../upstream/README.md)，Python 3.12 依赖按 [锁定清单](../requirements.txt)。本轮从仓库内 0.9.8 归档实际校验、编译 Cython 扩展、安装适配器并运行。原版 13 个测试通过及 17 个警告来自已有记录，本轮未重下行情。适配器测试与原版测试分开。

```python
from entryqlib import prepare_fold

fold = prepare_fold(train, test, ["cet", "rank"], mode="asof")
print(fold.parameters, fold.train_x, fold.train_y, fold.test_x)
```

`train` 和 `test` 是两张 DataFrame，短例在 [test_fold.py](tests/test_fold.py)。每行一个有唯一 `application_id` 的申请对象。人物键 `person_id`、验证连通组 `validation_group`、非空列表或 JSON 列表 `source_docs`、`family_ids` 不能跨折共享。训练列 `y` 只接受 0、1 或缺失，未知行不进拟合。测试列 `y` 即使存在也不读取。特征须是数值，缺失保留，零离散或全空训练列报错。时间模式要求每行有 `cutoff` 和每个变量的 `<变量名>_known_at`，均使用明确、同口径的时间。晚于、恰好等于截止时点或时点不明的值置空。仅此不能核定语义、采集时间和外推年代。调用者还须给出正确的证据可见时点与时间留出。原矩阵缺此条件，实际运行显式用 `mode="retrospective"`，没有用占位日期冒充申请时间。

## 做法和原结果

[fold.py](src/entryqlib/fold.py) 使用原版 `StaticDataLoader → DataHandlerLP → DatasetH.prepare`。先按人和来源连通组分折，剥离测试标签，索引 `datetime` 仅存分区代码 0、1，`instrument` 为申请 ID。原版 `ZScoreNorm` 的拟合区间仅为 [0,0]。学习视图 `DK_L` 追加 `DropnaLabel`，推断视图 `DK_I` 保留全部测试行。另用 `RobustZScoreNorm`，按训练中位数、1.4826 × (MAD + 10⁻¹²) 及 ±3 截尾作敏感性检验。测试包括扰动测试值和标签、跨组泄漏、时间掩码、未知标签、列错位和极端值。数字和身份元数据分离，特征语义仍须调用者审查。

[study.py](src/entryqlib/study.py) 只读历史 [矩阵](../../entry/initial/matrix.csv) 和 [预测](../../entry/initial/predictions.csv)，独立重建 GroupKFold 五折、独热编码和 L2 逻辑回归。校名与阶段、细字段、方向交互等非数值部分沿用原设定，交互列乘 0.5，模型 C=0.5。Qlib 替换两组含报告长度模型中的 StandardScaler。其余四组含截距作对照。运行前后逐申请校验标签、人物、组、证据、阶段、折号和概率。

861 行，553 个活动进入肯定值，119 个人物标签，109 个验证组。**六个模型共 5,166 个折外概率的最大绝对差为 0**。排序只比夏令营或预推免内同人、不同结果的两行，平分记 0.5，仅 45 人、1,510 对。人均排序先在人内合并可比阶段的对数，再对人等权。以下四项见 [完整结果及输入 SHA](results/replication.json)、[折内参数](results/parameters.csv) 和 [逐申请预测](results/baseline_predictions.csv)。

| 输入与变换 | 人均对数损失 ↓ | 逐行 Brier ↓ | 人均排序 ↑ |
|---|---:|---:|---:|
| 学校与阶段 | 0.52060 | 0.23274 | 0.62090 |
| 加入院系、项目、方向及交互 | 0.51327 | 0.24257 | 0.64152 |
| 再加报告属性，普通标准化 | 0.50038 | 0.24584 | 0.66952 |
| 同一组输入，稳健标准化 | 0.50281 | 0.24623 | 0.66639 |

稳健处理在本次数据里没有改善指标。逐行 Brier 与人均损失的方向还不同，受评价单位和损失定义双重影响。引入篇幅、字段有无等报告特征后的回顾性改善，不能解释为候选人竞争力提升。活动入口含历史编码，有结局才被纳入本次矩阵，未具名失败和选择性报告仍限制推断。

另见[来源覆盖、机构方法适配与两种端点的实测](SUPPORT.md)。
