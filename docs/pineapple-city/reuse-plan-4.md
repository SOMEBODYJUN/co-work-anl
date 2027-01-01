# 菠萝之王 · 从四份开源实现到一趟港口换乘

**设计 4.0｜阶段 1 源码研读。** [3.0 研究](open-source-game-study.md)已处理竞赛、探索与内容依赖。本次新增三款游戏与一个带可交互车船样例的物理库，专门回答驾驶、过桥、上下客、物品定义和活跃区域移动的问题。[引擎选择](engine-decision-4.md)另核 Godot、Bevy、Defold、PixiJS、Tauri。以下把实际读到的实现、可直接采用的部件、要自己写的规则分开。

| 对象 | 建议怎样用 | 留在上游的部分 |
| --- | --- | --- |
| Godot 4.8 | 未来拟直接用原生导出、正交相机、精灵面片、空间查询、导航区和资源加载接口 | 不把内置车辆当完整车船系统，也不让场景文件持有存档权 |
| 现有 Pixi / Tauri | 保留桌宠、聊天、凭据、设置、焦点和会话协调，沿用原世界作对照。新世界需另做进程通信与停机交接 | 不把网页命令权限直接套到原生子进程 |
| Jolt Physics v5.7.0 | 首轮借鉴驾驶与浮力测试。若复杂约束确需 C++ 库，再评估按 MIT 直接引入已核准子集和必要通知 | 样例应用、键盘映射、测试场地和模型不随游戏交付。外部库版本不等于 Godot 内置后端版本 |
| OpenTTD 16.0 | 研究道路选线、航路多目标和公共交通停站 | 不移植 GPL 车辆系统、订单格式、地图、美术或原作计时 |
| OpenRCT2 v0.5.8 | 研究排队、有限搜索、桥下间隙和接回停靠路径 | 不转载程序或游乐设施资源，不要求玩家拥有另一款商业游戏 |
| Cataclysm: Dark Days Ahead 0.I-1 | 研究定义继承、配方整理、活跃区装卸与车辆缓存 | 另写本作数据格式、道具表和内容编译器，不分发原作规则包或素材 |

## 1　Jolt Physics 的轮子和螺旋桨

