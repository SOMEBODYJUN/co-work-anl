# 当前断点：读创工作台 v1 已运行，先完成建设前设计

本轮首要依据是用户上传的《云端游戏开发路线》完整导出。6.3 Astra ultra 负责人及两名子代理已逐块读完，并按本轮纠偏改写主线：**边读原文、边分类、边设计、边入库；再组合，再深化**。不再要求先走完整 Claim/Research/Review 链。岗位、机关、恐怖与交易直接按游戏规则设计。菠萝外观和现有 Minecraft 工程保持。

## 直接接续

1. 读 [studio-v1/README.md](design/studio-v1/README.md)、[CONTEXT](design/studio-v1/CONTEXT.md)、[ROLES](design/studio-v1/ROLES.md)、[SPEC](design/studio-v1/SPEC.md)。CONTEXT 对应完整导出及上轮42条需求，不把旧助手建议当成用户定案。1998 是对“约上世纪末”的 v1 具体化，允许后续改版。
2. 按 [首轮执行](design/studio-v1/pilot/README.md)恢复 `pilot/checkpoint.json` 到新空库。已有恢复库直接 `status`，不要载入初始任务覆盖已完成状态。原件留在授权工作区，按 `source-index.json` 的 SHA-256 匹配，不把三本书、导出或提取页提交Git。
3. 当前 3来源、6 Knowledge、8 Design版本（7个现行）、31任务：8完成、9可领、14等前置、0运行租约。下一优先 `instance`，先定世界/结构实例、地图锚点与派发条件，确保不会把玩家指向空坐标。随后按任务依赖完成线索、交易、队伍、恐怖、犬照料接口和回水簿布局。
4. **首个建设前包取“回水簿”的河口集、后门和水院三处。** `gap-des-river-layout-v1`由真实缺口扫描入队，交分层坐标、端口和犬坡道规格；F1供饭廊`layout`是独立扩展的净空校准，不能误当本轮并建第二条路线。
5. 当前先完成可直接交给施工位的说明。建设时另开工程单，沿用真实云端MC客户端观察、测试、修正；本轮没有新增游戏功能、建筑或最终整合包。

## 这轮实际做过

- 显式填 `--remote https://github.com/SOMEBODYJUN/co-work-anl.git --branch work/ai-workstation` 后，用仓库外 Token 调 `work.py open`。读取根AGENTS后从原断点继续。
- PDF依赖已锁 `tools/requirements-studio-pdf.txt`，新建 `.state` 局部venv真实安装 PyMuPDF1.26.6，并重扫405页、渲染72页通过；新环境按SOURCES配方恢复，不依赖当前宿主偶然已有包。
- 三份完整原件结构扫描：TXT 1,807阅读单元（不等于确证章数）、EPUB 24个spine单元、PDF 405扫描页。按原格式小范围读取。PDF目视整页图文关系，未运行OCR或宣称通读。
- 实际A读创三卡，B组合一趟，C深化为v2，再由另一位ultra代理续读三单。保留原文定位、原创规则、MC落点、变更和未读位置。[输入/结果/收据/快照](design/studio-v1/pilot/README.md)均可复用。
- 新增标准库SQLite工作台 `tools/studio.py`、原件定位器 `tools/studio_sources.py`、包回放验证 `tools/replay_studio_pilot.py`。租约领取、上下文、依赖、重放、重复窗口、修订、缺口、快照恢复已跑通；语义理解和实际派模型由宿主执行，会话结束后不会暗中继续调用。
- 完整 `python -B -m unittest discover -s minecraft/tests -v` **42项通过**；本轮新工作台10项、原件读取6项。真实原件三格式读取、完整目录及末尾定位另行核验。协议回放6项检查通过。未因这次纯工作台改动重启游戏。
- 只核对当前 ModCrafting 官方能力，没有安装其MCP或改加载器。NeoForge 1.21.1保持，候选隔离试验不阻塞主线，见 [工具决定](design/studio-v1/TOOLS-DECISION.md)。

