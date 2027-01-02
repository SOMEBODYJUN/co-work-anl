# Minecraft 工作站初始化验收

**2027-01-02：初始化通过，可以开始内容设计。** 这是开发工作站验收，不是最终游戏世界或菠萝美术完成。

## 发布与接续

- 分支：work/ai-workstation，根入口 workstation.py。
- 环境：[minecraft-workstation-env-v1](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/minecraft-workstation-env-v1)。SDK 349,203,904 bytes，SHA256 `f90fda59bc5506daa64751dca88be855abb6312b0eb9d7a00ac211d232df7afd`。
- JDK 构建源码：125,498,150 bytes，SHA256 `ef266dd853e55e22be339639eed63931f6d7167f6c205a9b7298a4b21cdc8aa5`，保留所有构建源码/脚本/许可，仅排除两项不参与构建的 MIDI 测试资源，附来源与排除说明。
- 环境发行保留 Gradle 原始许可、jCIFS 对应源码、显示组件来源/许可/源码/补丁；不改变其他产品 latest。

## 实际通过的检查

| 检查 | 证据与结果 |
| --- | --- |
| 预制工具恢复 | 新的中文空格逻辑目录，离线从环境包恢复 JDK/Gradle/显示层；没有现场编译 Xvfb |
| 新工程 | pineapple_workstation 0.1.0 真实 Java 模组编译通过，依赖摘要已记录 |
| 当前 Work 客户端 | 真实主菜单、进入技术世界、读取世界标记和家具库存、正常保存退出0 |
| 完全新 GitHub 检出 | GitHub 实际新 clone，公开 Release 下载349MB并核对 SHA；没有复制旧 SDK 或 Gradle 缓存，旧环境路径在验证时被移开 |
| 冷构建/游戏 | 新检出冷构建3分14秒；进入世界、读状态、保存退出0，客户端完整过程86.6秒 |
| 暖缓存 | 同一开发工程 --offline build 通过，Gradle13秒 |
| 存档 | 正常退出后备份、CRC/SHA、还原到新名字，逐文件摘要一致；拒绝活动锁/覆盖/目录链接 |
| 回归 | 13项标准库测试通过：工具损坏恢复、路径迁移、206/416与哈希、压缩包越界、备份锁/断点等 |
| 可交互开发 | play 保持真实 Minecraft；另一次工具调用截图、点击进入世界列表、Escape返回、原生退出0；文件队列会话隔离与清理亦经独立复核 |
| 独立新系统 | [GitHub 53276291012](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53276291012) 从固定 Debian13 镜像取得已发布环境，恢复、回归、真实OpenGL、构建、进入世界及保存退出全部通过 |

结构化记录在 evidence/initialization.json、cold-client-probe.json、interactive.json、world-backup-restore.json 等；PNG 是真实游戏截图。没有用占位程序作为 Minecraft 运行成功证据。独立队列压力测试中的占位进程只用于验证生命周期，实际游戏操作另由主代理完成。

## 已解决的迁移问题

Xvfb 的旧 RUNPATH、DRI 和 XKB 输出目录已去耦；动态代理和 CA 每次生成；Java properties 支持非ASCII；FML 对转义 classpath 的 Bad escape 通过受管 ASCII 实目录和保留入口解决。新客户端首次辅助功能页面已处理。独立 Debian 验证发现缺少 libGL 运行库，基础系统配方补齐后完整复验成功。

## 边界与维护

支持 Linux x86_64、glibc ≥2.41、Debian13 同级基础库及 Python3.12+/Pillow。不是包含整个内核、驱动与所有未来系统的虚拟机镜像。固定镜像/主机依赖配方也在仓库，其他平台先诊断。

新环境仍要取回发行包；Minecraft/Maven 的缺失缓存按锁自动取得，不能宣称 git pull 单独传输了全部游戏缓存。可分发 SDK、源码、配方和来源已持久保存，不再让后续代理从零研究安装。

云端软件渲染及官方 NeoForge 开发模式已经验证；本人 Windows、微软登录、联机、大型整合包与高端光影未在本轮验证。最终菠萝与家庭设计尚未开展。
