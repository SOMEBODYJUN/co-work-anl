# 本地重建工作台

![本地界面实测，摄影样片，FFDNet，8 次网络调用](app-preview.png)

安装项目和网页依赖后，运行以下命令。

```sh
mdph-recon web
```

浏览器访问 http://127.0.0.1:8501 。切换端口可用 `mdph-recon web --port 8601`。无桌面的机器加 `--headless`。服务仅绑定本机，Streamlit 使用统计默认关闭。文件在当前会话中处理，下载 ZIP 由浏览器保存。展示或切换热力图会复用上一次结果。修改输入或参数后需重新点击“运行并排重建”。

首次离线演示使用 scikit-image 内置摄影样片（Lav Varshney 的 CC0 作品）和双边滤波器。下拉框选择 FFDNet 即可体验预训练网络。已有 FFDNet 缓存的会话将优先加载该网络。首次载入权重需要联网，或预先提供经过核验的模型文件。默认缓存目录为 `~/.cache/mdph-pnp`，可通过 `--cache` 或 `MDPH_CACHE` 指定。命令行默认使用双边滤波器。

## 在相同输入下比较

选“摄影样片”或“Shepp–Logan 体模”可快速体验。选“上传原图并模拟”可对本地图像生成观测，支持 PNG、JPEG、TIFF 及 [0,1] 内、方形实数矩阵的 NPY。程序读取单张二维灰度图，彩色图转亮度，参考图居中裁为正方形后缩放。原图仅用于生成观测和三组方法运行完毕后的评分。各组接收完全相同的观测。调参时看到的参考分数只用于交互探索，论文应在独立验证集冻结参数后再评测。

- 选择 4×、8× 笛卡尔 MRI 可以控制欠采样率。模拟使用实图像单线圈模型和复数观测。选择径向模式 radial4 或 radial8 会使用非均匀傅里叶变换的近似和热启动共轭梯度。
- 选择 30、60 视角 CT 可生成稀疏平行束投影。上传参考切片时重新模拟投影。初图是投影数据在图像域的初始化。
- 选择高斯或运动去模糊以及 2× 超分辨率可以比较摄影复原结果。观测路径采用预设卷积核和循环边界，运动核长度 17 像素、角度 30°，高斯核标准差为 2 像素。2× 超分辨率先用标准差 1.2 像素的高斯核模糊，再从坐标 (0,0) 起隔点采样。

同屏输出观测的图像域初值、几何退火 HQS、固定松弛 1.6 的 PnP-DRS 和 MDPH-PnP。三组共享选中的先验。界面中的 DPIR 代表此处的 HQS 调度，去噪器只有在选用 DRUNet 时才与经典 DPIR 的网络相同。DnCNN、DnCNN 2/255 和谱约束对照使用固定噪声级，忽略传入的 σ，HQS 中的数据项权重仍随退火变化。扩散演示使用 CIFAR-10 预训练 DDPM 的单次去噪，限定在 32 × 32 的重建网格。以低分辨率域迁移理解这组结果。

## 使用公开 MRI 和 CT 切片

在解压出的源码根目录运行。已有的数据缓存可直接复用。

```sh
python -m benchmarks.data --cache .cache --families mri ct
mdph-recon web --cache .cache
```

“图像来源”将增加 IXI 脑 MRI 和 LoDoPaB 胸部 CT，均取公开数据清单中索引 0 的开发样本，并在加载时核对 SHA-256。观测由当前选定的物理模型模拟。其余样本可在“上传原图并模拟”中直接选取缓存目录下的 NPY 文件。

![本地界面实测，IXI 验证切片，模拟 4× 欠采样，FFDNet，8 次网络调用](app-ixi-preview.png)

图中脑 MRI 来自 IXI002-Guys-0828-T1 第 75 层（从 0 计），已做归一化、显示方向调整、加噪欠采样模拟和数值重建。该图使用 [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/) 许可。此处为单病例演示，所有求解器使用交互界面初始参数。

