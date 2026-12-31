# 原生入口与复测

## 找到工具

关闭 Antigravity 后，仍可在 HarnessKit 的「扩展」里选桌面应用、工作站、云服务或 CLI。选「文件设备」并搜“下载”，打开 Gopeed。展开右侧箭头可看版本、程序位置和来源。“检查位置”表示当前装配记录没有可用目标，不能据此认定程序已装好。服务按各自的装配结果登记，启动和停止调用同一套本机服务脚本。Google Colab 直接打开官方网页，由账户显示算力和额度。

在「文件设备」搜“手机投屏”打开 [scrcpy](https://github.com/Genymobile/scrcpy/blob/v5.2/doc/windows.md)。用数据线连接自己的 Android 手机，仅在手机上确认本机的 USB 调试授权。投屏界面支持远程操控手机。未接设备或未授权时，查看原生控制台提示。已有 ADB 路径和 Android SDK 只传给本次启动的进程，不修改系统 PATH。

上游 [HarnessKit 1.19.0](https://github.com/RealZST/HarnessKit/tree/1573269b3e572d3891db726ab53fcc6bba2384d7) 的 Kit 可收录原生解析的 Skill、MCP、CLI 和配置文件。插件、Hook 和人工应用各自保留原来的管理方式。工作站版沿用扩展、工具集、配置、市场及原有代理适配。项目内的 `.agents/workflows` 由配置页索引，`scripts/workflows/*.py` 可在扩展的工作流筛选中找到。查看并核对脚本，再把提示发给项目中的 [Antigravity 动态工作流](https://antigravity.google/docs/dynamic-workflows/)。索引本身不执行代码。

## 组合任务方法

在 Antigravity 的 MCP App 面板打开 [Skill Dock 1.1.1](https://github.com/gjellerup1857/antigravity-skill-dock/tree/914e56617666b12a98cda1bd21b34da87297e9e6)。在「当前任务」里筛选「笔记阅读」，展开 Obsidian，点「原文」预览实际文件。勾选“检索与维护笔记库”和“双链笔记与标注”，再复制命令并粘贴到问题开头，例如

```text
/obsidian-cli /obsidian-markdown 找到本周有关微积分的笔记，只列出值得补上的双链，等我确认再编辑。
```

命令引用遵循 [Antigravity 斜杠命令](https://antigravity.google/docs/slash-commands/)。先用 `/skills` 核对会话，Obsidian CLI 还要求正在运行的应用和本机 CLI 支持。勾选或复制均不会发送问题。列表依据已发现文件展示，同名冲突、停用和声明禁止斜杠的技能无法加入命令。MCP 连接、工具与授权看 `/mcp`，插件看 `/plugin`。配置变动后请刷新并在新对话核验。令牌数只估算索引开销。

外部方法从 [原生发现清单](https://antigravity.google/docs/customization-discovery/) 读取。个人清单可声明工作区外的绝对路径，项目清单只在当前工作区内补充发现。使用外部只读引用时不向项目复制，也不回写到主源。Dock 用选定的相对路径和 SKILL.md 的 SHA-256 标注原文是否匹配。HarnessKit 展示套件锁定的上游提交。在桌面「扩展」搜“调查”，点“开展系统性调查”，选“预览原文”核对本机 SKILL.md，或用“定位原文件”打开所在目录。上游自带的总库挂载功能仍会复制目录，私有方法请保留在外部引用中。

## 限定启动范围

`%LOCALAPPDATA%\PersonalProxy\launch.json` 由工作站装配入口写入，每个已装好的工具有独立的 `path` 和 `version`。桌面程序使用绝对路径，Hermes 使用安装包解析出的应用标识。服务只接受固定 ID 与动作，通过已安装的 `scripts/launch.ps1` 启动。浏览器预览无法启动 Windows 程序。不要把密码、令牌或可执行命令放进该文件。

`Install-SkillDock -Archive $zip -Node $node` 将签收后的独立插件装入个人插件目录，分别写入 MCP 与两个钩子的 Node 绝对路径。未使用全局 MCP、钩子或其他插件配置作为写入目标。重装相同包保持原目录，升级时只暂存回滚目录；替换成功即删除旧插件，不留下历史副本。私人总库位于插件目录外的 `~/.skill-dock`，原样保留。装配前核对上次签收的文件和目录。遇到未托管的旧插件、目录链接、手动修改或新增的文件，程序会保留原目录，提示核对后再装配。Node 由统一装配入口提供。

## Windows 运行环境

装配时，先检查 [Microsoft WebView2 运行时登记](https://learn.microsoft.com/microsoft-edge/webview2/concepts/distribution)。本机已有有效版本时沿用现有运行时。缺失时，核对随包提供的微软完整离线安装程序的长度、SHA-256 和 Authenticode 发布者，再调用原安装程序。安装后仍未检测到运行时会给出明确错误。Evergreen 运行时后续由微软更新。

Skill Dock 的两个钩子均从标准输入读取 UTF-8 JSON，接受文件开头的字节顺序标记。切换到另一个项目后，打开面板核对项目目录。若没有切换，请核对 Antigravity 的插件启用状态与项目受信任状态，以及钩子记录的 `active-workspace.json`。请勿将自己的工作区记录提交到代码库。

验收脚本只在临时 GitHub Windows 测试机上运行。它们检查原生窗口、WebView2 页面、真实指针点击和子进程路径。微软对[提权宿主的调试参数](https://learn.microsoft.com/microsoft-edge/webview2/concepts/security)有限制，因此仅在提权测试机中临时设置 HarnessKit 专属浏览器参数，测试结束即还原。用户安装脚本和正式应用不会开启调试端口。

## 从源码复测

使用完整仓库的 `delivery/professional.json` 和 `native/HarnessKit/src/lib/labels.json`。两件产品共享这两份资料，前者为来源与版本锁，后者为中文检索词。更换锁中的选定方法后同时重建两件产品。上游许可与修改范围见各目录的 LICENSE 和 NOTICE.md。原 HarnessKit 保留权利的图稿已剔除。

- Node 24 下在 `native/skill-dock` 运行 `npm ci`、`npm run build`、`npm test`。测试含隔离工作区、只读来源、同名保护、完整 27 个工具 RPC 以及外部配置读取。开发测试使用隔离的 HOME。交付包无需在用户机器运行 npm。
- 在仓库根目录用 Python 3.11+ 执行 `python native/package.py dock`。检查 `native/out` 生成的 ZIP 有自包含 MCP 服务、HTML 面板、两个钩子、原生助手技能和许可说明。
- Windows CI 按 `.github/workflows/native.yml` 运行。HarnessKit 前端为 React/Vite，桌面为 Tauri。Windows 桌面版静态链接 C 运行库。打包后通过实际窗口启动 Gopeed，检索继承清单中的中文用途，再核对页面原文与上游 SHA-256。另一个任务用 Windows PowerShell 在含中文与空格的目录连续安装两次，用 cmd.exe 调用两个钩子，验证手改配置和新增资料不会被覆盖。结果应以同次构建日志和产物为准。
- 如本机已有官方 CLI，用 `agy plugin validate <插件目录> --strict --json` 和 `agy plugin list --json` 检查插件结构与启用状态。校验成功和工具清单可读不代表当前登录会话已允许调用。
