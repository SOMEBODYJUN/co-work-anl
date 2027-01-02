# 客户端声音与生产断点复核

## 复跑锁版声音链

常规 `play`、`smoke` 和依赖下载维持非音频策略。工作站和虚拟屏幕均默认指定空设备，技术世界初始主音量也是零。字幕、事件日志或听过原始音效都无法证明游戏中实际混音。需要核对原版基础动作混音时使用 `play --effects --mix 名称`，只下载固定清单中的脚步、狼及液体效果，原件在本机官方缓存，不上传混音或第三方声音。其余原版音效及DTN声音仍未取得，不能把这个子集当成完整游戏声场。

在已启动过锁版客户端的工作站，运行以下校准，再用另一个调用操作驻留的客户端。每次混音取新名字。

```bash
python -B minecraft/agent-system/review/check_mix.py
python workstation.py play --mix listen01
```

```bash
python workstation.py ui '{"action":"focus"}'
python minecraft/tools/audio_capture.py mark listen01
```

进入游戏、找到能自然触发原创声效的地方。触发前后各做一次 `mark`，记下近似秒数、操作和对应视点。对照不触发、靠近、远离、转向、重复及其他声效混响，检查声源方向、听清程度、音画时机和字幕替代。正常保存退出世界，再退出客户端。打开以下报告，按实际出现的秒数调整示例截取范围。

```bash
python minecraft/tools/audio_capture.py report listen01
python minecraft/tools/audio_capture.py clip listen01 36.2 39.1
```

- 取样直读 OpenAL Soft 的双声道 48 kHz PCM16。启用时临时设主音量 0.8、音乐及唱片 0、字幕开。默认只改变这些选项，退出逐字节恢复旧设置，测试时改的其他选项也不会保留。若启动器被直接终止，先确认客户端已关闭，再执行 `python minecraft/tools/audio_capture.py recover`。自定义状态路径给各命令的子命令前加同一 `--state-dir`。
- 录音、报告和节选在本地工作站的 `evidence/mix-listen01*`。报告列非零时间窗、左右声道均方根、峰值与满幅样本数。磁盘缓冲会使打点滞后，资源重载重启设备可能重置录音。遇到时间回退或截断就换名重录。强制关闭产生的文件不用于验收。
- 结合操作和字幕核对音源。锁定的家具模组包含柜门、抽屉开合音。不要将混音或第三方声音提交 Git。对原创段实际试听，写明听感与动作关系。若只能测波形或没有可用试听通路，标清听感未验。没有自动取得原版音频或扩展开启音乐。

**本轮后台校准。** 从 Gradle 验证清单核对 LWJGL OpenAL 3.3.3 Linux 原生包 SHA-256 `9030fed928a71eac2fdf4ce1643cc4ec724d8710e3b437bdce750bdc9e982b2a`。复跑用隔离临时目录发送一个非音乐测试脉冲，收 37,440 帧，0.30–0.35 秒为非零窗，峰值 13,558，左右 RMS 均 7,084.27，前后静默。调用耗时随机器变化。复测了无录音默认行为、拒绝同名覆盖、异常启动还原、进程中断恢复和截取。此证据只到混音后端。具体关卡事件和听感另随各次实际试玩记录。

## 对正式验收的独立反例

按最影响下一次生产的顺序复核。下列是检查入口，不预先判断后续新实现是否已通过。

1. **两个 Chat 各自领取相同工作。** 本机文件锁只能处理同一份克隆。核验远端分支最新认领能决定唯一胜者，落后者取回对方成果，转做关联问题。中断后先取回远端状态和已完成片段，过期执行者不得覆盖后来成果。独立克隆能证明 Git 合流，独立 Chat 的证据仍须来自真实会话。
2. **接手者拿不到原件。** 原件、提取页、私有路径和令牌不随 Git。由确有权限的工作区解析原件摘要并读取，其他执行者靠可共享的来源定位、已读未读范围与原创设计继续。缺原件时仅暂停需复核原文的部分。核验跨章语义选择、图文互证与前后版本影响，不能由分块数量推断阅读完成。
3. **工程能跑，玩家看不懂。** 用合键与视角在客户端实际完成一趟，核对无调试传送时的进出、误判后补救、犬参与和持久化。现场改动前后同路重玩。完整 Demo 必须由正式新执行者自行组织。通过后换新执行者做第二题材，观察同样的入口能否产生后续工作。
4. **独立分发范围。** 自家模组元数据要求 DTN 1.19.4。开发装配还依赖固定提交的牵绳、停战和音频等补丁，不能用同版本号直接推断等价。新开发者按锁文件过滤本地装配并核验共同运行。玩家导入包需另行验证依赖取得方式、补丁一致性、存档和冷装；私有 DTN 重编件及第三方受限资源不得随公开产物发布。玩家整合包与本次生产工作站验收分别记录。

## 长时间活动后字幕仍在、声音消失

旧生产者的私有日志有 55 次容量 247 耗尽，与 55 次新声道创建失败相对应。锁定的 NeoForge 21.1.269 开发客户端可用工作站 JDK 的 `javap -p -c` 核对。关注以下运行顺序。

