# 当前主线：Minecraft Java 云端工作站

## 2027-01-02 初始化验收完成

- 环境公开发行 minecraft-workstation-env-v1：SDK349203904 bytes、对应构建源码125498150 bytes，服务器摘要及新检出下载一致；旧草稿已清理，不改变其他产品latest。
- 本地预制层离线恢复、独立新GitHub检出冷构建3分14秒/真实世界退出0、暖缓存离线构建13秒、13项恢复保护回归及存档逐文件还原全部通过。
- GitHub53276291012使用固定Debian13新系统，从发行资源恢复SDK、OpenGL、构建、打开世界和保存退出全部成功。第一次缺libGL的主机问题已修复并复验。
- 实际跨工具操作Minecraft：截图、鼠标打开世界列表、Escape返回、原生退出0；默认开发状态已就绪，游戏及显示进程均关闭。
- 主入口/来源/版本锁/配方/资源契约/维护与交接已入库；后续从minecraft/HANDOFF.md继续内容设计，无需重做环境选型。不把技术小屋和原版狼当成最终美术或完成的游戏。


## 2027-01-02 用户确认与初始化

- 用户明确选择 Minecraft Java，先完成可恢复开发资源，再开始内容设计。
- 根 README/AGENTS 与统一 workstation.py 已转到 Minecraft，旧已发行产品与桌宠保持独立。
- 349203904 字节预制 JDK/Gradle/显示层已组装，中文空格新目录离线恢复和 OpenGL4.5 通过。
- 新 pineapple_workstation 模组冷构建通过，非音频资产186项，独立保护/恢复测试12项通过。
- 正在执行真实客户端与 GitHub 环境附件发布/回读/新检出冷恢复；未将这些未完成项标为通过。
- 持续接续以 minecraft/HANDOFF.md 和 minecraft/locks 为准。

---
以下保留既有独立产品的原始记录：

# Personal Proxy v3.3 当前施工记录

## 2026-12-31 新工作室正式开工

- 用户批准完整 v3.3 施工、指定模型、独立验收和及时推送。
- 新目录 studio-v33/workstation；实际 work.py、外置 Token、--branch work/ai-workstation --full 打开，起点 9cb713123e8b7d672ff55df46c2a65ba88312aaf。
- 完整原文 docs/CONTRACT-v3.3.md，81,268 bytes；全部合同、根规则、README 和最近记录已读。
- 删除 96 个失败工作站文件；现有桌宠及必要构建依赖 64 个文件逐字节未改，不参加新发行。
- 三位 GPT-6.3 Astra / xhigh 已开始独立产品督导、原生入口设计、官方目标平台资源准备。
- GitHub 读写权限已核实，尚未宣称新的安装或业务验收完成。
- 下一步：原生原型审议、实际资源获取、各领域核心工作站、目标平台构建、装配和发行。

- 推送前检测到远端独立桌宠更新 e8fc155，正常合并其代码和专属文件；本轮不运行或修改该产品。

## 2026-12-31 原生产品与真实业务

- Linux 容器业务 CI 52962183030 已成功：Monica 原生联系人/备注/重启保留、RSSHub→TrendRadar 采集/报告/SQLite/三项真实 MCP 查询。四件镜像导出并重载后已放 GitHub draft release。
- Windows 业务 CI 52962981281 的账本、编辑器业务通过；清理已导入 PyYAML DLL 时被 Windows 文件锁拦截，改为子进程验证后再清理，等待重跑。
- 专业包实有 10 个上游、45 个默认方法、完整引用、许可与 CLI；中文路径重装、未托管宿主配置保留、外部私人 Skill 原文及相对资源保留已实测。
- Skill Dock 成品已用官方 Antigravity CLI 1.6.7 严格校验和真实插件启用列表核实；原生 MCP App、两个钩子、多选与原文预览已运行。模型会话调用尚待本人登录。
- HarnessKit Windows 原生编译成功；路径测试的系统 where.exe 替身不适用，已改为真实 PowerShell 参数往返，最新 Windows 构建及 Gopeed 点击链仍待重跑。
- 原生包中文路径暴露 Windows bsdtar 参数编码问题，已改用 Unicode 工作目录和 ASCII 相对归档名，等待 Windows PowerShell 5.1 复核。
- 正在完成学习/OCR、艺术、云端同步及统一装配。未将 draft release 或未通过的步骤标为最终发行。

