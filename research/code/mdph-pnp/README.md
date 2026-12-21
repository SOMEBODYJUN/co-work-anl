# MDPH-PnP

**在不改网络权重的前提下，调节反问题求解中的松弛步。** 支持 PyTorch 单图灰度成像、FFT 物理近端、径向 MRI、稀疏角 CT、热启动 CG、预训练 CNN 和单步扩散去噪。可从同一个接口切换固定松弛、几何退火 HQS、Anderson、MDPH 和混合方法。版本 0.1.0，研究预览。

打开 [MDPH-PnP.html](MDPH-PnP.html) 可离线查看八章中文报告。只想复核数值时，无需下载模型和图像。

![固定预算下的逐图 PSNR 差](figures/holdout.png)

## 运行本地工作台

在包含 pyproject.toml 的目录下执行。建议 Python 3.11 或 3.12 和独立虚拟环境。Windows 可双击 tools/launch.cmd，macOS 和 Linux 可运行 **sh tools/launch.sh**。脚本在项目内创建 .venv 并安装基础演示和评测依赖。首次安装需联网。已安装好 PyTorch 时也可手动运行。

~~~bash
python -m pip install ".[app,bench,diffusion,test]"
mdph-recon web --cache .cache
~~~

浏览器打开 http://127.0.0.1:8501 。无模型权重也可先用双边滤波和内置样片。要体验预训练网络，首次选择 FFDNet 后会校验并缓存上游权重。可上传参考图、已有观测或复数 k 空间。缺少参考图时只显示可计算的测量残差。原始数据不随项目发布。

![IXI 示例，来自 IXI 项目，改编图按 CC BY-SA 3.0 发布](docs/app-ixi-preview.png)

~~~bash
python -m benchmarks.data --cache .cache --families mri ct
mdph-recon run --source ixi --task mri4 --size 256 --cache .cache --denoiser ffdnet --nfe 16 --sigma .025 --lam 4 --hqs-lam 1 --out mri-demo.zip
mdph-recon run --source camera --task motion --size 128 --cache .cache --denoiser ffdnet --nfe 16 --hybrid --adaptive-budget 12 --lam 16 --sigma .025 --hqs-lam 4 --out motion-demo.zip
~~~

命令行导出图片、数值数组、配置和每次调用的日志。详见 [输入格式和界面](docs/app.md)。下载包可能包含上传者的原始观测，请妥善保管。

## Python 接口

~~~python
from mdph_pnp import MDPHPnPSolver
from mdph_pnp.operators import make_operator
from mdph_pnp.denoisers import load_denoiser
op = make_operator("motion", 128)
result = MDPHPnPSolver(op, load_denoiser("ffdnet", ".cache"), method="hybrid", lam=16, sigma=.025).solve(y, max_nfe=12)
~~~

这里 y 是已采集的 128×128 灰度运动模糊图，类型为 torch.float32，像素量纲为 [0,1]。独立模拟可先用 op.simulate(reference, .01, 42) 生成 y，求解器不接收 reference。取 result.x、result.history、result.status、result.nfe、result.elapsed_ms 查看结果。预算结束只说明已执行到上限。请先处理 nonfinite 与 diverged，再使用图像。CUDA 环境中把算子、网络和观测同时放至 cuda。

| 入口 | 用途 |
|---|---|
| mdph_pnp/operators | mri4/8、radial4/8、ct30/60、blur、motion、sr2。新增模型继承 PhysicsOperator |
| mdph_pnp/denoisers | ffdnet、drunet、dncnn、fdncnn、plaincnn、realsn 等配对模型、diffusion、diffusion256、bilateral。可接入接收二维图像和噪声标准差的任意冻结网络 |
| mdph_pnp/controller | 割线调度、平滑、上限、回退和冷却。真实解、指标和验证集不进入迭代 |
| mdph_pnp/solvers | 默认 mdph。可选 drs1.0/1.6/1.8/2.2/2.5、dpir、aa3、aa5、aa5fixed、hybrid |
| mdph_pnp/app | Streamlit 工作台及 mdph-recon 命令行 |
| benchmarks、results、figures | 重放、测试计划、原始 JSONL、聚合 CSV、LaTeX 表和高分辨率 PNG/PDF |

## 实测边界

