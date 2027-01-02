# 开发者接续与复现

本说明给接续代理使用。用户不需要执行这些开发操作。

当前可用工具安装与缓存：仓库 `.state/cloud-route-eval`。本轮先编译并运行了游戏客户端，再保存这些源文件。该目录可能随云端工作区回收；Git 中保存版本、源码和证据，不承诺临时 SDK 永久存在。

## 已配置工作区继续运行

以下从仓库根目录运行。`run.py` 负责使用本次工具调用的有效代理、Java 信任库、任务临时目录和图形服务。每次执行的代理端口可能变化，不能复制旧端口。

```bash
python .state/cloud-route-eval/run.py bash .state/cloud-route-eval/mc-probe/gradlew --no-daemon -p .state/cloud-route-eval/mc-probe build
python .state/cloud-route-eval/run.py --graphics python .state/cloud-route-eval/minecraft-ui.py
```

客户端控制器在自己启动的 X11 虚拟屏幕上使用 XTest 输入、XGetImage 截图，读取 `ui-commands.jsonl`、更新 `ui-status.json`。等待状态文件重新初始化后再追加 JSONL 命令，不能预写后被启动清空。正常保存退出再做世界备份或打包。

```json
{"action":"click","x":640,"y":264}
{"action":"wait","seconds":2}
{"action":"capture","name":"inspection.png"}
```

第一次与第二次的完整操作记录已在 `evidence/minecraft-native-input-run1.json`、`run2.json`。其中坐标只适用于本次 1280×720、GUI scale 2 的界面；应读取当前截图，不能盲目重复。

重新构建小型技术包：

```bash
python experiments/cloud-game-route/tools/package-probe.py .state/cloud-route-eval .state/cloud-route-eval/pineapple-cloud-probe.mrpack
```

仅在新实例导入技术包，不能覆盖真实用户存档。测试模组只是官方 MIT MDK 的示例模组，保留它是为了维持该技术存档的注册表；它不是已完成的定制菠萝 AI。

## 工作区被回收时由代理重建

以下是本轮实际解决过的安装要点，不宣称已经测试了全自动从空白工作区一条命令重装。

1. 从 `evidence/jdk.json` 中固定的 Temurin 下载链接安装完整 JDK21，核对 SHA256。Gradle 使用 **9.2.1**，不是动态 latest；分发 ZIP 的 SHA256 为 `72f44c9f8ebcb1af43838f45ee5c4aa9c5444898b3468ab3f4af7b6076c5bc3f`。下载的 JAR/ZIP 均放任务目录。
2. 从 `evidence/mdk-source.json` 的固定 Git commit 准备官方 MDK，再覆盖 `fixtures/neoforge` 的文件；保留 MIT 许可证。MDG 使用 `disableRecompilation=true` 的官方二进制开发流程，避免本机昂贵源码重编译。
3. Java 信任库复制 JDK 原库，将环境 CA bundle 中每一张证书分别导入本地副本。不能对一整个多证书 bundle 只做一次 keytool 导入，也不能关闭 TLS 验证。`runtime.json` 仅在本地生成，设置 JAVA_HOME、GRADLE_USER_HOME、PATH、LD_LIBRARY_PATH、DISPLAY、LIBGL_ALWAYS_SOFTWARE=1、GALLIUM_DRIVER=llvmpipe、ALSOFT_DRIVERS=null。运行器会动态重新设置 Java 代理，去掉继承 GRADLE_OPTS 中的过期代理参数。
4. 用官方 Debian trixie Packages 索引和 SHA256 下载开发/运行依赖并 `dpkg-deb -x` 到任务 sysroot；`fetch-debs.py` 是实际采用的辅助脚本。Xvfb Debian 预编译版本在本环境不可写 `/tmp` 上失败，因此需要编译 Xorg 21.1.16。源归档 SHA256 为 `b14a116d2d805debc5b5b2aac505a279e69b217dae2fae2dfcb62400471a9970`，来源 `https://www.x.org/releases/individual/xserver/xorg-server-21.1.16.tar.xz`。
5. `build-xvfb.py` 所需本地 `xorg-build-env.json` 设置 PYTHONPATH=sysroot/usr/lib/python3/dist-packages、PATH=sysroot/usr/bin + 原 PATH、PKG_CONFIG_PATH=sysroot 的两个 pkgconfig 目录、PKG_CONFIG_SYSROOT_DIR=sysroot、TMPDIR=任务 tmp、BISON_PKGDATADIR=sysroot/usr/share/bison。需下载 meson、ninja、flex、bison、pixman/X11/GL/字体等开发依赖。链接使用 LIBRARY_PATH 解析 libbsd/libmd。脚本中的 xkb_output_dir 必须是任务内可写目录。
6. Xvfb 使用 `-displayfd`、TCP display、随机 Xauthority cookie、built-ins 字体，不依赖 `/tmp` socket。Mesa 驱动目录连接到环境已有 `/usr/lib/x86_64-linux-gnu/dri`。必须查看 glxinfo 的 renderer 与 OpenGL version；仅退出码0不代表生成了上下文。
7. 原版资产索引为 17。测试只准备非音频素材，**保留 build.gradle 对 downloadAssets 的禁用**，不运行默认全量资产下载。`build/moddev/minecraft_assets.properties` 的键为 `assets_root` 与 `asset_index`。`evidence/asset-preparation.json` 记录实际资产数量。此测试没有音频覆盖。
8. 第三方模组使用 `mods-lock.json` 原始 HTTPS 链接下载，核对 SHA1/SHA512；不要把候选模组表中的所有项目都加入实例。实际测试仅三项。若准备其他模组，先确认内容、许可、加载器和依赖，并单独验收。
9. 将 `fixtures/datapack` 放入测试存档，`fixtures/resourcepack` 放资源包目录。模型包格式34，数据包格式48。`home` 函数是重建测试小屋的破坏性场景初始化，**不得在个人正式存档直接运行**。正常玩法无需运行它。