## 2026-12-31 分项业务通过，进入实际整套装配

- Windows 原生 UI 52970184668、静态 CRT 52969067805 已通过：真实 HarnessKit 窗口点击 Gopeed，搜索“调查”、展开继承方法原文并核对摘要；Dock 原生钩子、多选、复制和实际 MCP 已核验。手机投屏加入后另跑最终原生构建。
- 原生包 Windows 52965005131、学习与 OCR 双平台 52967639840、生活双平台 52966540911、艺术 Windows 52968695549、云本同步 Windows 52969067899 均通过。明确本人账户、手机硬件、WSL/Docker 注册等本机接续不属于这些测试的通过范围。
- 完整 45 方法从发行包隔离安装；实际断点与改口任务导出可编辑 Word。独立督导复算并核对原文、结果及私人 Skill 原件保留。可重做脚本 scripts/workflows/bootstrap_review.py 与讲义已纳入 Core。
- 完成 10 页离线中文手册，覆盖实际应用、一天使用导览、私人方法接入、工作流、艺术和云本协作。319 个本地链接核对无缺件或错误锚点。
- 新增 scrcpy 官方便携包与完整对应源码和依赖源码，三个发行件均已上载并核对服务器摘要；设备诊断复用 Windows 原生命令，重复文件只预览指定目录。首次启动 Everything 前排除旧手机静态备份，既有设置保持。
- 首次统一装配已安装普通依赖，但 Windows 快捷方式在中文路径下失败，且 HarnessKit 正式清单当时未完成。已改为 Unicode IShellLinkW/IPersistFile 并增加实际链接回读；尚待整体 Windows CI。
- 最后发行验收将从 GitHub 实际 Start.zip、core 和全部资源装配，删除临时来源后运行安装副本、复装及真实 HTTP/停止操作。当前仍为草稿发行，未宣称整套通过。

## 2026-12-31 实际发行包通过 Windows 整装

- 运行52974578638、提交7cad35576f：从GitHub读回Start和49件资源，50个下载摘要与锁定清单一致，未重建。中文路径安装、临时来源移除后复装、缺包后恢复、快捷方式和既有配置保留全部通过。
- Texo、PyGWalker实际HTTP 200、重开复用与停站；账本建库与停站；跨进程CPU结果保持后生成Word，OfficeCLI校验通过。修复了Windows Pandoc必须显式指定二进制输出文件的差异。
- 新版Core 126个文件，4,190,260 bytes，SHA69f9361471368127a1065ab45255cb7a9ce19d4f0252799c28a1c6e49d795a61；Start 8,976 bytes，SHAe74aa9bda784f9b9f31be3cf6b4bc4319ee7918f91501dea8768934e180d8bf2。
- H产品终审与独立发行审查J均已放行候选，先前提出的影响使用问题已闭环。个人厂商注册、OAuth、手机及WSL设备条件保留为合同第13节本机接续。
- 独立桌宠由其他工作继续更新。本工作分支正常合并其提交；本套件正向文件白名单未包含其源码、素材或运行时。
- 下一步：将同一候选正式公开，匿名核对实际取得；本机用户执行已准备的安装与授权流程。

## 2026-12-31 正式公开及下载闭环完成

- 公开发行：https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/personal-proxy-v3.3.0 ，Release505301523，tag提交f495d5aea20c95055e6cbfe2cfb8039f13ca265c。未更改仓库其他产品的latest发行指向。
- J独立匿名下载Start与Core，HTTP200、完整SHA和ZIP CRC一致，不用Token/账户/Cookie。
- 实际运行原发行Get-Workstation.ps1 -NoInstall，45件正确资源复用，另外4件OCI共673,268,071bytes直接匿名下载，全部49件校验完成并退出0。
- 已核对提供的GitHub凭据未进入Start或Core任何条目。最终普通资源总量2,912,327,637bytes；56个Release附件中仅49件是目录所需资源，其余是入口、总目录、校验表和镜像元数据。
- 远端产品、业务、发行与整套装配验收完成。无已知未解决的本轮阻塞项；后续是按中文手册在本人Windows执行统一装配、完成本人授权与设备接续。
