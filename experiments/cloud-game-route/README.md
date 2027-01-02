# GPT Work 云端游戏路线：实测评估

**推荐 Minecraft Java 深度定制整合世界。** 当前真实客户端验证基线为 1.21.1 / NeoForge 21.1.269。完整比较、用户七项标准、实际通过与未验证边界见 [ASSESSMENT.md](ASSESSMENT.md)。

已完成完整 JDK/Gradle 与 NeoForge JAR 构建、三个第三方模组共同运行、世界内家具与库存交互、原生键鼠碰撞、原版宠物坐下/跟随/牵绳、自制模型显示、正常退出后备份恢复并由第二次客户端核对状态。Godot 实际三维渲染和物理碰撞通过；基岩版服务器运行通过，图形客户端未验证。

这些是小型技术测试，不是最终高品质建筑或完整大世界。截图来自真实游戏，见 `evidence/`；结构化结论见 `evidence/results.json`。三模组版本、下载地址、摘要与许可见 `evidence/mods-lock.json`。启动器导入单独记录，不以 ZIP 格式校验代替实际导入结果。

工具在 `tools/`，原始测试源码在 `fixtures/`。复现说明见 [REPRODUCTION.md](REPRODUCTION.md)。开发 SDK、运行缓存和世界工作副本保留在忽略目录 `.state/cloud-route-eval`，方便继续；不提交账号、动态代理、认证文件、证书库或游戏原版 JAR。

用户当前目标以自己游玩、MC 成熟基础与内容品质为准。此前独立游戏/Godot 方向撤回；历史大世界设计仍只是可筛选的创意，不代表已在 Minecraft 中实现，也不代表用户批准了任意最终模组清单。
