# 实验操作与审计

## 运行

仓库只包含我们写的代码、结果和内容校验值。外部数据和库由脚本下载，按各自许可使用。参考环境为 Linux x86-64，Python 3.12，g++ 14.2，AMD EPYC 9V74，单线程 BLAS。需要 Git、pip、可访问 GitHub 和 PyPI 的网络。所有命令从 mdph-frontier 根目录执行。只核对表格用标准库即可。

```bash
python native/summary.py
python geometry/verify_geometry.py
```

第一次完整运行在新目录执行。默认依赖放在 .deps，避免污染现有 Python 环境。构建时 MKL 库路径写入二进制，移走 .deps 后需要重建。重跑会覆盖目录内同名 CSV，建议保留解压原件。

```bash
bash native/bootstrap.sh
source native/env.sh
python native/test_backend.py
python native/reconstruct.py "$GRAPH_DATA/maks/data/drone.g2o" check.npz --rotation-only-unweighted --mkl
bash native/run.sh
```

bootstrap.sh 按固定提交下载 4 个项目，校验 30 个输入与外部代码文件。data.sha256 包含上游 MAKS 的源码、10 张图、2 个 ContactBench 快照、3 张独立公共位姿图、GTSAM 的图与双目观测及 Shadow Hand 主 XML。上游 MAKS 许可随其源仓取得。编译时只替换读入和计时驱动，实际求解调用上游 primalDualSO3。readG2O 对输入缓冲执行 +=，所以传入预先清零的数组。上游示例固定边数上限 25000，本驱动先数边再分配。主程序的输出向量按上游约定转置后计算共同目标，检查正交性和行列式。机器可用的临时目录、编译工具链、依赖分发变化都可能影响复现。这里实测使用分步安装与分模块运行，未在全新系统完整跑一遍下载流程。

### 接口

```python
# PYTHONPATH 同时加入 native，edges 为整数 (m,2)，Z 为 (m,3,3)
from reconstruct import reconstruct
node_ids, rotations, diagnostics = reconstruct(edges, Z)
```

默认路径用 SciPy。mkl=True 使用 MKL 检查大矩阵，另加 reuse=True 复用 MKL 图分解。命令行 --mkl 同时打开两者。报告 numerical_pass 需要绝对目标差上界不超过 1e-6 以及三个反对称坐标上的最大散度不超过 1e-6。后者相当于选定轴向量规范下的驻点检验。review 表示未通过，命令行仍保存候选并返回 2。异常输入直接报错。命令行保留有边相连的顶点，丢弃孤立顶点、原始平移、绝对位姿、信息矩阵和 FIX 信息，故必须显式传入 --rotation-only-unweighted。返回值按编号排序，第一帧固定为单位旋转。代码不处理数据关联、视觉前端、平移、时间同步或闭环分类。检查的是给定观测的数学问题，不能据此决定机器人是否可以行动。

## 旋转实验