1. `IndexedAssetSource.createIndexFs` 按资源索引建立虚拟路径，并不逐项打开文件。`SoundManager$Preparations.listResources` 和 `SoundManager.validateSoundResource` 只查资源提供者。旧的原版完整索引使未下载文件在加载时也看似存在。
2. `SoundEngine.play` 先取句柄，再异步请求 `SoundBufferLibrary.getCompleteBuffer`，通过 `thenAccept` 启动播放。读取缺失文件失败时未在这条路径上回收句柄。`ChannelAccess.scheduleTick` 只回收 `Channel.stopped()` 为真的通道，而未启动的初始状态不同于 `AL_STOPPED`。已播放的音频正常结束与缺文件不能起播是两种情况。
3. 开发客户端改用派生索引 `17-pineapple-base` 或 `17-pineapple-effects`。两者都只登记本次按摘要恢复的文件。原版声音清单只保留可用文件引用和事件别名，保留事件名、权重、音高和字幕字段，完整源索引及原始对象留在本地且不变。默认下载零个声音文件，显式 `--effects` 才接入 103 个锁定效果。切回默认即便缓存存在也不启用效果。模组声音仍由各自资源包提供。启动实用参数核对 `play.log` 里的 `--assetIndex` 和 `evidence/assets.json`。
4. 混音报告 `channels` 记录本局 Wave 设备启动、池满与新句柄失败次数。后两者出现或设备在局中重启时要重查对应声音时间窗。缺少预期资源时仍须检查资源来源和内容。不能靠加大声道数或重登绕过问题。

### 在只含技术场的独立工作站复验

用新状态目录；所有下列命令都带同一目录。不要在生产存档装这份数据包。安装只在客户端关闭时进行。

```bash
state=.state/audio-repro
python workstation.py --state-dir "$state" bootstrap
python workstation.py --state-dir "$state" doctor --graphics
python workstation.py --state-dir "$state" demo
cp -R minecraft/agent-system/review/sound-pool "$state/run/saves/Pineapple Cloud Probe/datapacks/"
python workstation.py --state-dir "$state" play --effects --mix pool01
```

只进 `Pineapple Cloud Probe`，核对 `/data get storage pineapple_probe:state marker` 返回 `cloud-home-20270101`。执行 `/function avcheck:start`。开始与结束各播同一原创短声，中间每 tick 交错请求一次未下载的铁砧落地声和一次在白名单内的石面脚步。400 轮用于越过实际出现的 247 个通道上限。观察 F3 的 Sounds 行以及 `avcheck post 400` 后的音频。待尾音结束，正常保存并退出客户端。对比两次短声、负载持续时间和尾段静默，复核 `python minecraft/tools/audio_capture.py --state-dir "$state" report pool01` 与日志。重复运行请换混音名。此探针检查开发环境资源与回收，不评价关卡体验。

若要鉴别尾声是否为指定原创效果，可用 `locate_cue.py`。以每次 `mark` 的粗时间为中心，取覆盖完整短声的秒数范围。这项分析复用原创音效工具的 NumPy、SciPy、libsndfile 依赖。只比对原速、单声道素材与双声道平均混音。相位、混响、变调或重叠声会改变相似性。相关值只用于定位和对照，不能作听感评分或通用及格线。

```bash
python minecraft/agent-system/review/locate_cue.py \
    "$state/evidence/mix-pool01.wav" \
    minecraft/mod/src/main/resources/assets/pineapple_workstation/sounds/reed/clink.ogg \
    --during 57 60 --during 81 86
```

### 2027-01-02 技术场对照

使用锁版开发客户端、隔离目录的全新技术世界、同一数据包和 `--offline play --effects --mix`。两次都已缓存 103 个效果。客户端始终以本地 OpenAL Wave File Writer 录制，音乐和唱片音量为零。完整原始日志、录音和官方资源留在本地，无需复制到项目。

- 旧版 `--assetIndex 17`。第一次负载后 F3 显示 [247/247](sound-pool-before.png)。一次游戏会话录到 322 条池满和 322 条创建失败，含退出前的界面音。103.08 秒混音里起始提示与素材相关峰在 58.261 秒，相关值 0.713，脚步区间 68–70 秒为 0.100。73.95 秒后全静。结束标记在约 83.46 秒，81–86 秒无信号，尽管屏幕仍有该互动的字幕。只补常用效果仍可复现。
- 修复版 `--assetIndex 17-pineapple-effects`。同一局连跑三次，共请求 1,200 次未下载的铁砧声和 1,200 次已启用的石面脚步。首轮 F3 负载中观察到 14/247，播结束提示时 1/247，三轮在尾音后均回到 [0/247](sound-pool-after.png)。174.74 秒混音内设备启动 1 次，池满 0 次，创建失败 0 次，满幅样本 0。两版都从菜单正常保存退出，日志确认所有维度保存，启动器返回 0。
- 这次开发配置故意没有原版按钮、铁砧及音乐。试图播放空事件时会有相应告警。NeoForge 自带两个牛奶桶事件另有七条文件不可用提示，位于效果许可清单之外。它们现在在注册时就被跳过。两版都存在原版山羊号角事件缺失警告。不要用本试验声场推断完整客户端的整体音量和氛围。
- 私有原始 WAV 的 SHA-256，修复前 `8068e3d8da550f419b772cef6cf7e07b3917afe9dd072d3900156ec27d0c8491`，修复后 `ae151554daf807a4c436b6e5c008c31afa3d9e941baeda2d5d5c2c02b255b305`。

| 修复版原速 `clink` 匹配 | 混音定位窗口（秒） | 相关峰时刻（秒） | 归一化相关 |
|---|---|---|---|
| 第一轮前 / 后 | 66–70 / 91–95 | 68.061 / 92.481 | 0.99998 / 0.99998 |
| 第二轮前 / 后 | 98–102 / 123–127 | 99.321 / 124.301 | 0.99998 / 0.95554 |
| 第三轮前 / 后 | 129–134 / 154–159 | 130.481 / 155.421 | 0.99998 / 0.99998 |
| 第一轮负载区间对照 | 78–80 | 78.183 | 0.09110 |

混音定位检查的是同一素材有没有进入实际输出。真实路线上的声音远近、听觉舒适度和反馈时机仍由关卡试玩单独判断。
