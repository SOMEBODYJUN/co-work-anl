# Minecraft 开发与恢复

当前只初始化可靠的开发资源与接续流程。不要先扩写百区域设计或开始批量美术。

## 固定工程

Minecraft 1.21.1、NeoForge 21.1.269、ModDevGradle 2.0.152、Temurin JDK21.0.13.1+2、Gradle9.2.1、预制可迁移 Xvfb21.1.16。

已有模组：Macaw's Furniture 3.4.1、ModernFix 5.29.2、FerriteCore 7.0.3，来源、许可及摘要见 locks。`mod/` 仅含真实可构建的 pineapple_workstation 集成入口，游戏内容留给下一阶段。

## 恢复与开发

```bash
python workstation.py bootstrap
python workstation.py doctor --graphics
python workstation.py build
python workstation.py demo
python workstation.py smoke --world
```

bootstrap 校验预制包、内层官方 SDK 和十个安装关键文件，不现场编译 Xvfb、不全局安装软件。动态 CA、truststore、代理、Xauthority 在本机生成。resources 从锁定来源补齐模组及 Minecraft 非音频素材，build 使用工作区 JDK/Gradle，产物和缓存均在 .state。

```bash
python workstation.py --state-dir ".state/新的云端" bootstrap
python workstation.py --state-dir ".state/新的云端" doctor --graphics
python workstation.py --state-dir ".state/离线恢复" --offline bootstrap --tools-only --bundle <环境包.tar.gz>
```

离线工具恢复不代表首次缺少的游戏/Maven 依赖也能凭空出现；本地缓存完整后可 --offline build。公开环境包不含 Minecraft 本体、衍生类文件缓存或个人存档。Debian13 同级系统库由 doctor 实测；包不承诺在所有 Linux/Windows ABI 上通用。

## 客户端与存档

smoke 启动官方 NeoForge 开发客户端，检查实际 X11 窗口并截图。smoke --world 进入技术示例、读取世界标记和库存、截图、正常保存退出。日志与 JSON 在 state/evidence。play 启动同一客户端供后续原生操作；开发模式不是微软登录或多人验收。

demo 从此前自制 mrpack 初始化现有技术示例，保留已有世界和设置。其 MIT examplemod 只为保留该测试存档的原注册表；正式入口是新的 pineapple_workstation。示例不是最终家庭地图。

游戏正常退出后 backup <世界名>，脚本检查真实存档锁、CRC 和 SHA256，原子完成归档。restore-world 只接受新名字，核对伴随摘要，不覆盖已有存档。普通工具修复不包含 saves。本人实际进度需上传或接入明确授权同步，跨版本升级必须先复制再测。

## 接续维护

源码、来源、锁与 HANDOFF.md 及时提交；大文件进入版本 Release，不上传 machine/账号/密钥/代理。环境 Release 不改变其他产品的 latest，不覆盖同名已发行附件。

tools/build_display.py 保存实际显示层构建及补丁配方；build_environment_bundle.py 组装预制工具；publish_environment.py 用仓库外凭据发布并核对服务器摘要。普通接续不需要运行维护者构建步骤。
