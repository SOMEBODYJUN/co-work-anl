# 菠萝之王 0.4.0 · 五景与物件

[运行索引](manifest.json)对应[原始物件表](../../../../docs/pineapple-city/art-phase-2-9/inventory.md)。五张地点底图另配一张银杏树下的近场对阵背景。送笺邻人和街猫由[角色组](../characters/manifest.json)提供。衣装图标、挂架上的衣物、手持道具与穿戴动作分别取图。

## 从原图到屏幕

新图由图像模型参照已确认的[小屋](../../../../docs/pineapple-city/art-phase-2-9/05-home-scene.png)、[门厅与后廊](../../../../docs/pineapple-city/art-phase-2-9/06-hall-corridor-scenes.png)、[小径与球院](../../../../docs/pineapple-city/art-phase-2-9/07-path-court-scenes.png)和 02、03、04、09 物件图重新绘制。原评审图中的标题、格线和编号都留在文档中。正式美术保留完整像素尺寸、透明边和原色。透明图集 `prop-*.png` 是模型直接输出。七张 RGB 背景原稿保存在 [originals](originals)，同名生产图在本目录，唯一区别是写入完全不透明的 Alpha 通道。每张图的输入与输出摘要在 `sheets`。

| 场景 | 底图和定位 | 叠放与操作 |
| --- | --- | --- |
| W001 小屋 | [室内](scene-home.png)地板像素矩形为左上 (164,279)、右下 (1374,883)，映射到 8 × 6.4 米。门前台阶中心在横坐标 2.663 米。 | 近墙木门与左墙窄门来自 [joinery](prop-joinery.png)。短帘从 [doorkit](prop-doorkit.png) 取，五态雨柜和书架来自 [cabinet](prop-cabinet.png)。左下方的绿植、布篮和地毯留在底图。 |
| W002 信箱门厅 | [门厅](scene-atrium.png)北墙止于第 309 行，砖面止于第 727 行。墙体、地面与台阶独立投影。 | 亭架、灯罩和门框背墙取自 [civic](prop-civic.png)。室外住户门 prop.frontgate 与屋内木门共用开合原画，单独对齐外墙。铜信箱、地图、转片、慢门与蜡封便笺取自 [post](prop-post.png)。 |
| W004 楼后连廊 | [远廊与步道](scene-courtyard.png)的地面从 (234,440) 到 (1492,804)，两侧花坛留在通行区外。 | 前排石柱和拱顶单独裁取，柱脚按 (6,6)、(12.45,6)、(21,6) 定位。后门 prop.backgate 采用正视图，犬用小门和整扇门独立开合。花箱、制动器、砖鱼分合、长凳、推车使用 post 图集。 |
| W005 银杏小径 | [小径](scene-ginkgo.png)保留远景树篱、花门和弯道。 | [银杏](prop-ginkgo.png)的三种树形按五个树根落点投影。爪印、叶面与叶背、椅下空隙单独采样。[对阵背景](scene-contest.png)的脚线约为图高的 67.38%。 |
| S6-001 转角皮球院 | [球院](scene-ballpark.png)的硬地四边是 x=214、958，y=252、752。映射到 x=0–14 米，y=0–16 米。软院内缘 x=1116、1304，y=337、694，映射到 x=16.5–21 米，y=2–13 米。 | [球门与器材](prop-ballgame.png)、[练习部件](prop-match.png)及[边网](prop-enclosure.png)均独立取样。两道缓滚门共用固定门槛。球、兜网和箱沿分层。 |

`scenes` 中的 `sourceRect` 按原图左上角 x、y、宽、高记录，省略时采样整幅。对应的 `worldBounds` 依次为左、下、右、上。球场分区共享边界坐标，所以草地、砖道和硬地能贴合碰撞范围。[小屋夜景](scene-home-night.png)沿用白天底图的地面与台阶坐标，按 `when` 选择。夜里地板上不留日光斑，庭院映出蓝绿色月光。[窗户与门](prop-night.png)的前两行是夜间开合状态，最后一行是室外犬门。拱柱、近树与围网在 `foreground` 清单中独立排序。底图的原始定位点保存在 `bases`。