[jrouwe/JoltPhysics · cf16769bb0](https://github.com/jrouwe/JoltPhysics/tree/cf16769bb0ede9c45d57d06068ff0689e9702f5c)。这是一套 C++ 物理库。下列范例与车辆内核源文件头均有 MIT 标识，[根许可](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/LICENSE)附署名和保留许可条件。游戏中手感参数、车船造型和输入契约由本作另定。

**车为何先刹再倒。** [VehicleConstraintTest.cpp](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/Samples/Tests/Vehicle/VehicleConstraintTest.cpp#L36-L50)把车身和轮胎接地探测拆开，提供射线、球扫和圆柱扫三种探测器。[ProcessInput](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/Samples/Tests/Vehicle/VehicleConstraintTest.cpp#L176-L217)在请求反向时将速度转到车身局部，仍在反向运动就撤推力、加刹车；手刹另行撤掉油门。[PrePhysicsUpdate 中的控制器交接](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/Samples/Tests/Vehicle/VehicleConstraintTest.cpp#L230-L246)把前进、转向、刹车和手刹交给控制器，又把探测器交给车辆约束。维持相同输入即可针对探测法做对照。

[VehicleConstraint.cpp 的 OnStep](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/Jolt/Physics/Vehicle/VehicleConstraint.cpp#L186-L239)依据活动状态和步序在完整检测与简化检测间调度。用旧接触时要先检查承载物还在，失效则丢弃接触并恢复悬挂长度；完整检测会先清理旧记录，再从当前变换求轮心和悬挂方向。上一次车轮碰到的路面可能已在换块时退出。

**船尾有水才推进。** [BoatTest.cpp](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/Samples/Tests/Water/BoatTest.cpp#L85-L91)按位置与时间产生波面。[PrePhysicsUpdate](https://github.com/jrouwe/JoltPhysics/blob/cf16769bb0ede9c45d57d06068ff0689e9702f5c/Samples/Tests/Water/BoatTest.cpp#L113-L157)从质心附近三处水面估计局部法线，按船与漂浮桶分别选浮力、线性和角阻尼，调用浮力冲量。随后检查船尾推进点是否浸没，满足条件才在偏离质心的位置施加前进与转向冲量。此例只有简化水面，传入的水流速度为零，也没有本作的泊位、载货或潮间支汊。

**落到本作。**

- CAR01 入港时，按住 S 先停。即使已经停住，仍要松开再按 S 才倒车，防止一脚长刹撞到车后的犬。这一条比上游示例多了输入边沿检查。CAR06 满载上坡和 CAR11 拖车过坎使用同一输入带，比较三种探测的轮跳、路肩漏检、底盘接触与每步消耗。
- BOAT02 靠岸减推力时保留余速。BOAT04 满载吃水变大，低潮改走主槽。BOAT05 与被拖船各保留 VID、质心和联系点，松缆后两船延续自己的速度。先试艏艉左右四处浸深，叠加实际水流、船型阻力与受限扶正；帆船与划艇不用螺旋桨例的控制方式。
- 近处玩家、追逐和实际接触逐步复查。上游简化接触只启发远处成本控制。承载面 ID、内容代次或世界原点变动时丢弃物理句柄重新查询，存档只认语义支撑面和状态。
- **复用门槛。** 首轮用 Godot 公开空间查询写本作控制器。独立 Jolt 方案先核查目标 ABI、构建开关、坐标和体积单位、第三方声明、导出依赖、接触回放和关闭回收。若需另载原生库，按批输入与状态快照做窄接口，同一动态体只归一个求解器。不能假定启用 Godot 的 Jolt 后端就能在脚本里调用上述样例的全部 C++ 对象。

**故意打断。** 让前轮已上坡、后轮仍在上一个地块，临时卸载旧块并重开。合法结果是旧支撑仍被引用，或从已验几何重新接地。再把同一辆车驶过桥下航行的船，两者可以在投影中相交，物理接触只可能发生在桥墩、桥底或实际同层的表面。

## 2　OpenTTD 从哪条路到哪个泊位

[OpenTTD/OpenTTD · c86acf0b05](https://github.com/OpenTTD/OpenTTD/tree/c86acf0b05839aa7b973bef5f8591a60caa8a13a)。所查四个实现文件头均写 GNU GPL version 2，[COPYING.md](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/COPYING.md)另注明第三方例外。本作只取寻路问题的拆分方法，自行定义路网、方向、道路成本和水道规则。

**先找合法出口。** [yapf_road.cpp 的 SlopeCost 和 OneTileCost](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/pathfinder/yapf/yapf_road.cpp#L37-L74)查看连续地块中心的高差，并给平交道等情况计附加成本。[ChooseRoadTrack](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/pathfinder/yapf/yapf_road.cpp#L344-L389)先根据入口方向筛可达方向，再搜路径；回溯时只缓存有限段内要做选择的位置。[roadveh_cmd.cpp](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/roadveh_cmd.cpp#L634-L701)按方向、高差和相对范围筛前车，同距时按车辆 ID 择一。这里也有值得避开的反例。其阻挡计数超过阈值后可能忽略前车，本作会等候、改道或请求拖援，不允许久等后穿过另一辆车。

**一个港口有多个可泊终点。** [yapf_ship_regions.cpp](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/pathfinder/yapf/yapf_ship_regions.cpp#L135-L143)以相邻连通水片扩展候选。[FindWaterRegionPath](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/pathfinder/yapf/yapf_ship_regions.cpp#L183-L224)把船所在水片设为搜索目标，把符合条件的码头水格加入多个搜索起点，反向找回到船的路径。处于同片就直接返回该片，查不到路返回空，输出长度受限。这能解释为何“离码头最近”与“从这片水能进港”是两道题。

**走到不等于停过。** [order_cmd.cpp 的 GetNextDecisionNode](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/order_cmd.cpp#L327-L352)跳过可确定的中间项，遇到需判断的条件或改装操作停下，并用跳转次数防循环。[ProcessOrders](https://github.com/OpenTTD/OpenTTD/blob/c86acf0b05839aa7b973bef5f8591a60caa8a13a/src/order_cmd.cpp#L2095-L2124)把装载中、离站中和经过目的地分支处理。车路过站牌还没有完成接人，公共船靠到港区也尚未完成旅程。

**落到本作。** RD05 与 WA02 都连接 W050 和 W052。高厢车先排除限高和弯径不合的边，再比较绕行、坡度和等候。船以可接岸的泊位集合为目标，按船宽、吃水、潮窗和可用时段筛选。单向闸、逆流和时变潮位使正反成本可能不同，反向搜索只用于静态可达性或正确反转的边。预计到达潮窗要从当前船位沿正向时间复算。近岸仍须核对净空、可用缆柱和同一条人犬跳板。公共班次才有停站进度，玩家驾驶时导航仅提示走向。

**故意打断。** W052 最近的泊位被货驳占住，较远一个只够浅艇。BOAT02 可选远位，BOAT04 应进入可等待水域或回主槽。以同一批状态重新载入，泊位只能被一艘船预订。改变潮窗后旧规划作废，路过、等待、系泊、放下跳板、乘员交接须逐项可区分。

## 3　OpenRCT2 排在桥上还是桥下

[OpenRCT2/OpenRCT2 · 7a2f140c39](https://github.com/OpenRCT2/OpenRCT2/tree/7a2f140c39b66336139468ed0892de1d1b1fc6a0)。[许可正文](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/licence.txt)与两个所读 C++ 文件头写 GPL v3，[项目说明](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/readme.md#L147-L147)另列 v3 或后续版本。[运行要求](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/readme.md#L74-L74)明示需要 RollerCoaster Tycoon 2 原版文件。本作没有获取这些商业数据，也没有把该项目当成可独立分发的完整素材游戏。

**队尾是一处可走到的位置。** [GuestPathfinding.cpp](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/src/openrct2/peep/GuestPathfinding.cpp#L171-L192)在路径连通边上再叠加指示牌允许通行的方向。[ChooseDirection](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/src/openrct2/peep/GuestPathfinding.cpp#L1224-L1244)分别限制单条搜索路径经过的岔口数和整次搜索检查的格数。[找路历史](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/src/openrct2/peep/GuestPathfinding.cpp#L1327-L1361)保存没试过的出口，全部试完可以恢复允许集合，换目标会清理历史。[GetRideQueueEnd](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/src/openrct2/peep/GuestPathfinding.cpp#L1698-L1742)先找高度匹配的入口，再沿路径追队尾，并考虑坡向变化。隔壁平面坐标相同的楼梯口未必是这条队。

**船什么时候回到固定通道。** [Vehicle.BoatHire.cpp 的可达性检查](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/src/openrct2/ride/Vehicle.BoatHire.cpp#L461-L489)逐一查看同一格内的元素，跳过幽灵预览，检查目标高度是否吻合水高，以及其他元素是否侵入带余量的高度区间。[TryReconnectBoatToTrack](https://github.com/OpenRCT2/OpenRCT2/blob/7a2f140c39b66336139468ed0892de1d1b1fc6a0/src/openrct2/ride/Vehicle.BoatHire.cpp#L75-L99)在碰撞允许后才更新轨道位置、方向、进度和运行状态。这是游乐船回轨的具体处理，不能推成真实港口驾驶或连续流体仿真。

**落到本作。** W050 客埠将候船队列、登船槽和公共绕行步道分别标注。人、犬、拖行箱、轮椅和搬货小车检查净宽与坡向。排队者只预订可达队尾，不因船已经靠稳就直接进入舱内。换船或临时封线重算可用队位，不清掉已经确认的票与队序。BOAT07 以实际坡板长度、艏角、靠岸高差和脚底可行面判断能否登岸。游乐船“回轨”仅启发自由航行与低速泊靠辅助的控制权切换；本作辅助要明确选择、随时可撤、按物理轨迹渐进靠稳。

**故意打断。** 桥上路人和桥下候船者投影重合，队尾刚好在坡道转折。临时封掉一条单向口，让下一班船换到邻泊位，随后暂停读档。观察谁能听到通知、谁先改道、队序如何保留。桥上路人既不能隔层插队，也不会凭屏幕距离成为接管事件的目击者。目击需独立核视线、距离与当时注意状态。

## 4　Cataclysm: Dark Days Ahead 让定义与经历分开

[CleverRaven/Cataclysm-DDA · 7b2efa5cea](https://github.com/CleverRaven/Cataclysm-DDA/tree/7b2efa5cea38e4d4d97dd0e63b28b9148623da59)。[根许可](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/LICENSE.txt)标明 CC BY-SA 3.0 Unported，字体和若干库另列。这里只研究数据组织和加载顺序，不把 JSON 道具表、文案、数值或资源抽出来换名字。

**作者先写哪个文件不该决定游戏结果。** [generic_factory.h 的 handle_inheritance](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/generic_factory.h#L231-L255)解析 `copy-from`，可引用具体定义或抽象模板，找不到就先保存待决记录。[finalize 与 check](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/generic_factory.h#L399-L416)再处理待决项、清理模板、更新索引版本并提供逐项检查。[item_factory.cpp 的 finalize](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/item_factory.cpp#L1513-L1549)冻结静态模板，分两轮处理物品，并将未作废、未被排除的配方登记回结果物品。可由成品查做法，也能避免每次查看背包都扫全部配方。

**定义相同，实物仍不同。** [recipe.cpp 的 load](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/recipe.cpp#L158-L186)区分抽象定义、练习与正式产物等类型。[finalize](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/recipe.cpp#L589-L615)在普通分支把外部和内联需求合并，整理重复项并决定默认容器。[create_results](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/recipe.cpp#L790-L826)按批次创建成品，有些情况还保留分配的材料，并检查可否合并按量计数的产物。本作的固定装具、借用品和故事实物即使图标相同，也不能依靠名称或重量合并。

**车辆跨边界，先补齐邻块。** [mapbuffer.cpp](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/mapbuffer.cpp#L119-L135)查绝对子图坐标，内存没有才尝试反序列化。[map.cpp 的 shift](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/map.cpp#L7949-L7986)限制单次平移的子图跨度，更新绝对位置及相关缓存。[内部网格与边缘](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/map.cpp#L8015-L8055)分别移动已有子图和读取缺边，重建车辆层缓存，等所有子图齐备后再更新新增区域，避免边缘对象过早结算。[actualize](https://github.com/CleverRaven/Cataclysm-DDA/blob/7b2efa5cea38e4d4d97dd0e63b28b9148623da59/src/map.cpp#L8627-L8649)还能看到车辆刷新、距上次触及的游戏时间和车内物品处理。本作快艇、高速车与分离犬需要多个关注区，不能直接采用单个按格平移的活动窗口。

**落到本作。** 由共同船舱模块模板派生小艇与货驳允许的组件。编译时解析依赖和显式继承，列出循环、缺失模板、图集及槽位冲突，冻结后生成“成品 → 配方”“配方 → 来源”“车型 → 合法槽”的反向索引。改装前先检查安装工具、容量、替换件去处和是否挤占已用犬位。按一次事务交接旧件、装上新件、更新重量与吃水，若导致当前船无法安全离泊就提前说明并拒绝该配置。练习只改练习记录，不凭展示动作产出第二件实物。

**故意打断。** 装有一件借用模块的船刚横跨两块，舱内还有故事实物。新块先就绪，旧块晚到，玩家随后退出。重开只允许一个 VID、原货位、同一条借用约定和同一件故事实物。再故意拿掉模块定义，预检应指出依赖链并保护原档。离线时间不增加磨损、饥饿或事故。

## 5　四套方法怎样在一次换乘里合起来

| 玩家看到的动作 | 只有哪个环节能改变结果 | 遇到中断时检查什么 |
| --- | --- | --- |
| 在 W050 购入 CAR01，开到船坞 | 登记、资金、钥匙和 VID 由一次购置提交改变。导航只建议 RD05 的转弯 | 回执丢失仍认原请求，不发第二辆车。经过试验桥时高差筛掉船只，前车堵住则等或绕行 |
| 在 W052 驻车，把同一件借物装上 BOAT02 | 停稳验车门和脚位，保管权在交接触点移到指定货位，按装载重新算吃水 | 卸下前关窗物品在车内，确认后关窗只在指定新位置。不能重放取物画面再领一次 |
| 找队尾，让犬沿跳板上船 | 排队核楼层、路径和队位。按舱位接续安全约束，转驾驶后清旧输入 | 换泊位触发局部重算，已登船的成员保留原座位。NPC、犬、货箱不共享占用槽 |
| 靠自己操舵走 WA02 回 W050 | 船壳和水域决定运动，潮窗与泊位预约决定建议路线。到达水片、靠稳和下船分开 | 螺旋桨出水失去推力，停桨后继续滑行。读档不续按推力键。车留 W052，不能随主人转移到 W050 |
| 另一次在游戏里抢占同型艇 | 实际持有人与登记所有人分开。目击者只记当时能感知的事实，传闻与报案另排事件 | 换区不洗掉来源，首位目击者未报告前巡逻方不会凭空知道全部经过。归还和修复结果各生效一次 |

这五行是后续可复现的设计试题。四个上游项目各自只解释其中一部分，完整换乘、驾驶、手部接触、人犬约束、警戒、返程、剧情和唯一存档由本作定义。旧研究里的 [Luanti 与 Endless Sky](open-source-game-study.md) 分别补充依赖排序和异地任务货物。沿用这些问题拆法时，仍由本作统一的事件解释与事务提交生效，不同时运行多份第三方游戏循环。

### 复查和放行

[源码索引](engine-source-index.json)共九个仓库、52 个文件，含 27 个实现、5 个示例、3 个工程清单、6 个说明和 11 个许可文件。每项给出发行标签、完整提交、原文及原始下载地址、Git blob、原始字节数、SHA-256 和核读行段。可据提交重取原文，先比 Git 树中该路径的 blob 与文件摘要，再按含两端的行号定位。核读的是所列片段，未完整审计仓库，也没有运行上游样例。

若后续正式引入代码，先记录实际文件、修改、依赖树、构建方式、所选许可、署名位置和适用源码提供条件，核准后才进入发行清单。若只研究机制，保留问题、输入输出和自有反例，独立写本作算法与表。代码许可和地图、角色、字库、图标、车辆外观、音频、商标、额外数据各自核对。本轮仓库仅增加文档和定位元数据，未复制上游实现与素材，也未取用任何商业游戏的泄漏代码或原版资源包。
