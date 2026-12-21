# 预训练 CNN 与受限对照

`mdph_pnp.denoisers.load_denoiser(name, cache, device)` 读取上游权重，核查摘要并严格匹配架构。CPU 与 CUDA 使用同一组参数。网络以 `eval()` 推理，参数冻结，输入可参与自动微分。输入为二维浮点灰度图，强度单位为 1，噪声参数为相同单位的标准差。调用期间保持浮点值，允许越界的反射输入，输出不做裁剪。主实验使用单精度，探针可以将已载入模块转为双精度。

| 参数 | 上游 | 结构 | 噪声约定 |
|---|---|---|---|
| `ffdnet` | KAIR | 灰度 FFDNet，15 层卷积，2 倍像素重排 | 单独的噪声图通道 |
| `fdncnn` | KAIR | FDnCNN，20 层，直接输出图像 | 单独的噪声图通道 |
| `drunet` | KAIR / DPIR | 灰度 DRUNet，四尺度，每级 4 个残差块，卷积下采样与转置卷积上采样 | 单独的噪声图通道 |
| `dncnn` | KAIR | 17 层 DnCNN，输出为输入减网络预测噪声 | 固定 15/255 |
| `plaincnn`、`realsn` | Ryu 等 | 4 层 SimpleCNN，普通与真实卷积谱归一化配对模型 | 固定 15/255 |
| `plain17`、`realsn17` | Ryu 等 | 17 层 DnCNN，带批归一化，普通与真实卷积谱归一化配对模型 | 固定 15/255 |
| `dncnn2`、`spectral` | DeepInverse | 20 层 DnCNN，普通与雅可比谱范数正则配对模型，按上游残差符号相加 | 固定 2/255 |
| `bilateral` | 内置 | 5×5 双边滤波，空间标准差 1.5 像素，值域标准差为传入值的两倍 | 0 时返回原图 |

固定噪声网络保留统一签名，其参数不随传入的噪声标准差变化。只有显式接收噪声图的模型可以实现逐步调整去噪强度。FFDNet 与 DRUNet 分别将右侧、底部复制填充到 2 或 8 的整数倍，输出裁回原尺寸。所有网络共用外层分裂和观测归一化。这里对 Ryu 模型复现了去噪器，省去了原 MRI 示例中独有的每次极差重标定，以便各方法共享输入。

## 如何解释谱约束

Ryu 等人的 RealSN 将卷积作用在图像上，用幂迭代估计卷积算子的最大奇异值。训练阶段记录原参数、幂迭代向量以及实际卷积权重。其上游推理钩子在 `eval()` 时直接使用 `weight`。本项目沿用此值，舍去仅在训练中使用的 `weight_orig` 与 `weight_u`。对 DnCNN 保留批归一化的统计量、仿射参数和计数器。这里的输出为 $D(x)=x-N(x)$，即便某个卷积子网 $N$ 满足范数限制，$D$ 的增益仍须单独核查。DeepInverse 的 `spectral` 使用另一种训练约束，估计反射网络雅可比的谱范数。固定训练样本上的惩罚允许在新输入上出现违例。

若目标是测算相同架构训练时引入谱约束对重建质量的影响，应对照同一行的两份权重、相同的外层算法与噪声模型。直接比较 DRUNet 和四层 RealSN 时，架构容量与先验训练分布也同时发生了变化。

## 验证

在 CPU 上将原仓库的 SimpleCNN 和 DnCNN 模型直接载入含训练缓冲区的完整权重，用种子 87 生成一幅 64×64 的 `torch.rand` 输入。比较原实现的 $x-N(x)$ 与本库推理的最大逐像素绝对差。原实现为默认布局，本库使用 channels-last。

| 普通 SimpleCNN | RealSN SimpleCNN | 普通 DnCNN | RealSN DnCNN |
|---:|---:|---:|---:|
| 4.77e-7 | 4.17e-7 | 2.98e-7 | 2.38e-7 |

