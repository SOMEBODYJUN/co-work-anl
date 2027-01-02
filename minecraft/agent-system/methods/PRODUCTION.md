# 从可玩的决定到锁版工程

先读相应的[体验](EXPERIENCE.md)、[实际工程](../../README.md)和[工作运行办法](../START.md)。从一次完整行为做起，例如玩家在不同角度看到什么、靠近时谁先反应、使用后哪些东西真的改变、离开再来还剩什么。先让这些关系在真实世界里成立，再扩体量和细节。自主选择题材与资产，不限原版。

## 先拿到真实制作环境

1. 从仓库根 `python agent_work.py context "$JOB"` 读生产单，按[正式入口](../START.md)的同一模式认领，再 `python agent_work.py stage "$JOB"`。进入返回的独立工作树，拟交回的文件按仓库相对路径制作。只编辑自己负责的文件，多人碰同一注册、语言、声音表或生成器时，由负责集成的人合并条目、核对版本，禁止整表覆盖。
2. Python 入口 `python workstation.py bootstrap`、`python workstation.py doctor --graphics`、`python workstation.py build`。优先用本机已备且与当前工作树兼容的状态目录，按工作站帮助使用全局参数 `--state-dir`；**同一状态目录串行使用**，勿同时在主检出和候选树启动不同构建或客户端。锁版 1.21.1、NeoForge 21.1.269、JDK 21。若编译签名与示例不合，在准备好的工作站执行以下命令直接核对，切勿盲抄新版教程。
   
```bash
STATE=$(realpath .state/minecraft-workstation)
JAVAP=$(find "$STATE/toolchain/tools" -name javap -print -quit)
"$JAVAP" -protected -classpath "$STATE/build/moddev/artifacts/*" net.minecraft.world.level.block.Block
"$JAVAP" -protected -classpath "$STATE/build/moddev/artifacts/*" net.minecraft.client.model.EntityModel
```

3. 集成模组的源码根为 `minecraft/mod/src/main/java/com/pineapple/workstation`，资源根为 `minecraft/mod/src/main/resources`。看 [注册入口](../../mod/src/main/java/com/pineapple/workstation/PineappleWorkstation.java)、[物品注册](../../mod/src/main/java/com/pineapple/workstation/content/PetHabitat.java)、[放置逻辑](../../mod/src/main/java/com/pineapple/workstation/content/DogHouseKitItem.java)和[哨子拦截](../../mod/src/main/java/com/pineapple/workstation/gameplay/CommandWhistle.java)。内容命名空间 `pineapple_workstation`，下文记作 ns。小游戏规则可先试原版系统、资源/数据包；需要新交互、AI 或表现时用注册类、客户端模型及事件。已有模组先核锁版、许可和共同运行；未核准的候选不能成为必需入口。
4. 每域交给制作者一份能指向同一实物的说明。资源 ID、布局版本及局部坐标、玩家看到的前后差异、触发方和状态持有者、事件时刻、交互对象、资产路径、失败或重入、可推翻的检查。可用图、表、源码和现场记录分开表达。交接者先重述最难的相交点并做出它，意见不同用实机决定。按运行说明逐个 `--install` 交制作文件，`--evidence` 附许可范围内的证据，整合后在合并版本上再验证。

## 建筑与关卡

