# 菠萝 · Minecraft Java 云端工作站

为本人游玩制作可长期扩展的专属世界。用户已选择 **Minecraft Java 1.21.1 + NeoForge 21.1.269**，优先整合成熟玩法、建筑、家具和宠物，再补专属内容。

当前先初始化可恢复的开发资源，最终菠萝模型、家庭建筑和大世界设计尚未开工。[接续记录](minecraft/HANDOFF.md)说明实际状态；[真实环境评估](experiments/cloud-game-route/ASSESSMENT.md)保留此前客户端、家具、模型和存档证据。

## 云端接续入口

在 work/ai-workstation 拉取后：

```bash
python workstation.py bootstrap
python workstation.py doctor --graphics
python workstation.py build
python workstation.py demo
python workstation.py smoke --world
```

Git 保存源码、配置、版本锁与接续记录；[环境 Release](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/minecraft-workstation-env-v1)保存预制 JDK、Gradle、可迁移图形环境、许可和对应构建源码。统一入口负责下载、续传、校验和解包；已有完好工具直接复用，损坏工具恢复，存档保留。

下次不再重新研究安装方案或编译 Xvfb。Minecraft 官方非音频素材及 Maven 依赖缺失时按固定版本自动取得，本地已有缓存复用。单纯 git pull 不传输数百 MB 附件，bootstrap 自动恢复配套资源。

环境包面向 Linux x86_64 / Debian 13 同级 / glibc ≥ 2.41，主机须提供 Mesa、X11、XKB 等基础库。doctor 检查实际运行。完整冷恢复验收进展见接续记录。不要求用户在 Windows 安装这套云端开发工具；最终用户交付为游戏整合包。

| 事项 | 入口 |
| --- | --- |
| 开发源码 | minecraft/mod/ |
| 环境与资源锁 | minecraft/locks/ |
| 工具、缓存与开发世界 | .state/minecraft-workstation/，不进 Git |
| 启动真实客户端 | python workstation.py play |
| 自动世界回归 | python workstation.py smoke --world |
| 关闭游戏后备份 | python workstation.py backup "Pineapple Cloud Probe" |
| 恢复到新名字 | python workstation.py restore-world <备份.zip> "恢复测试" |
| 详细说明 | [开发说明](minecraft/README.md) · [交接](minecraft/HANDOFF.md) |

技术小屋由我们实际搭建并在 Minecraft 内截图，用于验证工程能力，不是最终美术方案。旧 Personal Proxy 和桌宠独立保留，本次不修改其已发行产品。