测试覆盖损坏缓存拒绝、常数保持、奇尺寸、输入求导、固定噪声参数不变性与带噪常数图误差下降。填充本地权重缓存后，可在项目根目录运行下列命令。权重缓存只包含一部分时，默认的离线单元测试仍可运行。

```bash
python - <<'PY'
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.denoisers.weights import WEIGHTS
for name in WEIGHTS:
    load_denoiser(name, ".cache")
PY
MDPH_TEST_WEIGHTS=.cache python -m pytest -q tests/test_nets.py
```

## 来源和校验

- [KAIR 发布权重](https://github.com/cszn/KAIR/releases/tag/v1.0)、[FFDNet 结构](https://github.com/cszn/KAIR/blob/master/models/network_ffdnet.py)、[DnCNN 结构](https://github.com/cszn/KAIR/blob/master/models/network_dncnn.py)、[残差 U-Net](https://github.com/cszn/KAIR/blob/master/models/network_unet.py)、[DPIR 官方项目](https://github.com/cszn/DPIR)。
- Ryu, Liu, Wang, Chen, Wang 与 Yin，ICML 2019，[Plug-and-Play Methods Provably Converge with Properly Trained Denoisers](https://proceedings.mlr.press/v97/ryu19a.html)。[固定源码和模型版本](https://github.com/uclaopt/Provable_Plug_and_Play/tree/f316b85e64be5e9e29d1431460b5071ea9cad738)。
- [DeepInverse 模型说明](https://deepinv.org/user_guide/reconstruction/pretrained-models.html)、[DnCNN 源码](https://github.com/deepinv/deepinv/blob/main/deepinv/models/dncnn.py)和[权重仓库](https://huggingface.co/deepinv/dncnn/tree/3bb1f2a95321781343331069776c3eba98707a56)。约束训练的[原作者实现](https://github.com/basp-group/PnP-MMO-imaging)。

权重按需从上游下载，用户应遵循各来源的许可条件。缓存命中同样校验 SHA-256。旧版 PyTorch 序列化的权重只解析固定摘要、限定类型的元数据和张量存储。现代 ZIP 格式调用 `torch.load(weights_only=True)`。下载先写入临时文件，摘要匹配后才移入缓存。扩散模型在独立的 `diffusion.py` 中固定版本和摘要。

| 权重文件 | SHA-256 |
|---|---|
| `SimpleCNN_noise15.pth` | `e6ed844ede107c8d4efa8f9ff87bab36c327436484cb683b60e93640cc71720f` |
| `RealSN_SimpleCNN_noise15.pth` | `1609664862d49d4edd73a5463e9b5dfd95b66c69448ffd971a493766ba7abeeb` |
| `DnCNN_noise15.pth` | `1ab0a864fcbd318bff80cf6ffe0e8db531e2a0f36d527cb726d71d90494b1cc7` |
| `RealSN_DnCNN_noise15.pth` | `aa72ee7632f58ab9b73c23d4487673ad9679ad19d62b006e0a3d25ae835d4b79` |
| `ffdnet_gray.pth` | `3c592bc022b4ec609e5e3b03776267c6297eba2714fd3c5f5dae62c12f7ac9c3` |
| `dncnn_15.pth` | `d1f48a581f42bd932de630a13e0b776ace33f6a24efa5572c112028f632a963f` |
| `fdncnn_gray.pth` | `1fecc8a24334e6e21aa93f2c0c551a5bf826d5bb579f6aab2306f3a5380a203e` |
| `drunet_gray.pth` | `e27fb29456732c604c8ee3ac3e92ecadd2a7a4e36a8be675e92ebbf93a240de4` |
| `dncnn_sigma2_gray.pth` | `50e857d22fce9cc6eba486a6e71a7357704a5607bd22c3317bf5d9d904d27b1b` |
| `dncnn_sigma2_lipschitz_gray.pth` | `7cee5e0ee5a6b268b749568fadb35ba83fe8dc2885db9a10e54009c7ab4c8fcd` |
