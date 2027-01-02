# 菠萝 · Minecraft Java 云端工作站

为本人游玩制作可长期扩展的专属世界。用户已选择 **Minecraft Java 1.21.1 + NeoForge 21.1.269**，优先整合成熟玩法、建筑、家具和宠物，再补专属内容。

**工作站已通过冷恢复验收，当前进入菠萝与古墓内容开发。** 菠萝使用独立不对称斑纹模型，复用 Doggy Talents Next 的动作、照料、服饰与 AI；专用指令哨和狗屋套件已实现。古墓结构方案在 [古墓设计目录](minecraft/design/tombs/README.md)，[菠萝实机验收](minecraft/docs/BOLUO-ACCEPTANCE.md)与[可恢复测试场](minecraft/fixtures/README.md)均已入库，实际验证与未完成部分以交接为准。[接续记录](minecraft/HANDOFF.md)说明实际状态；[初始化验收](minecraft/ACCEPTANCE.md)记录新检出和独立系统测试，[此前环境评估](experiments/cloud-game-route/ASSESSMENT.md)保留原始技术验证。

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

环境包面向 Linux x86_64 / Debian 13 同级 / glibc ≥ 2.41，主机须提供 Python3.12+、Pillow、Mesa、X11、XKB 等基础库，doctor 检查实际运行。已在当前 Work、新 GitHub 检出和全新 Debian 容器验收。基础系统配方和镜像 digest 也已锁定，不要求用户在 Windows 安装这些云端开发工具；最终用户交付为游戏整合包。

| 事项 | 入口 |
| --- | --- |
| 开发源码 | minecraft/mod/ |
| 环境与资源锁 | minecraft/locks/ |
| 工具、缓存与开发世界 | .state/minecraft-workstation/，不进 Git |
| 启动真实客户端 | python workstation.py play |
| 远程截图、键鼠操作 | python workstation.py ui '<JSON>'，见开发说明 |
| 自动世界回归 | python workstation.py smoke --world |
| 关闭游戏后备份 | python workstation.py backup "Pineapple Cloud Probe" |
| 恢复到新名字 | python workstation.py restore-world <备份.zip> "恢复测试" |
| 详细说明 | [开发说明](minecraft/README.md) · [交接](minecraft/HANDOFF.md) |

技术小屋由我们实际搭建并在 Minecraft 内截图，用于验证工程能力，不是最终美术方案。旧 Personal Proxy 和桌宠独立保留，本次不修改其已发行产品。
