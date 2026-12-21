# MDPH-QP · 0.1.0.dev0

面向投资组合和稀疏凸 QP 的设计方案、可运行参考求解器与开发实验。解压后先打开 [MDPH-QP.html](MDPH-QP.html)，可离线阅读公式与全部设计章节。原始观测位于 `results/`。如果只看一份短文，读 [决策与实测](docs/00_decision.md)。

**使用边界**　这是研究开发版。本文中的证书指精确算术和相应数学条件下的充分条件，浮点运行仍需原题验收。没有签发交易指令的能力。当前不建议作为通用 OSQP 替代品。源代码供项目评估。独立项目的开源许可证、第三方声明及最终发行名尚未确定，未发布至 PyPI。

## 快速复现

在解压后的项目根目录中，用 Python 3.12 运行。先核对交付物，再安装。验证包完整性无需联网。安装依赖和首次下载公共数据需要网络。

```bash
python tools/verify.py
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-tested.txt
python -m pip install .
python tools/build_profile.py
python -m pytest -q
python -m benchmarks.summary
```

Windows 用 `.\.venv\Scripts\Activate.ps1` 激活。可选原生对照核仅提供 Linux/macOS 构建入口，跳过构建则原生专项测试也会跳过。可用 `wheels/` 内的纯 Python 开发版 wheel 代替源码安装。基准和报告属于源码交付物，不随 wheel 安装。对普通大规模算例的最简运行如下。

```python
from benchmarks.portfolio import build
from mdph_qp import Solver
p = build(n=5000, k=10, seed=42)
s = Solver().setup(p.P, p.q, p.A, p.l, p.u, assume_psd=True,
                   backend="bordered", policy="cert", eps_abs=1e-4, eps_rel=1e-4)
r = s.solve()
print(r.info.status, r.info.iter, r.info.over2, r.info.primal, r.info.dual)
```

这里的 PSD 来自已知非负对角和协方差分块。不要将 `assume_psd=True` 用于来源不明的 Hessian。控制器从未输入真解。所有算法使用加权残差，参考点只用于外部测试。

## 章节索引

| 任务 | 设计与实测 |
|---|---|
| 数学依据和适用条件 | [可计算的斜率与最终投影](docs/01_theory.md) |
| 标准 QP、金融通道、缓存 | [因子与宽行消元](docs/02_factor.md)、[组合数据和因子消融](docs/portfolio_data.md) |
| 引擎、Ruiz、熔断、证书 | [求解器设计](docs/03_engine.md)、[网络流](docs/08_flow.md) |
| 语言、目录、API、经济性、三项风险 | [架构](docs/04_architecture.md)、[CVXPY](docs/cvxpy.md)、[原生对照核](docs/native.md) |
| 商业基准与四个原生对照 | [协议](docs/05_benchmarks.md)、[适配器](docs/external.md)、[聚合结果](results/summary.json) |
| CI、数值回归与发布 | [里程碑](docs/06_release.md)、[CI 模板](tools/ci.yml) |
| 轻度不定 QP 和真实切向负曲率 | [精确凸化与局部实验](docs/07_nonconvex.md) |

## 从原始数据重新运行

仅修改一个新的测试副本。部分脚本要求输出路径不存在，另一些会刷新同名结果。下列命令在新的空结果目录下执行，保留原始输出。筛查器使用 Linux fork、资源限制和进程超时。运行时间与硬件相关。

```bash
python -m benchmarks.run --cases p:500 --tols 1e-4 --out results/smoke.jsonl
export MAROS_ZIP="$PWD/../maros.zip"
python -m benchmarks.maros "$MAROS_ZIP" --fetch > ../maros-index.jsonl
mv results results-original
bash tools/reproduce.sh
```

如已下载，省略带 `--fetch` 的命令。原始数据不随包重新分发，138 个文件内容摘要见 [清单](results/maros_manifest.jsonl)。[复现实验命令](tools/reproduce.sh)覆盖金融单次、连续交易日、罚参数消融、限额复查、非凸实验、流量平衡、线性核和 138 题。商业完整版本的 5 次重复、额外多种因子数、每交易日独立超时、跨机器验证仍属规划。

## 关键记录

- `cold.jsonl`、`large.jsonl` 是分档初筛。`repeats.jsonl` 是初始设置下两档各三次冷启，`penalty.json` 是事后诊断，`paired.jsonl` 是三次同参数重跑。
- `rolling.jsonl` 是 500 资产、八配置的 250 日初筛。`path.jsonl` 是五档、三配置各 250 天的同参数实验。`refine.jsonl` 是换手阈值复查。`tolerance.json` 是原生停止精度敏感性实验。均为同一路径，不是独立市场观测。
- `maros_screen.jsonl` 包含 1,380 个验收键，超时和异常也在分母内。`benchmarks/summary.py` 验证主表键集合并从原始行生成 `summary.json`。
- `factor_kernel.json`、`box_path.json`、`flow.json`、`inertia.json`、`dc.json` 分别对应线性核、因子通道、网络流、等式面凸化及局部非凸实验。发版依据须单独收集。
- 单线程数值库、共享 CPU。并行筛查期间有其他工作负载，耗时属于开发观测。完整环境口径见 `results/environment.json`。对照表中的原始数值不能复现到浮点末位或相同的耗时。

`tools/report.py` 使用 Pandoc 3 生成带 MathML 的离线网页。若更新原始数据，必须重新解释并修改叙述和静态表格，不能直接沿用当前设计报告的数值。