历史研究协议和离线校验器继续保留回归，但不作为新设计前置门槛。后续听觉先定事件/文字规格，再生成原创音乐、环境音和配音。现有依赖仍按非音频过滤策略，不打包受保护音乐。

---

# 前一轮记录：中国古墓整合包研究升级（保留查阅）

用户最新决定：就用当前菠萝模型，不再改外观。项目主线是一人一狗探索中国古墓的Minecraft Java整合包，旧桌宠与2.5D家庭小世界退出主线。先深入资料、分章语义/claim、逐件物品和分层结构规格，再施工。普通修改与提交推送已授权。

## 本轮交付与边界

- [研究设计工作台](design/research-expansion/README.md)收录42条逐项需求、模型冻结、犬照料核查、三个研究分支的清洗机制迁移核查、43项来源/59条候选归纳、12条原创玩法提案、世界玩法及MC内容规格。来源种子尚未全数独立逐条Review，不能称全部史实已审定。
- 菠萝几何和皮肤目录按 model-freeze.json 锁定，体型FORTE、模型倍率0.94与原斑纹保留。照片原先缺失不再构成继续重绘待办。游戏模型/代码/依赖本轮均未改。
- 犬进屋认床和存食物已实测，健康犬整夜睡眠、自动进食、独立疲劳未完成实测/实现；现有原生回床指令、坐姿回血与倒地康复有源码依据。地下CAVE_AIR可能影响倒地康复，先在隔离副本回归，不凭坐姿截图声称睡眠完成。
- college-analyses 的 正式运行/ 是用户记忆中的原流程。已只读核对固定提交及另外两分支，迁移分段/引用/Research-Review/版本接续思想；未运行旧系统、读库或复制原学科数据。旧精简运行目录缺schema初始化依赖，不能直接复制当自动抓取读书器。
- 离线 validate_design_bundle.py 核对4来源/5语义/4条限域复核主张/3提案/3草稿规格/3阻塞单；故意只收draft/reviewed_for_blockout与planned/blocked。ready施工单0，新增游戏功能0；未实现自动获取/分章/模型派发/数据库发布/幂等收据服务。
- 恐怖探索允许自然危险、战斗、损失、抢货和追查，不把所有内容做成自选的安全展台。历史风险、小说设定与原创机关分开；普通墓/贵族/王室等的差异按具体时代、地区与证据记录，不用大小直接推身份。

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

1. 按 research-expansion 的来源与单元协议做首批 Research/Review，保留具体locator、已读范围与未读/冲突。43来源/59归纳是研究种子，4条样例主张与3草稿规格另算，禁止混报数量。
2. 菠萝先测回床TO_BED、实际吃饭、睡眠与AIR/CAVE_AIR倒地，按现有系统补照料入口；是否增加疲劳要先评估。不改冻结外观。
3. 以西周身份/群体、东汉普通墓与砖室、宋金地域/砖雕为可选研究批次；按同地同期可比较的个案补档，不硬凑身份矩阵，不将借形当原址复刻。
4. 每个施工包须有分层平面、剖面、三维占位、端口、材质/交互/导航/掉落/声音与验收。已有64样本继续沿用旧较宽净空；新小型profile须单独灰盒实测。本轮没有绘制整套施工图。
5. 先把一件容器、一段跨层路、一道门的来源→玩法→规格→灰盒→实机跑通，F1可当测试场，不限定最终体验。之后扩连续地形、自然遭遇、市场/组队/任务和聚落。
6. 新NPC/图鉴/任务/战利品模组均先逐文件核依赖、资源、许可与共存。原创配乐/环境音/配音待对白和玩法事件稳定后独立批次，保持现有依赖非音频获取策略。
7. 最终才是用户可导入整合包；Windows、微软登录、多客户端、大地图性能与完整墓群均未验收。实际个人存档需明确上传/授权同步，正常退出后备份，恢复不覆盖。

旧 Personal Proxy 和桌宠独立保留。本轮不运行或改动这些已发行产品。
