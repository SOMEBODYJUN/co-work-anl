# 菠萝的外观与木狗屋

## 造型依据

这是根据仓库中既有菠萝角色插画制作的游戏初版。可核对的画面有 `integrations/pineapple/src/assets/pet-motion/illustrated/standLeft/00.png`、同目录的 `standRight/00.png` 和 `integrations/pineapple/src/assets/pet/sitting/00.png`。这些图没有提供原始照片级别的标记位置，尤其缺少完整背面与体侧。头脸和胸前按插画取特征，身体两侧、背部与尾巴上的具体斑位属于本次设计。

面对菠萝时，画面左边是菠萝自己的右耳，通体黑色。菠萝的左耳白底带黑斑，两耳下垂，外缘角度略有差别。眼睛是深棕色，鼻梁一颗小点，口吻上面第二颗。前胸从两侧向下收拢成 V 形斑。收腹、长口吻、细腿、后腿较厚的上段和四只脚掌都由实体几何组成。切换正面、背面和两侧检查时，耳色始终跟随同一侧身体。

## 放置狗屋

1. 领养后取出「菠萝的云杉木狗屋套件」。让菠萝在屋外坐下，玩家也站在准备施工的范围外。
2. 面向屋子要延伸的方向，右键点击门口中央的地面顶面。左右各留两格，向前再留四格。整个 5 × 5 地面需要结实、干燥，上方四格要清空。草丛、掉落物和动物也会阻止放置。完成预检后才会施工，失败不消耗套件。
3. 门边左侧栅栏可以系牵绳，右侧食盆可打开。门内有三格宽、两格高的通道和云杉木框、橙色羊毛的犬床。让菠萝站起来，在十格之内手持骨头右键犬床，或双手空置并潜行右键，DTN 会邀请最近的、能行动的自家犬走到床边认领。多只犬同时在场时先让其他犬坐下。
4. 木屋由正常方块组成，能逐块拆改。领养时另发的碗和床可独立放置。皮夹克、羊毛项圈和牵绳都用手持物品右键菠萝。日常指令见[照料说明](dog-gameplay.md)。

额外套件可在工作台按下表合成。使用空闲犬床和食盆，套件会固定生成新的橙色犬床，原床的颜色、名字和认领数据不会转移。

| 左 | 中 | 右 |
| --- | --- | --- |
| 深色橡木原木 | 灯笼 | 深色橡木原木 |
| 云杉原木 | DTN 犬床 | 云杉原木 |
| 干草捆 | DTN 食盆 | 干草捆 |

## 资源与接续

- 本项目编写的 [DTN 模型](../mod/src/main/resources/assets/pineapple_workstation/doggytalents/dog_models/pineapple.json)和[皮肤目录](../mod/src/main/resources/assets/pineapple_workstation/textures/entity/dog/skin.json)由 `RegisterDogSkinJsonPathEvent` 与 DTN 模型加载器读入。保留 DTN 的站坐卧、行走和耳尾动画骨架。覆盖型装备走默认服装模型，逐件检查适配情况，未对所有第三方外观做兼容承诺。
- 皮毛的颜色在游戏运行时取自 DTN 自带的 `doggytalents:textures/entity/dog/classical/wolf_spotted.png`。本项目没有打包这张图。原贴图为 64 × 32，模型使用 2048 × 1024 的 UV 坐标系。每个源像素对应 32 × 32 个坐标单位，每个几何盒子的 UV 展开都在单个色样内。额外的浅薄色块附着在头、耳、胸、腿和躯干上。两侧的斑纹独立放置。
- 固定 DTN 版本的皮肤查找使用 PNG 文件字节的 SHA-1 值。角色绑定值是 `dafb5bb3ba9c2c19085d0d84c7c9aee472d760a2`。若上游更新或资源包替换这张图，升级前应检查色样坐标、皮肤查找与已有存档迁移。更换材质后直接改新领养逻辑不足以修复已有犬只。
- DTN 独有模型、动画、皮肤与贴图沿用[上游授权说明](https://github.com/DashieDev/DoggyTalentsNext/blob/2066dc225aa02829b7eccc7e7f1c3b039b0d36a2/README.md#license)。本地依赖准备与许可边界见[集成说明](dog-gameplay.md#集成方式与来源)。
- [木屋放置逻辑](../mod/src/main/java/com/pineapple/workstation/content/DogHouseKitItem.java)先检查全部格子、权限、世界边界与实体，施工遇到失败会依次撤回本次放下的方块。犬床和碗执行被放置时的 DTN 初始化。套件[物品模型](../mod/src/main/resources/assets/pineapple_workstation/models/item/dog_house_kit.json)使用原版方块材质，[合成表](../mod/src/main/resources/data/pineapple_workstation/recipe/dog_house_kit.json)引用两个 DTN 物品。

## 检查方法

运行 `python -B -m unittest discover -s minecraft/tests -p test_dog_visual_assets.py`。离线检查骨架与落脚、UV 展开边界、非镜像斑纹以及木屋配方、模型与翻译之间的引用。真实游戏中另核对两耳方向、跟随和坐下、穿脱衣服、牵绳落点、食盆界面、认领犬床，以及有障碍物时的放置失败。

[模型矩阵实测](../evidence/dog-model.json)使用锁定版本的 `DTNModelCodec.DOG_MODEL_CODEC` 解析，`ParsedDogModel.create` 烘焙。对每个姿态重置骨架，按 `DogPoseSetups.setupPose` 设置动作。只有姿态允许尾巴自由摆动时才取满血角度 1.73 弧度。通过 `ModelPart.visit` 变换每个方块的八个角求包围范围，落脚基准取模型的 Y = 24。数据代表健康成年犬静态姿势，未计摇头、步态过渡、装备或渲染原点微偏移。

| 姿态 | 最高点（格） | 最低点（格） | 检查重点 |
| --- | ---: | ---: | --- |
| 站立 | 1.132 | 0.000 | 四爪落地，双耳最宽处约 0.709 格 |
| 坐下 | 1.132 | 0.001 | 前脚跟和后臀下缘贴地 |
| 趴卧 | 0.754 | 0.008 | 尾巴三段自然弯曲，最低处离地约 0.027 格 |
| 侧卧 | 0.687 | 0.008 | 头向一侧倾斜，耳缘未穿地 |

DTN 的 FORTE 体型提供约 0.78 × 1.105 格的碰撞宽高，模型系数 0.94，合计渲染倍率约 1.222。碰撞仍是原生犬类的直立方柱。长口吻和尾巴超出前后边界，站立耳尖高出约 0.027 格，卧姿后腿向两侧伸展到总宽约 0.91 格。靠墙转头、狭窄走廊和睡在家具旁边时仍需实机检查。

实机原生右键已验证夹克、牵绳和骨头认领床，重启后验证橙色项圈与夹克同时保存；所选装备未见明显漂浮。实机修复套件食盆的默认含水状态，独立手放食盆也确认干燥。静态与动态证据范围见 [验收记录](BOLUO-ACCEPTANCE.md)。
