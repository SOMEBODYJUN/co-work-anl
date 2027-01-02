# 当前断点：初始化完成，开始内容设计

用户于 2027-01-02 确认：Minecraft Java，接受 MC 基础世界/玩法/美术；优先本人游玩品质和成熟资源。先完整初始化可恢复工作站，再设计家庭、菠萝和更大的世界。普通提交推送已授权，不重复询问。

## 当前可直接使用

- Minecraft 1.21.1 / NeoForge 21.1.269 / JDK21 / Gradle9.2.1，实际锁以 locks 为准。
- 主入口 `python workstation.py`，默认状态 `.state/minecraft-workstation`。当前云端该入口指向已验收的本地状态，下一次空白环境会从 Release 自动恢复，不复制本机别名。
- [环境发行](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/minecraft-workstation-env-v1)已公开，SDK349MB及对应构建源码125.5MB，来源/许可/摘要齐全。
- bootstrap 恢复/修复预制工具，doctor --graphics 实测 SDK/主机/OpenGL，build 构建真正集成模组。
- play + ui 保留可交互真实客户端：跨工具截图、点击、键盘、聊天命令；正常保存退出使用实际游戏菜单。stop 明确不保证保存。
- demo 仅安装已有技术小屋，smoke --world 只操作隔离的示例状态。backup/restore-world 保护已有进度，恢复只允许新名字。

## 已完成的真实验证

工具层离线恢复，中文空格逻辑目录迁移保留数据，13项缓存/存档/路径保护回归，独立新 GitHub clone 的 SDK/资源恢复和冷构建、真实游戏进世界并保存退出，暖缓存离线构建，跨工具真实 Minecraft 菜单操作，世界备份还原逐文件一致。

[GitHub独立新系统53276291012](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53276291012)：从锁定 Debian13 镜像下载已发布资源、OpenGL、构建、真实世界及保存退出全通过。完整证据和边界在 [ACCEPTANCE.md](ACCEPTANCE.md) 与 evidence/。

## 不要重复踩的环境问题

不用重新安装或现场编译 Xvfb。工具包已消除旧 RUNPATH/DRI/XKB 路径；CA、动态代理和临时认证现场生成。FML 转义路径问题通过 ASCII 实目录与逻辑入口处理，不手工复制旧机器路径。首次辅助功能界面已处理，固定 Debian 配方含 libGL 和 Mesa。

平台基线为 Linux x86_64 / glibc≥2.41 / Python3.12+ 与已记录系统库，不是所有未来机器的虚拟机镜像。全新状态仍会下载预制包，并按锁自动补齐 Minecraft 非音频素材和 Maven 缓存；无需再找安装方案。源/预制资源/配方都在 GitHub，机器证书、账号和私有缓存不入库。

## 下一阶段

1. 先确认当前可读取的菠萝、家与家具参考资料，仅使用明确提供/授权的文件；历史提及的图片不等于当前可读取。
2. 以成熟 MC 建造/家具/宠物机制为基础，设计菠萝和家庭起点的统一原版风格；现有技术小屋不是最终美术方案。
3. 核心候选模组先核对本版本兼容和实际共同运行，再扩大内容。此时没有批准任意百模组清单或最终家庭设计。
4. 持续真实客户端观察/修改；形成可导入整合包和独立新世界模板，不用更新覆盖实际游玩 saves。

旧 Personal Proxy、桌宠与研究分支仍独立，不参与本套工作站构建。本人 Windows、微软登录/联机、大型包和高端光影本轮未验证。初始化没有制作最终菠萝模型、专属 AI 或完整大世界。
