# Personal Proxy · 个人 AI 工作站

Windows 11 x64 / WSL 的原生个人工作站。**3.3.0 已通过实际发行包的 Windows 装配与独立业务验收。**

下载、查文件、记账、个人档案、读信息、识别公式和剪视频都有可以自己打开的界面。Hermes 负责本地日常事务，Antigravity 调用完整专业方法，云端任务与资料通过明确选择的交接区协作。

## 取得成品

[发行页](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/personal-proxy-v3.3.0) · [安装步骤](docs/handbook/install.md) · [中文手册](docs/handbook/index.md) · [从起床到入睡](docs/handbook/day.md)

下载 [PersonalProxy-3.3.0-Start.zip](https://github.com/SOMEBODYJUN/co-work-anl/releases/download/personal-proxy-v3.3.0/PersonalProxy-3.3.0-Start.zip)，完整解压，双击 `Start.cmd`。同一个入口取得并校验本版所需的成套资源，再装配到 D 盘。中断后重新运行即可接续；普通安装不需要你另找软件、克隆上游、准备 Python 或编译桌面应用。

Hermes、Docker 和缺失的 Obsidian 按锁定来源、版本、摘要和签名从官方接续；模型授权、Google 登录、手机配对及 Windows 本机能力在对应原生界面完成。常用工具可以各自使用，不要求后台同时启动全部工作站。

## 你会打开哪些东西

| 想做的事 | 实际产品与入口 |
| --- | --- |
| 找应用和专业方法 | **HarnessKit 1.19.0** 的「应用与扩展」、原生 Kits；按实际类型打开应用、查看完整方法和工作流 |
| 在当前任务选择方法 | **Skill Dock 1.1.1** 原生 MCP App、原文预览、多选和复制请求；宿主原生 `/skills` 和动态工作流 |
| 个人管家 | **Hermes 1.1.2** 官方 Desktop / CLI，实际模型授权及本人设备 |
| 下载、搜索、跨设备 | **Gopeed、Everything / ES、ripgrep、LocalSend、SyncClipboard、scrcpy** 原版程序 |
| 生活与信息 | **Monica、Bookkeeping、AutoAccounting、TrendRadar + RSSHub**；原生界面、真实数据与接口 |
| 阅读、认知与研究 | **Gemini Notebook / NotebookLM、Obsidian、Colab**，完整上游研究与认知方法，私人方法按原路径接入 |
| 交互数据与量化 | **DuckDB、PyGWalker、Qlib**；本机样例、实际查询与按需环境 |
| 数学公式 OCR | **Texo** 原生界面及随包模型，图片/PDF 识别、预览、复制 LaTeX |
| 文档和图表 | **OfficeCLI、Pandoc、PDF4QT、draw.io、AntV、Python 绘图**；可编辑 Word、PDF 和图表样例 |
| 艺术工作站 | **Flow** 官方积分与 Agent 路径，**Shotcut** 原生后期；随包完整静音示例工程、素材和成片 |
| 云本协作 | **Gemini Task、Drive、Rclone** 专用交接区；选择性同步、冲突保留及登录后补跑 |

专业方法发行包含 **10 个上游来源、45 个默认方法**，保留作者原文、脚本、参考资料和许可。私人学习 Skills 独立导入。[专业方法与私人接入](docs/handbook/professional.md)解释原生发现机制；[真实资料处理任务](docs/handbook/methods-evidence.md)可以接续复算并导出可编辑讲义。

## 本机的常用位置

| 位置 | 内容 |
| --- | --- |
| `D:\AIOS\PersonalProxy` | 入口、安装维护脚本、配置与离线中文手册 |
| `D:\AIOS\packages` | 校验过的发行资源、源码、模型、依赖和容器 |
| `D:\Tools\packages` | 独立解释器、便携软件及按需运行环境 |
| `D:\AIOS\Skills` | 完整上游方法及原生发现清单 |
| `D:\Personal` | 按需产生的学习、生活、艺术成果和云端交接 |

自定义目录见安装页。原有私人 Vault、研究项目、Python 环境和桌宠继续独立使用；工作站不更改系统 PATH、代理或时区。

安装后，在工作站目录可以直接运行：

```powershell
.\pp.cmd
.\pp.cmd -Id status
.\pp.cmd -Id gopeed
.\pp.cmd -Id bookkeeping
.\pp.cmd -Id ocr
.\pp.cmd -Id art
.\pp.cmd -Id handbook
```

## 验收与本机接续

[验收报告](docs/ACCEPTANCE.md)列明各工作站的实际业务与设备边界。[Windows 总装](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52974578638)直接使用 GitHub 上的真实 Start 与 49 件资源，在中文目录安装、复装恢复，实际打开并停止 OCR、数据页和账本，接续生成可编辑 Word。常规资源约 2.91 GB，官方接续项另按是否已有兼容安装取得。

本人模型与 Google 授权、手机配对、Docker 首次启动及 WSL/虚拟化以本机为准。通过的测试不代表已经替本人登录或消耗 Flow 积分。

## 维护和接续

[施工合同](docs/CONTRACT-v3.3.md)定义产品范围，[工作记录](WORK_LOG.md)记录真实进度。源代码位于 `work/ai-workstation`，大型安装资源位于配套 Release。修改前阅读 [AGENTS.md](AGENTS.md)，使用独立工作目录，保留私人数据与其他研究分支。独立桌宠不参与本套件构建、测试或打包。
