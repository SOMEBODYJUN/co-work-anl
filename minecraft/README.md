# Minecraft 开发与恢复

独立 Chat 先走[正式工作入口](agent-system/START.md)，用 `agent_work.py` 认领、阅读、设计、制作、交接及复核。菠萝模型冻结，旧队列不自动恢复。工作站历史与本次现场检查分别留证，新机器先 `bootstrap` 后确认能力。实际完成状态见 [验收](agent-system/ACCEPTANCE.md)和 [HANDOFF.md](HANDOFF.md)。

## 固定工程

Minecraft 1.21.1、NeoForge 21.1.269、ModDevGradle 2.0.152、Temurin JDK21.0.13.1+2、Gradle9.2.1、预制可迁移 Xvfb21.1.16。

已有模组：Macaw's Furniture 3.4.1、ModernFix 5.29.2、FerriteCore 7.0.3，来源、许可及摘要见 locks。`mod/` 为 pineapple_workstation 集成模组，包含菠萝造型、指令哨和狗屋套件。宠物动作、衣物、床碗复用 DTN 1.19.4，固定来源与本地准备边界见 locks/doggy.lock.json、[操作说明](docs/dog-gameplay.md)与[造型说明](docs/dog-visual-spec.md)。

## 恢复与开发

```bash
python workstation.py bootstrap
python workstation.py doctor --graphics
python workstation.py build
python workstation.py demo
python workstation.py smoke --world
```

bootstrap 校验预制包、内层官方 SDK 和十个安装关键文件，不现场编译 Xvfb、不全局安装软件。动态 CA、truststore、代理、Xauthority 在本机生成。resources 从锁定来源补齐基础模组及 Minecraft 非音频素材；bootstrap/build/play 自动按固定提交过滤准备 DTN 非音频源码，缓存和补丁后内容均校验摘要。build 使用工作区 JDK/Gradle，产物和缓存均在 .state，不发布重编依赖。

```bash
python workstation.py --state-dir ".state/新的云端" bootstrap
python workstation.py --state-dir ".state/新的云端" doctor --graphics
python workstation.py --state-dir ".state/离线恢复" --offline bootstrap --tools-only --bundle <环境包.tar.gz>
```

离线工具恢复不代表首次缺少的游戏/Maven 依赖也能凭空出现；本地缓存完整后可 --offline build。公开环境包不含 Minecraft 本体、衍生类文件缓存或个人存档。Debian13 同级系统库由 doctor 实测；包不承诺在所有 Linux/Windows ABI 上通用。

## 客户端与存档

smoke 启动官方 NeoForge 开发客户端，检查实际 X11 窗口并截图。smoke --world 进入技术示例、读取世界标记和库存、截图、正常保存退出。日志与 JSON 在 state/evidence。play 启动同一客户端供后续原生操作；开发模式不是微软登录或多人验收。

smoke --world 要求隔离的技术示例状态，若存在其他世界会拒绝自动选取，避免误开实际开发存档。play 不会自动打开或修改世界。

`bootstrap/resources/build/play/smoke` 对同一状态使用共同占用锁。客户端仍开着时不能另起构建或改写资源；命令会立即停止并保留当前游戏。先正常结束客户端，或用独立状态开发。原生 `ui` 队列不抢该锁，仍可操作占用者。存档备份另检查世界自己的 Java 存档锁。

声音测试可运行 `python workstation.py play --effects --mix listen01`。`--effects` 仅恢复 `locks/effects.lock.json` 明列的原版脚步、狼和液体音效，共103个文件，约1.8MB；与固定原版索引逐项比对。也可在客户端关闭后先执行 `resources --effects`。它不下载背景音乐、唱片、乐器或环境乐段；默认下载策略不变。音效留本机官方素材缓存，不进入Git或自制发行件。DTN的已排除声音仍静音，自制关卡的原创音效正常装载。详见[混音复核](agent-system/review/README.md)。

## 跨工具调用操作真实客户端

一个工具调用保持 `python workstation.py play` 运行，其他调用通过文件队列发送原生操作：

```bash
python workstation.py ui '{"action":"focus"}'
python workstation.py ui '{"action":"capture","name":"live.png"}'
python workstation.py ui '{"action":"click","x":640,"y":264}'
python workstation.py ui '{"action":"key","key":"Escape"}'
python workstation.py ui '{"action":"chat","text":"/time query daytime"}'
```

control/status.json 中 running 仅表示控制队列可用；先通过 focus 与截图确认当前界面。wait 最长20秒，key 的 seconds 可控制按住时间。click 的 button 默认1，右键为3，可直接验证物品使用与实体互动。旧会话命令被拒绝，截图仅写 evidence 下的 PNG。正常保存退出通过实际游戏菜单进行；stop 是强制停止并返回 saveVerified:false，不能当成已保存证明。

NeoForge 4.0.46 的 classpath URI 对中文/空格路径有已复现兼容问题。入口自动把受管运行状态放到稳定的 ASCII 目录，原请求路径保留为本机符号入口，数据及同一 inode 保留。已经是其他非兼容目录的外部链接不会擅自迁移；已有不同的规范状态也不会合并。该本机绑定不进入发行包。

demo 从此前自制 mrpack 初始化现有技术示例，保留已有世界和设置。其 MIT examplemod 只为保留该测试存档的原注册表；正式入口是新的 pineapple_workstation。示例不是最终家庭地图。

游戏正常退出后 backup <世界名>，脚本检查真实存档锁、CRC 和 SHA256，原子完成归档。restore-world 只接受新名字，核对伴随摘要，不覆盖已有存档。普通工具修复不包含 saves。本人实际进度需上传或接入明确授权同步，跨版本升级必须先复制再测。

## 接续维护

源码、来源、锁与 HANDOFF.md 及时提交；大文件进入版本 Release，不上传 machine/账号/密钥/代理。环境 Release 不改变其他产品的 latest，不覆盖同名已发行附件。

tools/build_display.py 保存实际显示层构建及补丁配方；build_environment_bundle.py 组装预制工具；publish_environment.py 用仓库外凭据发布并核对服务器摘要。普通接续不需要运行维护者构建步骤。

GitHub 的 Minecraft 专属 workflow 使用固定 Debian 镜像，从公开发行件执行完整冷恢复与真实客户端；只匹配本工程代码路径，不运行旧独立产品。初始化通过的运行与边界见 [ACCEPTANCE.md](ACCEPTANCE.md)。

菠萝初版的 [实机验收](docs/BOLUO-ACCEPTANCE.md)、[可恢复实验场](fixtures/README.md)与[古墓设计](design/tombs/README.md)均已入库。实验场保留当前测试布局和离线 Dev 身份，不能作为最终用户的账号/世界模板直接发行。

当前执行入口为 [agent-system/PROGRAM.md](agent-system/PROGRAM.md)，候选技术方案在 [agent-system/README.md](agent-system/README.md)。旧 [studio-v1](design/studio-v1/README.md) 和 [research-expansion](design/research-expansion/README.md) 保留对照，不自动恢复旧试点内容队列。游戏环境、实现、模型和存档未因本轮任务入口修订而改动。