所有成绩来自真实公开参考图上的模拟观测和冻结权重。CPU 计时受进程负载影响。初始调参后另扩展参数网格。末两批独立 CBSD68 试验分别固定混合版 11 和 12 次，与 16 次基线配对。每张图只跑一次，按图报告均值。

| 任务 | 比较 | 结果 |
|---|---|---|
| 26 张 CBSD68，128 像素运动去模糊 | 混合 12 次与固定 1.6 的 16 次 | 556 vs 733 ms，28.351 vs 28.321 dB，17 张 PSNR 和 SSIM 均不低于参照 |
| 同批、同为 12 次 | 混合与混合上限 2 | 放宽上限增加 0.020 dB，21 张 PSNR 提高 |
| 同批、画质优先 | HQS 16 次 | 28.792 dB，超过混合版。LPIPS 则高于混合版 |
| 10 张 IXI，256 像素，4× | 达到固定 1.6 末值减 0.2 dB | MDPH 平均需 11.2 次，固定 1.6 需 13.8 次，属于事后测量 |
| 5 张 LoDoPaB，128 像素，30 视角 | 同一容差 | MDPH 平均需 12.4 次，固定 1.6 需 7 次 |

没有 GPU 实测。自适应割线不认证未知固定点集的曲率。内层数据保真不排除零空间伪影。该工具不用于临床诊断。原理和局限见 [理论](docs/theory.md)、[算子](docs/operators.md)、[探针](docs/probes.md)、[网络](docs/networks.md)、[扩散先验](docs/diffusion.md)、[数据与许可](docs/data.md)、[实验设计](docs/benchmark.md)。

## 可复核实验

在解压的源码目录运行。安装 wheel 后仅含库与应用，实验模块依赖源目录里的计划和清单。建议先检查压缩包，再在工作副本重算。以原始日志重新生成汇总会写入 results 下的派生表格，不会改动任何论文。

~~~bash
python tools/check_package.py
python -m pytest -q
python -m benchmarks.audit_guard
python -m benchmarks.verify
python -m benchmarks.holdout
python -m benchmarks.figures --charts-only
python -m benchmarks.suite --preset quick --out quick --cache .cache
~~~

quick 用一张真实照片、FFDNet、LPIPS 和五种方法测试安装。完全离线的初次测试可用 mdph-recon run --size 64 --nfe 5 --out offline.zip 。完整复算需从公开站点取得数据、CNN、DDPM 与 LPIPS 依赖权重，缓存建议留出数 GB。部分服务器须支持 HTTP Range。CPU 执行时间可能很长，建议按需筛选。

~~~bash
python -m benchmarks.suite --preset cpu --out cpu-repeat --cache .cache
python -m benchmarks.figures --root cpu-repeat --cache .cache --out cpu-repeat/figures
python -m benchmarks.holdout --root cpu-repeat --out cpu-repeat/figures
python -m benchmarks.suite --preset gpu --out full-gpu --dry-run
python -m benchmarks.suite --preset gpu --out single-gpu --filter "^motion-drunet-x1$"
python -m benchmarks.suite --preset gpu --out full-gpu
~~~

GPU 扩展计划在 256² 上覆盖多噪声、多先验及全部预算。安装与硬件驱动匹配的 PyTorch 和 torchvision。运行器拒绝覆盖参考结果，已完成的任务可跳过。更改筛选条件时应换目录。若任务意外中断，先将未完成的子目录或 .part 文件移至其他位置再重试。GPU 计划只做命令生成检查，不能视作验证过的 GPU 成绩。

results/tables.tex 可用标准 article 的 input 命令引入。每表独立分页，使用者可按需摘取。报告构建脚本只面向随包 CPU 结果，文中数值和解释按本次记录编写，重建需安装 Pandoc。替换实验后须重写分析文字。requirements-tested.txt 记录实测环境的主要版本，不要求其他平台安装同一构建。

自有代码采用 MIT。预训练权重、数据和派生图遵守各来源许可。IXI Project，EPSRC GR/S21533/02，[来源](https://brain-development.org/ixi-dataset/)，切片与重建图依 CC BY-SA 3.0 发布。Leuschner 等，[LoDoPaB-CT](https://doi.org/10.5281/zenodo.3384092)，模拟投影和改编图依 CC BY 4.0 发布。网页、图表与检测记录不构成临床结论或模型商业授权。