- IXI，CC BY-SA 3.0，https://brain-development.org/ixi-dataset/
- LoDoPaB-CT，CC BY 4.0，https://doi.org/10.5281/zenodo.3384092

## 直接输入已有观测

网页切换至“上传已有观测”。直接读取实测图，不二次退化、不缩放。输入采用研究用途的简化物理模型，支持以下两种格式。

- 灰度模糊图或低分辨率照片。请核对观测是否符合上述核、边界和抽样假设。模糊图的观测尺寸与重建尺寸相同，2× 超分辨率的重建尺寸加倍。
- 单线圈二维复数 k 空间。首选 `np.savez("scan.npz", y=y, mask=mask)`。数组 y 使用 `np.fft.fft2(x, norm="ortho")` 的未移位顺序，直流在左上角。未采样区域置零。mask 与 y 同形，1 表示保留。实测值为零也要保留对应掩码。若只有复数 NPY，程序把非零位置当作采样位置，并显示提示。图像域未知量假定为实数，输入幅值需与 [0,1] 图像匹配。

重建边长应为 32 至 512、8 的整倍数。单次输入上限 16 MiB。实测模式自动隐藏 PSNR、SSIM 和误差热力图。改为显示观测域中逐测量点的均方根残差，笛卡尔 MRI 只统计实际采样的频点。无配对真图时，残差无法量化结构真实性。多线圈、相位敏感、DICOM 工作流和临床判读超出此界面的适用范围。

## 命令行与结果

```sh
mdph-recon run --source ixi --cache .cache --task mri4 --size 256 --denoiser ffdnet --nfe 8 --out ixi.zip
mdph-recon run --source camera --task blur --denoiser ffdnet --nfe 8 --out camera.zip
mdph-recon run --source phantom --task mri4 --size 256 --denoiser drunet --nfe 12 --out mri.zip
mdph-recon run --source reference --input slice.png --task ct30 --size 256 --denoiser ffdnet --nfe 15 --out ct.zip
mdph-recon run --source observed --task kspace --input scan.npz --denoiser ffdnet --out scan.zip
mdph-recon run --source observed --task motion --input blur.png --denoiser ffdnet --out photo.zip
```

`mdph-recon run --help` 列出全部选项。指定 `--device cuda` 可在支持 CUDA 的安装上运行。输出文件名应当唯一。ZIP 包含数值数组、PNG 预览和 `run.json`，其中有采样参数、预算、每组耗时及逐次松弛因子和回退记录。含参考图时，热力图表示逐像素绝对误差，颜色轴固定在 0–0.20。PSNR 和 SSIM 对截断至 [0,1] 的灰度图计算，原始输出以 NPY 完整保留。每个被拒绝的候选仍计入一次前向调用。求解耗时包括控制、回退及同步，排除权重加载、评分和界面绘制。网页采取单次顺序执行，冷启动和缓存会影响耗时。正式计时见基准脚本。

`budget` 表示用完预算。`diverged` 或 `nonfinite` 表示提前中断，命令行保留日志并返回状态码 1，网页隐藏失败方法的参考分数。运行 ZIP 会包含输入测量及可能的原始图，按实际数据访问要求保管。

## 复现混合方案的预算

在侧栏展开分辨率及求解参数，勾选 Anderson 混合与分组预算。以运动去模糊为例，先选 FFDNet、128 像素、观测噪声 0.01 和基线 16 次，再设置 λ 为 16、σ 为 0.025、HQS 乘子为 4、自适应预算 12。上传照片的显示结果依赖真实内容。命令行示例如下。

~~~sh
mdph-recon run --task motion --source camera --denoiser ffdnet --size 128 --nfe 16 --hybrid --adaptive-budget 12 --lam 16 --sigma 0.025 --hqs-lam 4 --out demo.zip
~~~

混合版下载后的键名为 hybrid。单次页面计时含首轮缓存影响。若只比较算法开销，请使用 benchmarks.deployment 的成对测量。
