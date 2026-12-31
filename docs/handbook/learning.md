# 学习、科研与文档

## 我想做什么

| 目标 | 先打开 | 可以留下的成果 |
| --- | --- | --- |
| 对照原文，记下我改过的想法 | [NotebookLM](https://notebooklm.google.com/) 与 Obsidian | [口述原件](../../stations/learning/vault/口述原件.md)和[整理后的样例](../../stations/learning/vault/均值的不确定性.md) |
| 核对论文里的一个思路 | [Colab](https://colab.research.google.com/) 导入 [bootstrap_mean.ipynb](../../stations/learning/bootstrap_mean.ipynb) | 可重跑的 Notebook、[报告](../../stations/learning/report.docx)和[交互图](../../stations/learning/figure/index.html) |
| 把教材公式贴进笔记 | Texo 公式识别 | 对照预览修订后复制，或保存为 `.tex` |
| 在一张表上找规律 | PyGWalker | 图表配置、筛选条件与可复算的 DuckDB 查询 |
| 核对量化计算的时间顺序 | Qlib 的 [risk.ipynb](../../stations/data/risk.ipynb) | 独立记录信号、调仓、成本与样本外结果 |
| 改报告、PDF 或流程图 | 现有 Office、PDF4QT、[draw.io](https://app.diagrams.net/) | 可编辑的 DOCX、PDF 副本和 [drawio](../../stations/learning/experiment.drawio) |
| 预览网页、看部署记录 | 本地交互图、[GitHub Actions](https://github.com/SOMEBODYJUN/co-work-anl/actions) | 渲染结果、检查记录与失败步骤 |

本章所有数据均为合成样例。可关闭 Antigravity 后独立打开应用。安装采用默认路径时，在原生 Windows PowerShell 中运行以下任一行即可进入对应入口。

```powershell
D:\AIOS\PersonalProxy\pp.cmd -Id ocr -Action open
D:\AIOS\PersonalProxy\pp.cmd -Id pygwalker -Action open
D:\AIOS\PersonalProxy\pp.cmd -Id pdf4qt -Action open
```

### 让 AI 或命令行处理具体文件

装配完成后，在同一个 PowerShell 窗口执行一次本段。以下 `& $py @study` 都使用它。自选安装目录时，先把四个路径改成装配时的实际值。使用工作站的解析函数，避免误调私人解释器。

```powershell
$root = 'D:\AIOS\PersonalProxy'
$assets = 'D:\AIOS\packages'
$packages = 'D:\Tools\packages'
$homeStudy = 'D:\Personal\Study'
. "$root\scripts\lib\native.ps1"
$py = Resolve-NativePackage -Id python -PackagesDir $packages
$node = Resolve-NativePackage -Id node -PackagesDir $packages
if (!$py -or !$node) { throw '请先完成原生运行时装配' }
$station = "$root\stations\learning"
$samples = "$root\stations\ocr\examples"
$study = @('-I','-X','utf8',"$station\entry.py",'--home',$homeStudy,
           '--packages',$packages,'--assets',$assets,'--node',$node)
& $py @study check
```

`check` 核对九个离线发行文件的长度与 SHA-256。第三方网页、Obsidian 专有安装器及账号状态不在这九项里。重试本模块装配可执行 `& $py @study install`。操作会核验本模块的锁文件、安装器 wheel、文档方法入口和公式模型，再用样例查询验证数据环境。

## 阅读时保留我的修正

在 [NotebookLM](https://notebooklm.google.com/) 新建专题，只添加有权交给该服务的原文。请它定位作者讨论重抽样分布的段落，从回答的来源标记回到原文核对。已有 Zotero 条目可以继续保存文献、版本和页码。私人手写页、口述稿与想法先留本地。

运行 `& $py @study notes`，资源管理器会定位 `D:\Personal\Study\Bootstrap 阅读样例`，同时打开 Obsidian。在库管理器中选择“打开本地仓库”，选这个文件夹。打开“均值的不确定性”，点双链回到“口述原件”，检查这几处。

- 口述稿保留了“标淮差”的错字，在整理稿中改为“标准差”。
- 作者的思路、我的推测、撤回的推测和待查问题各有位置，原话“别把这个写成总体已知”仍可回查。
- 尝试编辑一个待查问题，关闭后再运行 `notes`。已有样例目录会保留，工作站不会把你的改动还原成样例。

不移动、合并、扫描或批量格式化现有三个库和 Git 历史，包括 qrxnote。原笔记提取 Agent 继续独立工作。真正入库时，按你现有的 Schema 和意愿逐条选择。Linter 会改写文本，Easy Typing 会介入输入，保留现有插件选择，调规则时先在样例库观察中文标点和公式的差异。

**Obsidian 与私人方法。** 先查找原生应用及注册位置，缺失时才从[官方发行页](https://github.com/obsidianmd/obsidian-releases/releases/tag/v1.16.2)续传安装器，核对摘要和 Windows 数字签名。要由 AI 调用官方 CLI，请在 Obsidian 的“设置 → 通用 → 命令行界面”启用，按[官方说明](https://obsidian.md/help/cli)确认安装器版本至少 1.12.7。只在独立库中试读，传明确的库名和文件路径。已有原版 [Obsidian Skills](https://github.com/kepano/obsidian-skills) 插件优先。

私人统计、量化、问题构建及学习方法仍可交给你已有的兼容客户端。需要 Antigravity 发现一项时，用 `scripts\professional.py link --skills-root` 指向已装配的方法目录，并用 `--path` 指定该项含 `SKILL.md` 的原始文件夹。它登记原路径、前后校验原文，附带资料继续按相对路径读取。重开会话，在 `/skills` 核实名称和来源，再用一个已知问题检验实际调用。普通编程无需将整库或聊天记录载入上下文。

## 从原始论文到可核验的实验

阅读 B. Efron 的 [Bootstrap Methods: Another Look at the Jackknife](https://doi.org/10.1214/aos/1176344552)，*The Annals of Statistics* 7(1), 1979, 1–26，先看摘要和第 1 节。[华盛顿大学课程保存的论文副本](https://sites.stat.washington.edu/courses/stat527/s14/readings/ann_stat1979.pdf#page=2)可用于对照。用 `comprehensive-search` 找原文、勘误与后续研究，按需用 [Orchestra Research](https://github.com/Orchestra-Research/AI-Research-SKILLs) 的 `academic-plotting`、`ml-paper-writing` 和 `ara-rigor-reviewer` 分别查验作图、引用与论证。任何结论都回到原文定位。

下面检验的是自拟例题。给定 2、3、6、9，以相同概率独立有放回抽四次，重抽均值的条件标准误是多少？

1. 运行 `& $py -I "$station\bootstrap_mean.py"`，或在 Colab 按顺序运行配套 Notebook。纯 CPU 即可。
2. 枚举 256 种有序结果，标准误为 **1.369306**，与经验分布的解析结果相符。固定种子 741，模拟 50,000 次得到 **1.368747**。
3. 用分母为 `n−1` 的样本方差估计总体方差，得到常用的均值标准误估计 **1.581139**。两种算法的比值是 `√((n−1)/n)`。增加模拟次数不会消除分母的取法差异。
4. 执行 `Start-Process "$station\figure\index.html"`。把滑块从 4 推到 5，观察有序结果增加为 1,024 种，条件标准误降至 1.224745。只有 4 对应与原样本等大的普通自举。
5. 继续追问四个观测能否代表总体、独立重抽会怎样破坏时间结构。这个算例不能解答这两个问题。

这条练习只用上面的样例。长期研究分支、旧实验、Lean 和现有研究环境均保持独立。

## 什么时候去 Colab

**手动运行。** `& $py @study notebook` 打开 [Colab 原生页面](https://colab.research.google.com/)并定位样例。在“文件 → 上传笔记本”选 `bootstrap_mean.ipynb`，确认当前 Google 账号，先用 CPU 运行全部单元并核对上面的三个结果。将副本保存到 Drive 或下载 Notebook。使用自己的大文件时，在左侧文件面板挂载已授权的 Drive，只读必要目录。运行陌生 Notebook 前先审查代码，挂载后代码可能访问该账户中的其他文件。

**需要 GPU 时。** 先看运行时的资源面板和当前余额，再到“运行时 → 更改运行时类型”选实际可用设备。运行结束保存成果并断开和删除运行时。临时 VM 上的 `/content` 不保证保留。历史订阅、学生身份与赠金记录无法证明当前有可用计算单元。[Codespaces](https://github.com/codespaces) 的机器、存储也有独立用量。

**命令行。** [Google Colab CLI](https://github.com/googlecolab/google-colab-cli) 0.8.1 上游支持 Linux 和 macOS。Windows 入口调用已有 WSL 的 Ubuntu-24.04 与 `/usr/bin/python3.12`，通过 `wslpath` 转换 Windows 绝对路径。先执行以下两项，第一条只装配离线 wheel 并显示帮助。第二条会连接 Google 并可能要求 OAuth 登录。

```powershell
& $py @study colab --help
& $py @study colab usage
```

在自己的浏览器核实账户，按官方流程返回 WSL。`~/.config/colab-cli` 中的会话状态和授权信息留在该 Linux 用户下，避免把输出、日志和令牌提交到仓库。确认本次用量后，`& $py @study colab example` 会把上面的公开脚本提交给临时 CPU 运行时，结束时由上游释放。用 `& $py @study colab sessions` 核对。需要持续会话时，给本次运行选独立名称。

```powershell
& $py @study colab new -s bootstrap-demo
if ($LASTEXITCODE -ne 0) { throw '未创建新会话，请检查授权和配额' }
try {
    & $py @study colab exec -s bootstrap-demo -f "$station\bootstrap_mean.ipynb"
    & $py @study colab status -s bootstrap-demo
} finally {
    & $py @study colab stop -s bootstrap-demo
}
```

若要把 Notebook 的执行副本留在学习目录，先把原文件复制到那里，再将 `-f` 指向副本。需要从 CLI 读 Drive 时，在运行中的会话明确执行 `colab drivemount -s bootstrap-demo` 并检查授权范围。发行验收覆盖 Linux 端离线安装、CLI 参数、Notebook 结构和 CPU 计算。真实 WSL 发行版、浏览器登录、Google 后端与配额对应每台主机，未用用户账户提交计算。

## 拖动数据，再用 SQL 独立核对

`& $py @study data` 打开 18 行合成练习记录。`& $py @study data-file` 弹出 Windows 文件选择器，接受一个 UTF-8 CSV 或本地 Parquet。已挂载的 Drive 大文件可先在云端按分区筛选，只把本次要看的切片交给本地环境。

在 PyGWalker 的“可视化”页，把“学科”拖到“列”，“练习分钟”拖到“行”，需要时将度量聚合设为求和。将“时段”拖到“筛选器”，只保留“下午”。应看到代数 80、分析 75、概率 65 分钟。参看实测的[筛选器](../../stations/learning/proof/pygwalker-filter.png)与[图表](../../stations/learning/proof/pygwalker-chart.png)。需要保留时，在应用内保存图表配置，位置为 `D:\Personal\Study\PyGWalker`。同一文件路径和查询复用相同配置。

```powershell
& $py @study query
& $py @study query --sql "SELECT 学科, sum(练习分钟) AS 分钟 FROM data WHERE 时段 = '下午' GROUP BY 学科 ORDER BY 学科"
& $py @study data --sql "SELECT 学科, 时段, sum(练习分钟) AS 分钟 FROM data GROUP BY ALL"
```

第一条查询用正确总次数除以尝试总次数，三个学科分别是 29/44、35/44、33/45。第二条对应筛选后的图表。第三条将聚合结果交给 PyGWalker。自有文件的绝对路径放在 `query` 或 `data` 后面、`--sql` 前面。

- DuckDB 1.5.6 使用两个线程和 512 MB 的引擎内存目标。限制授予的文件路径，禁用自动加载和安装扩展，每次接受一条 `SELECT`。浏览前检查结果不超过十万行和 80 MiB，过大先做列选择、时间筛选和聚合。这些限制不能保证整个 Python 与浏览器的内存占用，避免运行不可信查询。
- PyGWalker 0.5.0.5 采用本机计算。服务只监听回环地址，应用仍启用临时认证口令。不要分享完整本地 URL。禁用云端与问答，并在进程中去掉上游离线模式仍加载的远端徽章、图片和地图样式，设置浏览器内容安全策略。关闭网页后，心跳超时会结束进程。

### 检查量化计算中的时间和成本

`& $py @study qlib` 首次从已校验的独立资源包离线装配 Qlib 0.9.7 和 JupyterLab。`& $py @study qlib lab` 将样例复制到 `D:\Personal\Study\Qlib\risk.ipynb` 并在回环地址打开 JupyterLab。已有同名文件会保留，执行前先检查内容。完成后在 JupyterLab 关闭内核并关闭服务器。

示例使用 18 个合成收盘价。信号在 t 日收盘可知，t+1 日收盘调仓，t+2 行记录该持仓的首段收益。调仓按仓位变化收取千分之一的模拟成本。最后 10 个日期留作样本外区间，成本率合计 0.008，单位净值终值 **1.050486**，Qlib 的复合净值最大回撤为 **−0.046999**，与独立累计积算法一致。样本过短，无从推断真实表现。后续需要完整回测时，沿用 [Qlib 官方工作流和回测](https://qlib.readthedocs.io/en/latest/component/strategy.html)与已授权的行情口径，事先固定样本外区间、复权、退市样本、滑点和交易约束。工作站不会自动调用私人金融 CLI、下载市场数据、执行用户项目或下单。

## 教材公式怎样进笔记

**单个公式优先留在本地。** 打开 Texo 后，等待模型加载。粘贴截图或选择图片。对 [examples.pdf](../../stations/ocr/examples/examples.pdf) 点“PDF 选页”，输入 2，按回车。沿矩阵四边留少量白边拖出一个框，再点“识别选区”。参照[拖框实测](../../stations/learning/proof/texo-pick-page.png)和[矩阵预览](../../stations/learning/proof/texo-pdf-matrix.png)。逐项检查上下标、负号、矩阵行列及积分限，必要时直接修改 LaTeX，在预览中复核。点“复制”后粘贴到 Obsidian 数学块中，或点“保存 .tex”选择位置。浏览器不支持系统保存选择器时，按浏览器的下载设置保存。

[Texo-web](https://github.com/alephpi/Texo-web/tree/4cff3bcff82846b31d7c1207d883e1b29d2b7db0) 保留原版浏览器识别、编辑与预览，增加 PDF.js 选页裁剪、本地加载、原文复制和保存。编码器与解码器合计约 80 MB，使用 CPU 上的 WebAssembly。选图和裁剪在浏览器处理。空闲 20 分钟后静态服务停止，如需重新载入，请再打开入口。

**处理文件。** 对一页仅有一个公式的文档，可用相同模型和无头 Edge。输出文件必须是新文件。复杂教材先在界面框选，避免把整页文字当作一道公式。

```powershell
& $py @study ocr "$samples\formula-1.png"
& $py @study ocr "$samples\formula-2.png"
& $py @study ocr "$samples\examples.pdf" --page 3 --out "$homeStudy\积分示例.tex"
```

| 真实输入 | 可核对的识别结果 |
| --- | --- |
| [分式](../../stations/ocr/examples/formula-1.png) | `\frac{x^{2}+1}{x-1}` |
| [矩阵](../../stations/ocr/examples/formula-2.png) 和 PDF 第 2 页选区 | 小括号与两行数组，第一行为 1、2，第二行为 3、4 |
| [积分](../../stations/ocr/examples/formula-3.png) 和 PDF 第 3 页 | `\int_{0}^{1}x^{2}~dx={\frac{1}{3}}`，见[预览](../../stations/learning/proof/texo-integral.png) |

**试一页含正文与图表的 PDF。** 打开 [report.pdf](../../stations/learning/report.pdf)，在第二段只框出幂等式，结果为 `4^{4}=256`。向下滚动到 “Why the numbers differ”，[框住根号和分数](../../stations/learning/proof/texo-paper-selection.png)，[实际推理](../../stations/learning/proof/texo-paper-result.png) 得到 `\sqrt{\frac{n-1}{n}}`。这几处包含真实的行内文字干扰，裁剪时要排除左右标点。

在 Chromium 中打开打包后的 Texo，三张图片、矩阵页以及报告中的两个行内公式都核对了编辑框、剪贴板和实际下载文件，六次内容各自一致。模型可输出等价的数组环境。手写、过多留白、复杂版面和极端长宽比都可能产生错读。对长篇教材，在已有 [Marker](https://github.com/datalab-to/marker) 环境处理版式，选取有疑问的公式回到 Texo 单独核查。现有安装和模型原位保留。常用单公式流程已能在 CPU 完成，不再额外常驻 Paddle、Pix2Text 与 MinerU。

**保留现有 Marker 处理版式。** 使用你已有环境里的 `marker_single.exe` 和 `marker_gui.exe`，避免把依赖装进工作站的公式环境。先用现有版本的 `--help` 逐项核对参数，兼容上游当前 CLI 时，可在原生 PowerShell 中用以下命令试读 PDF 第 2 页。Marker 的 `--page_range` 从 0 计数，Texo 的可见页码和 `--page` 从 1 计数。

```powershell
$marker = Read-Host '现有 marker_single.exe 的绝对路径'
& $marker --help
& $marker "$samples\examples.pdf" --mode fast --page_range 1 --output_dir "$homeStudy\Marker样例"
```

上游 `marker_gui --port 8000` 提供版式、阅读顺序与导出内容的交互检查。缺少对应模型时可能需要联网下载，旧版本也可能没有 `--mode`，先查本机帮助。已有 Marker 未在此发行机上代为运行。选择纯文本模式会跳过图像中的公式。专门识别公式仍用上面的本地 Texo。

手写推导和示意图先保留原页、页码和指向关系。只有该页可交给所选多模态服务时，才发送必要裁片。要求分别给出逐行转写、箭头起止节点、图中标记与无法辨认的位置，另列可能解释。不要把模型补全的推导写成原话。

### 大量公式及云端备选

[Google Enterprise Document OCR](https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr) 的 v2 处理器支持 Math OCR，按 `math_formula` 返回 LaTeX 和位置。[公开默认美元价](https://cloud.google.com/products/document-ai/pricing)列出基本 OCR 首千页免费，之后至五百万页档每千页 1.50 美元，OCR 附加项另列每千页 6 美元。不能把基础免费档套到数学附加项。以提交时对应项目、地区、合同和实际账单为准。先在 [Cloud Billing](https://console.cloud.google.com/billing) 查看当前赠金余额、到期日、可抵用 SKU 和关联项目。Ultra、Colab CU 与 Cloud 账单各自核实。

下方预览只在内存构造请求，既不读取登录信息也不发出网络请求。

```powershell
& $py -I -X utf8 "$root\stations\ocr\document_ai.py" "$samples\examples.pdf" --page 2
```

确需云端时，在已启用 API 且允许计费的项目选择 US 或 EU 的 Enterprise Document OCR v2 处理器。给现有 Google Cloud CLI 的当前账号配置对应调用权限。上面的命令加上 `--project 项目ID --processor 处理器ID --location us --gcloud 已安装的gcloud.cmd绝对路径 --out 新结果文件.json --send` 才会提交。EU 的处理器改用 `eu`。**选页只限制处理范围，仍会上传整个文件**。有私密页面时应先另存获准发送的单页。此入口限制 15 MiB，一次一页，无自动重试。网络中断先查调用记录，避免重复计费。现有验证为本地请求构造与合成响应解析，未向收费服务提交文件。

## 编辑文档、PDF 和图表

[report.docx](../../stations/learning/report.docx) 可以直接用现有 Office 打开，正文、公式、表格可编辑，图表图片已嵌入。[report.pdf](../../stations/learning/report.pdf) 是经 OfficeCLI 渲染、Chromium 打印的一页 A4 副本，可在 PDF4QT 批注。已检查可选正文、表格、公式、嵌入图和 DOI 链接。需要多人协作时，自己决定哪些副本进入 [Docs](https://docs.google.com/)、[Sheets](https://sheets.google.com/) 或 [Slides](https://slides.google.com/)。可用下面的步骤重建并检查报告。

```powershell
$report = Join-Path $homeStudy '均值实验.docx'
if (Test-Path -LiteralPath $report) { throw '请先选择新文件名' }
& $py @study pandoc "$station\report.md" --resource-path $station -o $report
& $py @study officecli view $report text
& $py @study officecli validate $report
& $py @study pdftool info "$samples\examples.pdf"
& $py @study pdf4qt "$samples\examples.pdf"
```

- Pandoc 3.15 负责格式转换。OfficeCLI 1.0.169 读、改、校验 Office 文件。用 `officecli help docx` 先查当前元素语法。若宿主找不到裸命令，直接使用 `D:\Tools\packages\learning-33\officecli\officecli.exe`，可跳过上游首次安装段落。
- PDF4QT 1.7.2.0 可以直接打开三页样例，试在第 2 页加批注，另存到学习目录，再以 PdfTool 检查副本。编辑签署文件会影响签名，保留原件。
- [draw.io](https://app.diagrams.net/) 中选择设备文件，打开 `experiment.drawio`，移动一个节点，检查连接线一同移动，再另存副本。该文件由官方图形转换脚本生成，包含独立图元。在线转换、分享链接可能将图的内容交给外部服务，私密图优先用已经安装的桌面编辑器。
- [G2 交互图](../../stations/learning/figure/index.html)用随附的 AntV G2 5.4.9 在浏览器本地计算，见[五次抽取实测](../../stations/learning/proof/antv-g2.png)。论文图可用 `& "$packages\learning-33\data-env\Scripts\python.exe" -I "$station\plot.py" "$homeStudy\抽样分布新版.png"` 重绘，输出为新文件。

完整 OfficeCLI 原版方法共十项，路径为 `D:\Tools\packages\learning-33\methods\skills`。默认发现 `officecli-docx`、`officecli-pptx`、`officecli-xlsx`、`officecli-academic-paper`，另登记 [AntV G2 和 draw.io 原版方法](../../stations/learning/methods/SOURCES.md)。若宿主已装 draw.io 插件，跳过重复登记。`%USERPROFILE%\.gemini\config\skills.json` 的 `inherits` 引用 `D:\Tools\packages\learning-33\office-skills.json`，由它列出各原版目录。新会话用 `/skills` 检查实际发现。额外方法按需使用同一个 `professional.py link` 入口。

## 只在非生产环境练习运维

打开本地 `figure\index.html`，检查中文标题、唯一一级标题、摘要、键盘滑块和窄屏可读性。这个测试页面特意声明 `noindex,nofollow`。键盘从 4 调到 5 后，文字和图都要更新。已有 `seo-audit` 等原版方法可用于逐项复查。测试页无需公开收录。

- 在有权查看的项目用 `gh run list --limit 5` 查近期工作流，选一条执行 `gh run view 运行编号`。按实际仓库和分支排查构建、测试或发布。避免在认证日志里展示密钥。
- 对已有服务器别名，`ssh -G 别名` 可以打印客户端将采用的设置。先在自己的终端核对目标与身份，再考虑连接。只在已授权主机上使用其原有 1Panel 地址与云控制台。
- 在 [Search Console](https://search.google.com/search-console/) 选择已验证的站点属性，先看索引和页面问题。Analytics 另查授权。工作站没有部署网站、替换主页、修改 DNS 或接管服务器。

## 更新与复核

[发行清单](../../delivery/learning.json)固定了来源、版本、长度、摘要与逐个 wheel 的来源。GitHub 发行摘要用于完整性核对。Windows 数字签名验证另用于实际下载的 Obsidian 安装器。学习应用和环境在 `D:\Tools\packages\learning-33`，样例副本与自己保存的结果在 `D:\Personal\Study`。使用 Windows x64 的独立 Python 3.12，避免把依赖装进私人 3.13、讲义环境或其他项目。常规数据环境 59 个 wheel，Qlib 独立环境 187 个，WSL Colab CLI 71 个。后三者都无需现场从 PyPI 求解。

升级前保留输出与方法配置，核对新旧清单。在独立路径验证后再切换。更新 PyGWalker 时检查离线页面是否重新加载远端内容，检查拖拽、筛选、图表和 DuckDB 对账。更新 Texo 时重复三张图片和 PDF 的选页、拖框、复制与保存，见[构建说明](../../stations/ocr/BUILD.md)。[发行测试](https://github.com/SOMEBODYJUN/co-work-anl/blob/work/ai-workstation/.github/workflows/learning.yml)使用仓库发行文件，当前运行结果以该提交的 Actions 日志为准。Obsidian 原生窗口、私人库、在线授权和费用只能在实际使用环境中确认。