当前客户端开发模式只用于正常官方开发测试，不是账号登录验证。不要添加破解、认证绕过或冒用用户身份的代码。用户导入时使用自己的正常 Minecraft Java 账号。

## 维护规则

每次更新固定版本锁；世界变更先复制、备份再测试。普通内容更新包不得覆盖 `saves/`。跨 Minecraft 大版本、换加载器、删实体/方块模组都需另做迁移验证；同版本两次启动通过不是永久无损保证。

用户实际游玩后的进度在用户机器，需上传或明确授权的同步方式才能维护。禁止用仓库内的测试模板覆盖最新进度。

## Prism 导入验证的本地环境适配

本环境使用 Prism 12.0.0 官方 Linux portable。Qt 不自动采用 shell 的代理，需在本地独立 profile 的配置中按当前 HTTPS_PROXY 设置 ProxyType=HTTP、ProxyAddr、ProxyPort；这些值不能入包或写死。

该便携包的 Qt 没有采用环境 CA bundle。`tools/qt-trust.cpp` 使用 Qt 官方 `QSslConfiguration::addCaCertificates` 加入环境提供的两张 CA，保留 TLS 验证；没有忽略 SSL 错误。开发适配器只在云端测试启动器进程加载，不进入 `.mrpack` 或用户安装环境。编译使用 Debian qt6-base-dev 头文件，链接 portable 中的 Qt6Core/Qt6Network。`tools/prism-ui.py` 启动 portable 内的官方实际可执行文件及其随包 loader，并设置库和插件路径，避免外层 sharun 重写 CA 变量。

启动器首次向导可以先完成导入；不添加虚构账号，也不启动普通账号游戏。微软登录与在线游玩必须使用用户自己的账号另行验证。自更新检查在云端 portable 直接 loader 方式下报 updater 退出127，不影响随后独立检查的整合包导入；不把它记成游戏或导入已失败，也不宣称启动器自更新通过。

Prism 12 在导入时默认补齐游戏资产。云端导入验证明确设置官方 `DownloadGameFilesDuringInstanceCreation=false`，只验证实例、模组与 overrides 安装；游戏图形和逻辑由前述 NeoForge 官方开发客户端独立验收。不要在这里重新开启全量音频资产下载。
