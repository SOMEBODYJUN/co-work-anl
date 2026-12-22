# 从问题记录到可替换的代码

以下链接用于定位设计约束。个别使用者的故障记录没有总体发生率信息。代码审阅、同一瞬时方程比较、端到端系统比较是三种不同的证据。本项目做了前两种，第三种仍待联合验证。

## 物理引擎

| 证据 | 可以改动的层次 | 不能从中推出的结论 |
|---|---|---|
| [MJX 文档](https://mujoco.readthedocs.io/en/stable/mjx.html)、[MJX 求解器](https://github.com/google-deepmind/mujoco/blob/main/mjx/mujoco/mjx/_src/solver.py)、[Warp 的容量选择 #411](https://github.com/google-deepmind/mujoco_warp/issues/411) 与 [手指穿入网格 #699](https://github.com/google-deepmind/mujoco_warp/issues/699) | 区分每世界约束容量、全批接触容量和线性代数工作区。保留接触生成、雅可比、质量算子和速度积分，先导出同一帧再验证替代内核。MJX 的 CG/Newton 分支与这里的刚性锥迭代并不等价。 | 省掉 AA 历史不会自动扩大接触或约束上限。穿透截图不能诊断求解器发散。 |
| [Isaac Lab 物理配置](https://isaac-sim.github.io/IsaacLab/v2.3.2/source/api/lab/isaaclab.sim.html)、[PhysX TGS 接触准备](https://github.com/NVIDIA-Omniverse/PhysX/blob/f87feb8a733d81fe168e427656bdcc11be104187/physx/source/lowleveldynamics/src/DyTGSContactPrep.cpp#L66-L84) | 准备阶段已有摩擦片及冲量缓冲处理。先统计接触是否完整送达，再决定能否用替代求解器。 | 公开 CPU 源码不代表封闭 GPU 执行路径；输入阶段丢掉的接触不会被调整松弛因子补回。 |
| [Genesis NoSlip](https://github.com/Genesis-Embodied-AI/genesis-world/blob/27f97f223556b8b09cf9dc461174cd88d160ea57/genesis/engine/solvers/rigid/constraint/noslip.py#L273) 及 [摩擦设置 #1139](https://github.com/Genesis-Embodied-AI/genesis-world/issues/1139)、[夹爪重叠 #1557](https://github.com/Genesis-Embodied-AI/genesis-world/issues/1557) | 摩擦配置、接触几何和后处理纠滑都会改变行为。要先确定接触材料参数确实传入，再用轨迹滑移和能量作评价。 | 单次冲量残差不能证明持物成功。 |
| [Drake 的离散模型](https://drake.mit.edu/doxygen_cxx/group__mbp__discrete.html)、[SAP 摩擦锥约束](https://github.com/RobotLocomotion/drake/blob/3838494974870fdb0457a2474f2005569118c70b/multibody/contact_solvers/sap/sap_friction_cone_constraint.h#L122-L140) | 顺应性和离散化决定时间步与接触偏差。公平比较须同时控制模型与积分器。 | 刚性自然残差更低不等价于 SAP 的材料响应更差。 |
| [Pinocchio ADMM](https://github.com/stack-of-tasks/pinocchio/blob/v4.1.0/include/pinocchio/src/algorithm/solvers/admm-solver.hxx#L217-L287)、[非光滑接触的 Anderson 研究](https://www.sciencedirect.com/science/article/pii/S0045782525008485)、[Newton Kamino](https://github.com/newton-physics/newton/blob/main/newton/_src/solvers/kamino/README.md) | 原生求解器已经有 Anderson、回退和惩罚更新。本次实际运行 Pinocchio 4.1.0 的稠密 Delassus 接口，另做同映射和同频率控制。 | 不能把增加一次残差保护当成行业独有功能。未测 Kamino 或端到端 GPU 物理栈。 |

**不批准独立接触 SDK。** 如果要在下一阶段改变此判断，应在真实 CUDA 上把变几何、输入装配、主机传输、接触数长尾和回退同时算进去。每个活跃接触的双精度冲量向量有三个分量。只存五对差分向量在 4096 环境、每环境 40 接触时也只有 37.5 MiB，且候选本身仍有工作向量。求解器省下这部分空间对总显存的影响取决于碰撞和模型状态。热启动、分岛聚类、重用分解均需独立消融。不能由此推算训练账单。反传还需区分稳定接触模式中的局部雅可比、模式切换处的单侧导数和秩亏下的解选择；本包没有实现可微物理反传。

## 为什么转向旋转后端

1. [Chatterjee 与 Govindu](https://www.cv-foundation.org/openaccess/content_iccv_2013/papers/Chatterjee_Efficient_and_Robust_2013_ICCV_paper.pdf) 已研究大规模旋转平均和鲁棒迭代重加权。[SO(3) 强对偶](https://arxiv.org/abs/1705.01362)、[Shonan](https://arxiv.org/abs/2008.02737)、[MAKS 方法](https://arxiv.org/abs/2109.08046)、[后续版本](https://arxiv.org/abs/2406.18564) 与 [预条件特征值验证](https://david-m-rosen.github.io/publication/fast-verification/) 均是直接邻近工作。求解图拉普拉斯、消除姿态规范、检验对偶半正定性均有既有研究。这里值得单独评估的是离驻点还有误差时的流修正、标量惯性判据和旧锚拒绝量之间的定量关系。未宣称首创。
2. [SE-Sync](https://journals.sagepub.com/doi/abs/10.1177/0278364918784361) 和 [Cartan-Sync](https://mapir.isa.uma.es/jbriales/publications/RAL17%2Bsupp.pdf) 处理含平移的位姿问题。[各向异性坐标下降](https://arxiv.org/abs/2506.01940) 和 [带不确定性的全局 SfM](https://github.com/zhangganlin/GlobalSfMpy) 也是重要对照。此处把相对旋转作为已知输入。不能用等权旋转子问题的毫秒数替代完整三维定位、鲁棒 SfM 或全局姿态图优化的比较。下一条商业验证是把后端接入已完成外点筛选的生产图，用独立控制点测角误差，并记录旋转耗时占完整流程的比例。
3. [CryoSPARC 的细化显存测试](https://guide.cryosparc.com/processing-data/tutorials-and-case-studies/performance-metrics) 和 [对称性松弛](https://guide.cryosparc.com/processing-data/tutorials-and-case-studies/tutorial-symmetry-relaxation) 表明实际工作还涉及体素、分辨率、异质性和候选取向。没有证据表明这些成本可以归到一个已知边图的等权旋转平均上。没有运行该软件或处理任何粒子数据，故不作商业转向。
4. 直接可量化的客户价值是减少批量重求姿态和复核的 CPU 占用。以 car 一张图为例，按本机中位数相差约 0.51 秒。若同等计算规模重复一万次、输入已在内存，合计约 1.42 单核小时。此数是条件换算；没有用户量或云资源账单。若给定工作流中此阶段只占 10%，即使本阶段耗时变成 1/5，总墙钟也只减少 8%。高价值机会取决于重复量和错误拒绝代价，不能由测试得出客户愿付价格。