- rotation.py 用相对旋转构造等权弦距离目标 F。初始化在接地图上解 3 个右端的块拉普拉斯方程并极分解。方向由残差反对称部分的轴向量散度经标量图拉普拉斯回代得到，减去全局均值后左乘指数映射，必要时回溯。80 步封顶。secant2 和 secant28 只改变割线试探步上限。GTSAM 4.3.0 原生 Shonan 用相同初值，局部对照与启用原生验证的完整调用单列。默认 Jacobi 配置和直接 Cholesky 配置分别测试，后者禁用 Karcher 项、相对阈值设为 1e-12。没有把平移残差交给旋转算法。
- garage.csv 使用 [MOLA 的图](https://molaorg.github.io/mola_test_datasets/datasets/g2o/)，原始图有 1661 顶点和 6275 边。rotations.csv 还含 GTSAM 的 sphere2500、sphere_smallnoise 和从 VO_stereo_factors00 共享特征坐标构造的图。双目帧跨度至多 8，至少 12 个共享点，刚体对齐三轮，每次保留残差不高于 80% 分位数的点。这张派生图没有独立姿态真值。注入 10% 随机旋转的两张压力图只跑局部 GTSAM，所有比较方法均未通过指定块检验。orbit.csv 提供精度变化及与原文件初值的距离界。planar.csv 是 INTEL 和 MITb 的旋转子问题，每张各测等权和旋转对角信息权。
- 另取 [MAKS](https://github.com/gabmoreira/maks) 中的 10 张图。panel.csv 用相同块拉普拉斯初始化对比 GTSAM 和单位步方法，逐个子进程计时，含 25 秒进程上限。超时后不再重复该组合，grid3D 的三种路线都在外层超时，超时可能包括导入或外部审查，不能推断 GTSAM 内核本身超时。GTSAM 的 total_ms 含初始化、构造求解器和 run，排除 Python 测量对象包装、公共事后审查。unit 计入外部检验。shifted_ok 给出等容差对角平移的独立对照。这个文件与主计时没有联排。
- fast.csv 将初值换成广度优先树上传播姿态，指针倍增并极分解，只做标量惯性检查。未通过的 6 张仍需复核。duel.csv、relaxed.csv 是分开运行的探索计时。race.csv 为主计时，绑在进程可见的第一个 CPU 核，三种配置每图各 3 个新子进程，依次轮换首位，每进程上限 60 秒。候选 tree 运行树初始化、标量拉普拉斯分解和回代、指数更新、标量检验及必要时 PARDISO 块检验。每个时间按同次求和再取中位数。MAKS/MAKS8 的 kernel_ms 从组装图矩阵开始，含上游完整求解和原生停止条件；两者的特征值停止容差分别为 5e-14 和 1e-8，至多 50 次。外部数值复核另记。比较的主口径对候选计入验证、对 MAKS 不另计验证。共同目标差门槛均为 1e-6，取同图三次均达标的最快基线配置。计时排除数据读取、解释器启动和结果文件写入。各解的精度仍有余量差别。raw_rss_MiB 含运行库及可能继承的进程高水位，python_rss_MiB 含 Python 校验环境。不能作峰值显存或净工作集。backend.csv 单列替换图分解器的后续实验。
- stress.csv 在三张图上按种子替换向下取整的指定比例相对旋转，方向采 Haar 分布。filtering.csv 用新种子测试阈值 0.15 弧度的一次删边，断连则失败。recover.csv 再用独立种子，比较原样、相同残差筛选加最小生成树保连通、八轮旋转向量迭代重加权再筛选保连通。重加权平滑尺度和步数见 recover.py。重建后在保留图上验收。最后三列分别为对原始干净观测的边角 RMSE、相对干净图解按整体旋转对齐后的逐点角误差中位数及 P95，单位为度。干净图的解仅用于事后打分。它是稳定性参照，未标注真实运动。删边改变了目标，不能报成在污染原图上通过。三个探索的用时含不同操作，未作公平速度排名。

## 接触实验

- contacts.csv 来自 Gymnasium Robotics 1.4.3 所带 Shadow Hand XML 和 MuJoCo 4.2.0 前向动力学。方块、蛋形物、笔三个模型，种子 4–11，逐步闭指，取第 50、75、100、150、200、250、300 步的快照，含自碰撞。构造接触系雅可比，用质量 Cholesky 白化，以 qvel + dt qacc_smooth 作为自由速度。求解摩擦系数 1 的三维刚性冲量，与 MuJoCo 原有柔度、位置偏置、扭转摩擦不同。没有用这些解驱动下一帧。168 帧来自 24 条相关轨迹。另有 48 个人工压力快照。每个分别 20 和 40 步，26 种方法。按 7 次实际 CPU 内核时间取中位数，C++ 含内部装配分解，Pinocchio 4.1.0 排除已有稠密 W 的创建，包含 Python 到原生 solve 调用。停止规则各异，所有方法再用统一的 De Saxcé 物理残差检查。不同迭代的一步代价并不相同。手部试验的分裂尺度取各接触法向 W 对角元中位数的倒数。
- polish.csv 在相同案例外加 [ContactBench](https://github.com/Simple-Robotics/ContactBench) 两个原始快照。半光滑残差 F 为当前冲量减去先截断法向、再投影切向圆盘的试算冲量。局部广义导数 V 由代码直接给出。取满足最小二乘线性化方程的仿射集合，分别投影当前冲量与零点，得到 x−V†F 和 V†(Vx−F)。用 Eigen 完全正交分解计算，阈值 1e-10，沿 1、1/2、1/4 回溯并重算真实自然残差。该仿射集仅近似真实解集。每次残差评估或全扫算一调用，线性代数耗时另含在墙钟。cascade.csv 用种子 12–27 的另 336 帧，先做十次调用，失败后以零初值做三十步后备求解，取自然残差较小者。这里相加的是两段内核中位时间，未实测单一融合实现。5、7 次重复分别用于 polish 与 cascade。
- gpu/caps.csv 由 NumPy 对 4096 个抓取、128 个堆叠和 128 个滑移初速度，分别跑 40 与 2000 步、5 个配置。每个场景共享几何，guard 列控制残差保护。caps.txt 含同批耗时。gpu/test.txt 是 CPU 屏障模拟与失败种子复核，compile.txt 来自离线汇编。实机验证仍需 NVIDIA 硬件。