- 从形制找构造逻辑。查相近时代地区的可见入口、台基、券拱/梁柱、封闭面、材料接缝、后期扰动。用体量和构件形成身份差异。虚构改建说明“谁为什么改、留下什么痕迹”。先出远处识别的轮廓、中段转向的构图和手边可操作细部，避免均匀铺贴。
- 用同一局部原点画平面与纵横剖面，标 X/Z、朝向、地面方块顶面 Y、净高、上覆层与基础，编号对应三维包络。连通表之外给每个端口的坐标、朝向、开口、外侧接点、地板高度、可旋转方向、照明、禁占区域。转接缝检验两侧反向且相邻，含台阶、栏杆、门扇、转台和双向人犬退路。方向、文字、线索和资源中的朝向一起旋转；有不对称语义时禁镜像。旧[连续生成规格](../../design/tombs/generation-spec.md)可作起点，尺寸按实测调整。构件边界、统一轴心与接缝的取舍参照 [Burgess 和 Purkeypile 的 GDC 讲稿](https://media.gdcvault.com/gdc2016/Presentations/Burgess_Joel_Modular%20Level%20Design.pdf) 中 Footprint、Pivot、Transitions。
- 用与实际制作同源的数据产生方块和剖面。手工可用结构方块在副本导出，再核内容；脚本可写 `data/ns/structure/名称.nbt`，压缩 NBT 含 DataVersion、size、palette、blocks、entities，块条目局部 pos、state 与可选 nbt。锁版资源 JAR 的 `version.json` 可复核本版 world_version=3955、data=48、resource=34。也可用 Java 生成各段及可重建的结构数据。分开“保留原位”和“清为空气”，核对被占用位置、边界、流体、支撑、足下安全和取消后的状态。先在空白试验区核端口，再进入条件相符的真实地形。
- 每个选择点从来路、近身、背向和回程各看一次，标先见物、后显物、视线遮挡与可停步位置。动作点要有眼位、目标命中盒、距离与无阻的射线；按当前交互范围实测，不能仅凭屏幕能看见就算够得着。玩家与菠萝都要落脚、转弯和掉头。低通道、楼梯顶、门轴、桥沿、回廊和中断时实体夹位逐个验证。抽象图可达不足以证明 AI 能通过。
- 定出第一次安全观察、风险进入线、最后能改变主意的位置和后果发生处。误入、绕挖、搭桥、飞跃机关、先从出口进入、携带或放弃物件都试。不要用大量不可破坏方块补设计空洞。观察走错的人依据了什么，优先改视线和空间关系，再补提示。

## 从地形到社会

查锁版资源中的 `data/minecraft/worldgen/structure_set/trial_chambers.json` 与 `worldgen/structure/trial_chambers.json` 区分候选分布和结构本体。设计选区时，先定义地貌、生物群系、岩层厚度、水面、入口及出口接地、与村落和已有建筑的冲突。分别确定小型偶遇与大型远征的相对密度。使用多组实际种子采样出生地附近与远区，记录可遇间隔、因条件不足而被弃置的数量、入口是否可认和可达，再改权重与分布。

原生路径可由 `data/ns/worldgen/structure_set` 选点，`structure` 决定类型和地形规则，`template_pool`、`processor_list` 与刚性模板拼接。生物群系小特征用 [biome modifier](https://docs.neoforged.net/docs/1.21.1/worldgen/biomemodifier/) 评估。多出口闭环需预验整体或用自有规划器。按世界种子、维度、候选区块、版本和用途拆随机流，装饰改动不改任务地址。跨区按相交包围盒分片，不依赖玩家到达顺序；自然生成、预制地图和命令放置分别取证。既有地块不擅自回填。

把实例地址、入口、布局版本、已验证状态、旧交接记录和物件归属关联起来。入口不存在时不能发确定坐标。聚落放在有日常活动与交通理由的位置，传闻、委托和结算分别存，留独行和拒绝路径。让 NPC 信息受时间、到场和关系限制；模拟一次抢先发现、迟到、角色离场和交易中断，检查同一件东西不会再发一次。回到地面时应能辨别这趟改变了谁。

## 原创方块、器物与交互

- 先决定器物为什么会在这里，细看口沿、腹、足、拼接、磨损或表面沉积。画出轮廓、开盖方向、容积与支撑，定拿取、背包、地面、手持和摆放尺度。至少用一个能看懂的外形差别表达状态，颜色再强化。定掉落、堆叠、耐久、耗材、交易、丢失和误用后的真实规则。容器和内物的历史可以不同。
- 在模组总线注册 `DeferredRegister.Blocks`、`Items` 及需要的 BlockItem，按[方块说明](https://docs.neoforged.net/docs/1.21.1/blocks/)检查属性、朝向、默认状态、外形和碰撞。小而有限的外观用 BlockState，大量/可变内容用[方块实体](https://docs.neoforged.net/docs/1.21.1/blockentities/)并在修改后 `setChanged()`，另处理客户端同步。随物品的状态用[数据组件](https://docs.neoforged.net/docs/1.21.1/items/datacomponents/)定义持久与传输编码。全局实例或结算可用 [SavedData](https://docs.neoforged.net/docs/1.21.1/datastorage/saveddata/) 并在变更后 `setDirty()`。勿把每个实例的状态写在注册单例字段。
- 交互先以主手、副手、潜行、命中实体/方块和持哨分别试。项目的指令哨会在近距离截获右键，保留其紧急停战，机关另设明确操作。参见 [1.21.1 交互顺序](https://docs.neoforged.net/docs/1.21.1/items/interactionpipeline/)。服务端复核距离、视线、所有者、实际物品、实例状态；无关动作放行，已处理的避免两手/两端重复。先核空间和库存，明确写入点、反馈与补偿。稀有物要能解释破坏、放回、满包、死亡和重载后去了哪里。
- 客户端资源以 `assets/ns/` 为根。每个方块的 `blockstates/id.json` 用 variants 或 multipart 对应 `models/block/id.json`；背包模型放 `models/item/id.json`。在 0–16 的基准盒内先分主次体块，再用 elements、面 UV 与小尺度凹凸做口、脚、把手和嵌件。按实际占用定 shape，模型不会自动改碰撞。纹理用 `textures/block`、`textures/item`，语言用 `lang/zh_cn.json` 与必要回退。掉落、配方、工具标签分别在数据包核对。[锁版模型](https://docs.neoforged.net/docs/1.21.1/resources/client/models/) 与[批量生成](https://docs.neoforged.net/docs/1.21.1/resources/client/models/datagen/)可用于检查状态变体。

## 实体、伙伴与动画

先定生态位置、可辨轮廓、休息地、视听感知、激活/脱离半径、与玩家/狗/同类的关系、逃跑或消失后的后果。把一次具体行为拆为发现、前兆、承诺、有效接触、回收与冷却。列出中途目标消失、失去视线、卡路、被打断和卸载时谁停止追踪、谁仍可受伤。避免每 tick 扫整片世界。

注册 EntityType、碰撞尺寸和适用的属性、目标、生成条件。根据行为选原生 Goal/导航或自有逻辑；服务器决定命中和状态。用[实体同步](https://docs.neoforged.net/docs/1.21.1/networking/entities/)传自己的阶段、朝向与起始 tick，需持久的另存实体数据。客户端经 `EntityRenderersEvent.RegisterRenderers`、`RegisterLayerDefinitions` 绑定渲染器与模型层。自定义骨架可用 `MeshDefinition`、`PartDefinition.addOrReplaceChild`、`CubeListBuilder`、`PartPose` 和 `LayerDefinition.create`，贴图放 `textures/entity`。用 javap 检查实际方法签名，客户端类不要在服务端初始化。

转轴放真实关节，父子相对坐标、左右 UV 与模型原点统一；每次姿态从默认姿势计算。按一个游戏时钟加渲染插值驱动前摇、接触、复位，步幅跟实际位移。近看脚底、持物点、嘴和铰链，远看剪影预警，侧看命中帧与碰撞。试快慢、转身、停下、遮挡、被击断、重载和刚进视野，防累积漂移或重播伤害。动态物件也可用方块实体渲染或展示实体，不能以静止摆件代替有作用的生物行为。

[菠萝](../../mod/src/main/java/com/pineapple/workstation/gameplay/PineappleDog.java) 保留 FORTE、0.94、已冻结骨骼和左右斑纹。按标记、UUID、归属、生命/倒地、牵绳、坐下、战斗与距离核实真实伙伴。用既有动作或外部事件联动，不给第三方实体强加同步字段，不强制覆盖停战或照料。到位后才触发近身行为，寻路不成就中断，给玩家另一条可理解的办法。

## 美术、粒子与声音

在实际地貌旁取材质样本，定母材、结构边、使用痕迹、湿干与少量焦点色。按近邻方块的像素密度和色阶绘原创纹理及 UV，转角、顶部和背面也检查。先做平铺，再做局部变化；只在有因果的地方增加污渍。低频体块和明暗导视，中频构件讲年代，近看纹样给线索。视差或发光不能代替真实照明、碰撞与可见性。粒子锚定接口，限制范围、数量和寿命，低粒子设置仍可辨别。

每个声源交清事件 ID、世界坐标或随身声、起止生效条件、音量、频次、衰减与字幕。环境底、材料接触、危险、回应留出空隙；用远近、方向和遮挡前后对照决定是否需要额外混响或专门的室内逻辑。音乐只在情绪转折需要时用原创，环境音和短拟音也分别制作，拒绝抓取受保护配乐。配音用原创对白和许可声线，跳过或打断仍能回看关键内容。

按 [声音文档](https://docs.neoforged.net/docs/1.21.1/resources/client/sounds/) 注册 SoundEvent，文件 `assets/ns/sounds/path.ogg` 用实际 Ogg Vorbis，定位声用单声道。事件映射在 `assets/ns/sounds.json`，例如 `{"action.latch":{"subtitle":"subtitles.ns.latch","sounds":["ns:action/latch"]}}`，替换 ns、补对应语言和 `sounds/action/latch.ogg`。先排查日志中的缺件。映射内若错写成 `ns/action/latch`，会尝试从 `minecraft:sounds/ns/action/latch.ogg` 加载。保留冒号、去掉扩展名、检查大小写、注册键与资源根对应，重新加载后再实际触发。长音按需 stream。世界声由服务端统一发起，避免客户端同播；循环声在事件结束、离开或换世界时停止。按[混音复核](../review/README.md)获取现场信号，**单独试听**并比较静音可读性。维持外部依赖非音频策略。

## 工具不够时

先用工作站内已有工程、模组和锁版类验证最难一步。依赖候选在副本逐个试，记录来源、具体版本、许可、音频范围、冲突、构建、真实输入输出和撤销。查 [ModCrafting 上游能力表](https://github.com/newstarbar/ModCrafting/blob/release/docs/core-contracts.md) 与 [README](https://github.com/newstarbar/ModCrafting)：所查版本声明 NeoForge 路线能生成部分物品/方块，内置 Observer 面向 Fabric 1.21.4，不能据此认定本工程的实体、动画与实机验证已支持。若再试，从隔离工程指定锁版生成一件有状态物件，比对注册、资源、交互、Gradle 和同一客户端实测。未实测不接为必需依赖，不运行宿主自动安装。

若现有工具做不到，生产者可主动建工具工作，在工程目录附可复现输入、调用、输出与反例，换执行者用另一个素材验证再推广。资源不足先重用成熟实现或缩小验证范围，明确保留的玩家选择和未验证表现。缺真正的声音、结构、动画、模型或互动不能降格为文字或静物过验收。后续见[试玩](PLAYTEST.md)。
