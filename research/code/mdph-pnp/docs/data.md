# 参考图像、许可与观测模拟

在项目根目录执行以下命令。传入相同的缓存目录即可复用参考图，按需选取数据源。

```bash
python -m benchmarks.data --cache .cache --families mri ct photo phantom
```

首次准备四组样本约需 190 MB 网络流量。清单 [data_manifest.json](../results/data_manifest.json) 包含获取地址、分块偏移、长度、文件 SHA-256、样本索引和原始分辨率浮点数组的 SHA-256。下载器使用 HTTPS Range 提取两个大文件的前缀，并检查哈希。服务器如忽略分段请求，程序会报错。CT 数据还检查 ZIP 本地记录、解压后的长度和 CRC。缓存重建会校验参考图像哈希，避免复用不匹配的数据。

| 组 | 可用参考图像 | 取样规则 | 数据来源 |
|---|---|---|---|
| `mri` | 16 位受试者，16 张 256×256 脑部 MRI | 依 T1 归档顺序取前 16 位，每人取原生第三轴的中间矢状层 | [IXI, Information eXtraction from Images, EPSRC GR/S21533/02](https://brain-development.org/ixi-dataset/) |
| `ct` | 16 位患者，16 张 362×362 CT | 按官方测试集首个 HDF5 的存储顺序，遇到同一匿名患者编号只保留第一张 | [Leuschner 等，LoDoPaB-CT](https://doi.org/10.5281/zenodo.3384092)，[原始文献](https://doi.org/10.1038/s41597-021-00893-z) |
| `photo` | 12 张灰度照片 | 依 Set12 原文件编号 01–12，7 张 256×256，5 张 512×512 | [KAIR / Set12](https://github.com/cszn/KAIR/tree/master/testsets/set12) |
| `phantom` | 1 张 400×400 数字体模 | Shepp–Logan，索引 0，独立于患者统计 | [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html#skimage.data.shepp_logan_phantom) |

上表给出缓存样本容量。每轮实验的实际范围由原始结果记录确定。参考图按零起点编号。对三个真实图像组，索引 0 和 1 留作本项目参数选择，其余留作评估。CT 的这次划分使用了 LoDoPaB 官方测试资料内的互斥患者子集，因此只能描述本次重采样实验，不能直接参加官方低剂量挑战排名。

## 处理与评价

MRI 使用 NIfTI 标度读取 float32 数据。本批图像的体素轴指向后、上、右，转置并翻转显示方向后，每层按其最大强度缩放至 [0,1]。这一操作定义模拟输入的单位，发生在构造欠采样观测之前。保留参考图的幅度，模拟频域测量，实验没有原始多线圈采集数据或患者相位。CT 保留原库提供的归一化单位并限制到 [0,1]，由参考图另行模拟稀疏视角投影。CT 组来自人体胸部断层资料，不能据此推断工业零件的缺陷检出率。照片按八位灰度除以 255。需要改变尺寸时，使用 PyTorch 双线性插值和抗混叠，关闭 align_corners。

`load(cache, family, index, size)` 只读取已校验的参考数组。模拟器据此生成观测，离线评价器计算重建误差。求解器运行时只能访问观测、已知物理模型和预设参数。若用户只提交观测，PSNR、SSIM、LPIPS 与参考误差图均需配对真值后方可计算。

## 数据权利

IXI 采用 [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/)。本项目涉及的 IXI 图像经切片、显示方向变换、强度缩放及模拟重建，其改编图像依相同条款提供。LoDoPaB-CT 数据条目标示 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)，这里对参考图进行了抽样、缩放与投影模拟。Set12 原图的权利归各自权利人。工程包通过脚本从上游取得图像，原始数据库、受试者体数据和权重由各上游单独管理。软件许可仅涵盖项目自有代码。

## CBSD68 的外部复验

另从 [CBSD68 原始 PNG](https://github.com/clausmichele/CBSD68-dataset/tree/51a07a95884ac7c8bdd5d1614f9da781adc3c4a0/CBSD68/original_png) 按编号取 0000–0067 共 68 张图。中心裁取最大正方形，用 Pillow 转为灰度，按上述步骤缩放到 128×128。清单记录了逐文件摘要。编号 0000、0001 保留作开发或预热。0002–0021 作外部迁移测试。看到迁移测试后固定第二组预算，0022–0041 再做一次独立评估。第二批完成后，0042–0067 用于第三批固定 12 步的实验。各批之间无重复。这里使用该库的参考图重新模拟运动模糊，未使用上游添加噪声的图片。照片权利归原权利人，压缩包不附原数据库。
