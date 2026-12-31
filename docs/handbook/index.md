# Personal Handbook

## 从你想做的事开始

你可以直接打开下载器、账本、个人档案、公式识别和剪辑界面，也可以让 Hermes 使用真实工具帮忙，或在 Antigravity 中选择完整专业方法完成工程与研究。

**第一次使用，先看[安装与本机接续](install.md)。** 已经装好则打开开始菜单的「Personal Proxy」，选择具体应用，或打开 HarnessKit 的「应用与扩展」页。普通应用不需要先启动 Antigravity。

| 我想做什么 | 入口 | 具体操作 |
| --- | --- | --- |
| 下载文件、暂停恢复 | Gopeed | [日常电脑与手机](devices.md) |
| 电脑手机传文件、复制粘贴 | LocalSend、SyncClipboard | [配对和原生设置](devices.md) |
| 查看和操作自己的 Android 手机 | scrcpy | [原生投屏与已有 SDK](devices.md#看手机屏幕检查电脑状态) |
| 检查电池、磁盘、网络与重复文件 | Windows 原生诊断 | [只读查询和指定文件夹预览](devices.md#看手机屏幕检查电脑状态) |
| 查文件名、找正文中的字 | Everything、ES、ripgrep | [限定目录搜索](devices.md) |
| 让贾维斯处理电脑与生活事务 | Hermes | [模型授权、工具和微信入口](devices.md) |
| 管联系人、关系和生活记录 | Monica | [档案与生活](life.md) |
| 核对账单、看收支 | Bookkeeping、AutoAccounting | [预览、去重与报表](life.md) |
| 阅读自己选的新闻与 RSS | TrendRadar + RSSHub | [订阅、日报和历史](life.md) |
| 整理有权使用的微信文章 | 原生分享、Readability、笔记 | [信息消化与健康资料](life.md) |
| 对照教材论文、整理理解 | Gemini Notebook/NotebookLM、Obsidian | [阅读与笔记](learning.md) |
| 做实验、看数据、验证结果 | Colab、DuckDB、PyGWalker、按需 Qlib | [学习与科研](learning.md) |
| 图片或 PDF 公式变为 LaTeX | Texo 原生识别界面 | [公式识别与复核](learning.md) |
| 写文档、转换格式、编辑 PDF | OfficeCLI、Pandoc、PDF4QT | [文档和可编辑样例](learning.md) |
| 用 Flow 权益创作并剪成片 | Flow + Shotcut | [艺术工作站](art.md) |
| 找方法、选择专业能力 | HarnessKit、Skill Dock、原生斜杠 | [专业能力与私人 Skill](professional.md) |
| 接着做完讲义，核对资料和商品 | 原版专业方法、资料工作流 | [可重做的实际任务](methods-evidence.md) |
| 把适合的任务交给云端继续 | Gemini Task、Drive 专用交接区 | [云本协作](cloud.md) |
| 看真实套餐、配额和费用 | Google、Flow、Colab 原生控制台 | [权益和资源](cloud.md) |
| 按一天生活熟悉所有入口 | 从早晨到晚上 | [一天的使用导览](day.md) |

## 常用位置

**开始菜单 → Personal Proxy** 直接打开具体应用、工作站和手册。**HarnessKit → 应用与扩展** 全局找工具、看类型与来源，打开应用或查看专业能力；原有 Kits 按真实支持的类型组成组合。**Antigravity → Skill Dock / 原生斜杠** 为当前任务搜索、预览、选择方法；桌面应用不需要拖入对话。

Hermes 是本地管家，Antigravity 做专业工程，Google 的个人云端 Agent 负责账户实际支持、适合云端继续的任务。在线工具的地区、套餐、登录和权限以本人账户为准。

## 我不想找快捷方式

默认安装目录 `D:\AIOS\PersonalProxy`。在这个目录的终端调用：

```powershell
.\pp.cmd
.\pp.cmd -Id status
.\pp.cmd -Id gopeed
.\pp.cmd -Id bookkeeping
.\pp.cmd -Id ocr
.\pp.cmd -Id pygwalker -Action pick
.\pp.cmd -Id art
.\pp.cmd -Id trendradar -Action edit
.\pp.cmd -Id handbook
```

OCR、交互数据等服务由统一入口管理自己启动的进程。重复打开复用服务，停止只针对本工作站管理的实例。

```powershell
.\pp.cmd -Id ocr -Action stop
.\pp.cmd -Id pygwalker -Action stop
.\pp.cmd -Id bookkeeping -Action stop
.\pp.cmd -Id monica -Action stop
.\pp.cmd -Id trendradar -Action stop
```

Shotcut 保存后正常关闭。停止艺术工作站只请求原生应用正常退出；未保存作品应在编辑器处理，不能为了结束服务强杀作品。浏览器在线页面使用自己的窗口关闭。

## 数据在哪里

| 默认位置 | 内容 |
| --- | --- |
| `D:\AIOS\PersonalProxy` | 工作站入口、适配器、当前发行配置和手册 |
| `D:\AIOS\packages` | 校验过的发行资源及官方接续下载 |
| `D:\Tools\packages` | 隔离 Python/Node、便携程序和模块环境 |
| `D:\AIOS\Skills` | 完整上游方法、原生发现索引 |
| `D:\Personal\Study` | 新建学习样例、Notebook 和数据产物；原有 Vault 不迁移 |
| `D:\Personal\Projects\Art` | 素材、分镜、Shotcut 工程和导出 |
| `D:\Personal\Life` | 账本、信息资料及服务配置；Monica 数据库另在 Docker 持久卷 |
| `D:\Personal\Inbox\CloudExchange` | 明确选定的小型交接、摘要和成果链接 |
| `%LOCALAPPDATA%\PersonalProxy` | 本次装配状态、启动注册、同步状态 |

实际自定义路径以 `install.json` 的 `paths` 为准。安装器不覆盖原有私人 Vault、私人学习方法、研究环境和其他研究分支。现有桌宠独立运行，不属于本套件。

## 出错先看哪一项

`pp.cmd -Id status` 显示分项装配结果。一个模块仍需本人登录或本机系统能力，其他原生工具仍可使用。先看该项的真实提示、原生状态及对应手册，再重试同一装配入口；正确资源会复用。

普通资源随发行提供。Hermes、Docker 和缺失的 Obsidian 走固定版本、来源、校验及接续的官方安装路径。本人模型授权、Google 登录、手机配对、Docker 首次条款和 Windows 系统功能在本机完成。豆包按统一入口操作，不需要重新搜索、重新设计或另找下载站。
