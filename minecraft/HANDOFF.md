# 当前断点：菠萝初版已实机验证，古墓设计完成初稿

用户 2027-01-02：优先完成菠萝、指令、衣物、犬绳、碗、木屋与软窝。家庭建筑降低优先；下一主线为一人一狗的恐怖古墓探索。先定结构，再搭建与生成。普通修改、提交推送已授权。

## 已有成果

- MC 1.21.1 / NeoForge 21.1.269 / JDK21 / Gradle9.2.1，统一入口 `python workstation.py`。
- [预制环境](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/minecraft-workstation-env-v1)、[独立冷恢复验收](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53276291012)保持有效；增加 DTN 后的[新系统冷恢复53282596500](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53282596500)全部通过，并下载产物核验真实客户端、81模型和皮肤路径。证据见 docs/BOLUO-ACCEPTANCE.md。
- `a26a007` 已推送菠萝、指令哨、狗屋与固定 DTN 准备器。`build/bootstrap/play/smoke` 自动复核本地 DTN 源树。缺缓存时先过滤获取固定提交，不重新研究安装。
- 菠萝为原生 DTN 狗，独立长腿垂耳模型、左右不同的耳色与斑点，碰撞约 0.78×1.105 格。原始照片目前不在工作区，模型依据仓库旧插画，身体背面斑位不能称为照片精确复原。
- `/boluo adopt`、`follow/sit/attack/active/peace/status`，专用哨右键指定、潜行右键停战。主动仅索敌 MC Enemy；普通村民可手动指定。拴住不能攻击。详见 [操作说明](docs/dog-gameplay.md)。
- 两次独立真实客户端通过 16 项核心玩法检查，见 [证据](evidence/dog-gameplay.json)。包含同 tick 停战、20→16 后不再攻击、主动打尸壳、跟随、主人校验、牵绳与存档重载。多人/跨维仍未测。
- 原生鼠标实机已看见皮夹克与牵绳。木屋套件 5×5×4，放置不覆盖；实机发现食盆默认含水，已显式设 false 并重建、重启、重新放置，方块状态确认 dry_bowl_confirmed。随后以骨头右键认领犬床，原生界面存入8块牛肉，衣物/项圈/床归属/食物均在重启后保留；近身哨子不触发村民交易，潜行哨切回停战。完整见 [验收](docs/BOLUO-ACCEPTANCE.md)、[客户端记录](evidence/dog-client.json)。
- 古墓 [16 类/64 例目录](design/tombs/README.md)和连续主世界生成规格已完成初稿。64 个带房间角色的干路图不同，逐一删除任一干路后仍通向至少一个地表出口。抽象图验证不代表实体建筑或 AI 寻路已通过。
- 正版小说抽读 43 个公开正文页、18 页目录，考古 H0–H13 与模组来源逐项记录；未通读全部小说。64 例为原创结构/遭遇，不是原作地图复刻。详见 [查阅台账](design/tombs/research-ledger.md)。

## 当前运行与路径

逻辑状态 `.state/minecraft-workstation` 指向 ASCII 实目录 `.state/.state/pineapple-runtime-2bee24c7d2d5`，只在当前机器成立，不打进发行包。主工作站游戏已正常保存退出。测试世界 `Pineapple Cloud Probe` 是旧平坦技术场景，不是正式生存地图。旧原版狼 `probe_pet` 与独立 DTN 菠萝 `pineapple_companion` 不要混淆。测试狗屋一号在 30,-60,30 附近；修正版二号门口 44,-60,29，床 44,-60,31，碗 42,-60,29。独立床40,-60,29、独立盆38,-60,29。[565KB测试世界](fixtures/README.md)已入Git，恢复36文件逐字节一致，环境消失后无需重新搭这个测试场。

`play` 长驻会话，其他工具通过 `ui '<JSON>'` 跨进程控制原生 X11。菜单用 click，游戏内用 button 避免移动鼠标影响视角；button=3 为右键，可用 modifiers:["Shift_L"]。每次先等客户端日志完成启动，再点击进入世界，不能把 control running 当作游戏加载完成。

## 依赖与交付边界

DTN1.19.4 固定提交 2066dc2 为混合许可，非整体 LGPL。完整上游源码、材质、动画和重编依赖 JAR 只在 .state 本地装配，不进公开 Git/Release。`locks/doggy.lock.json` 固定来源、摘要和边界；`tools/prepare_doggy.py` 在首次检出前排除全部93音频。不得改成完整 zip/JAR 下载，不运行默认全量音频资产任务。

我们自己的代码、模型、配方、证据与设计已入库。尚未交付含新菠萝的用户整合包；对外依赖分发方式须先解决，不把本地开发客户端验收说成用户 Windows 导入验收。

## 接下来

1. 从 F1「灶旁第三碗」开始做独立结构模板原型，随后 N1 水墓，最后 P4 联陵。首轮复用原版刷子/可疑沙砾/陶片，不为基础考古重复造系统。
2. 关键干路冻结后才让同接口模板随机替换。放置器按版本、地形与包围盒校验，墓群主世界连续，不做传送关卡拼盘。
3. YUNG、Better Archeology 等均为候选，不是已安装；逐版核对依赖、资源范围和实际共存后再加入。新增内容只在新世界/副本测试，不回填玩家既有区块。
4. 最终形成用户可导入包；本人 Windows、微软登录、多人、性能大包与完整墓群均未验收。实际个人存档需明确上传/授权同步，正常退出后备份，不覆盖 restores。

旧 Personal Proxy 和桌宠独立保留。本轮不运行或改动这些已发行产品。