`frames` 使用物件编号和状态后缀。每个裁片以左上角为零点，`ax,ay` 是相对原点，`worldScale` 是每个原图像素对应的米数。屏幕尺寸等于原裁片尺寸乘该比例再乘全局每米像素数。地面纵向投影取横向的 0.74 倍，立物不会再次按 0.74 压扁。`offset` 用米表示，先加到世界坐标再投影。若存在 `.back` 和 `.front`，两片合并后与原裁片覆盖范围完全一致，近沿的锚点可能超出局部裁片。仅作细部定位的 `partOf` 记录沿用母图，不能再次覆盖绘制。

## 交互定位

- [坐垫与卧具](prop-comfort.png)的 `seat` 表示坐垫或卧垫的承托点。环扣以 `ring` 对齐，取下牵绳后露出空钩。犬屋、旅行屋、陈列柜和散步簿来自 [house](prop-house.png)。柜内旧簿可用 `P41.book` 的书底对齐柜子的 `opening`。
- [白釉双碗](prop-portions.png)按行从无水到满水，按列从无粮到满粮。后缀 `.水量.粮量` 的两个整数各取 0–4。水与粮使用两处独立锚点，前沿单独取样。
- [湿物沥架](prop-laundry.png)依次按雨披、收伞、擦爪巾记位。000 取空架，001 为 wet，010 为 umbrella，011 为 umbrellaTowel，100 为 coat，101 为 coatTowel，110 为 full。容量为两件。P40 的第三档湿巾也在这张图，其余档和[随身衣装](prop-clothes.png)同表。
- [日用品与痕迹](prop-effects.png)包含粮袋、开瓶、铲袋、积水、路线标记和粉笔痕。手持物采用 `hand`，[撑开的伞](prop-parasol.png)单独取图，伞面宽约 1.27 米，木柄握持点离伞顶约 1.50 米。若动作原画中已经有同件物品，避免在手上叠画第二份。

## 重建和检查

在本目录用 Node.js 与 pngjs 7.0.0 运行下列命令。默认编目只更新本目录的索引。通过 `--convert` 可按 RGB 原稿重新生成生产背景。只有 `--runtime` 会把生产 PNG 复制到游戏资源目录。完整 atlas 仍由合并脚本统一写入。

```sh
node build.cjs --check
node verify.cjs
```

完整重建时执行 `node build.cjs --convert --runtime`，合并角色和环境索引之后执行 `node verify.cjs --runtime`。校验覆盖原图哈希、原图与转换后的逐像素一致性、裁片越界、透明度、前后片拼接、脚点、撑伞高度与握点、昼夜图层、25 档双碗以及拼接区的公共边界。该检查只验证图集和映射。遮挡顺序、交互是否提交、画面表现仍需结合实际游戏截图与操作记录复核。

## 构图审查

[review.cjs](review.cjs) 使用 playwright-core 启动临时浏览器，仅读取已构建的前端。先在临时配置中由游戏保存一份合法的初始进度，再按审查点复制独立测试存档，分别截取场景。可以从仓库根目录调用，按需设置 `CHROMIUM` 指向可执行文件。

```sh
node artwork/pineapple/neighborhood-0.4.0/environments/review.cjs .state/remake-candidate/maodie/dist artwork/pineapple/neighborhood-0.4.0-preview/art-review
```

附加参数可仅检查指定视角，例如 `home furnished arcade hard`。默认取景保留完整的 1100 × 760 浏览器视口。另有 `doorhandle cabinet outside` 三个开合动作测试，先从测试存档进入场景，通过界面选择开合，在动作接触时保留 1536 × 1026 的原画布，便于核对手的落点。这些视图用于看实际渲染器的前后遮挡、落点、接缝与画面密度，不得作为连续行走、已解锁物品或真实玩家存档的证据。
