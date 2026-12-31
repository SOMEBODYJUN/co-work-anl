# 接着做完一份讲义，查清一件商品

先打开 [method-example.docx](method-example.docx)。这是一页中文读书会讲义，能直接修改正文、表格和根号公式。想自己重算，下方的项目工作流会另存原始输出和一份可编辑的核对表。文末还有[国内商品调查](#国内商品调查)，演示怎样把官网标价与实际成交价分开。

以下两项需求均为**合成验收输入**。计算、文件转换、方法检索和公开资料核对由本轮施工代理实际执行。全程使用随包样例和公开材料，未接触私人笔记、登录账户、付费或下单。

## 我想复算，再交给 AI 整理

**在 HarnessKit 找到工作流。** 在设置里把工作站安装根目录加入项目，默认是 `D:\AIOS\PersonalProxy`。进入「应用与扩展」，选这个项目或全部项目，代理选 Antigravity 或全部，选「工作流」并搜索 [bootstrap_review.py](../../scripts/workflows/bootstrap_review.py)。展开后点「定位原文件」，用文本编辑器核对脚本，再复制显示的运行请求。索引本身不运行程序。

**用 AI 协作。** 在同一个受信任的工作站项目里，先核对宿主的 `/skills`。Skill Dock「当前任务」可以按「恢复中断的任务」「在执行中调整任务」「开展系统性调查」找原文。需要执行时，在 Antigravity App 或 CLI 发出以下[动态工作流](https://antigravity.google/docs/dynamic-workflows/)请求。按宿主显示核对实际脚本、账户、权限和用量。

```text
/run-workflow Run "scripts/workflows/bootstrap_review.py"
```

随后可以说「只用这次运行的结果，核对作者原文和课堂算例。把我刚才撤回的推论留在原笔记，别写成讲义结论」。要用另一个样例目录，可在工作流请求中指定参数 `case` 为「第二组」。

**只用本机也能复算。** 在原生 Windows PowerShell 中执行。装配记录提供工作站根目录和独立解释器。第一段只计算，看到结果后可以关闭窗口。

```powershell
$p = (Get-Content -Raw -Encoding UTF8 -LiteralPath "$env:LOCALAPPDATA\PersonalProxy\install.json" | ConvertFrom-Json).paths
$flow = Join-Path $p.Root 'scripts\workflows\bootstrap_review.py'
& $p.Python -I -B -X utf8 $flow --case 读书会 --compute-only
```

在新窗口执行第二段即可接续。直接从第二段开始也能一次完成。

```powershell
$p = (Get-Content -Raw -Encoding UTF8 -LiteralPath "$env:LOCALAPPDATA\PersonalProxy\install.json" | ConvertFrom-Json).paths
$flow = Join-Path $p.Root 'scripts\workflows\bootstrap_review.py'
& $p.Python -I -B -X utf8 $flow --case 读书会
if ($LASTEXITCODE -ne 0) { throw '请先核对上一条错误，保留已有结果' }
$folder = Join-Path $p.Personal 'Study\Bootstrap-读书会'
$doc = Join-Path $folder '复算表.docx'
& $p.OfficeCli validate $doc
if ($LASTEXITCODE -eq 0) { Invoke-Item -LiteralPath $doc }
```

默认位置为 `D:\Personal\Study\Bootstrap-读书会`。其中 `cpu.json` 记录脚本摘要、Python 版本、标准输出和输出摘要。接续时重新比对 Notebook 的代码、脚本、版本和已保存数字。已有同名 Word 文档会保留，程序不会自动认定其内容仍然正确。若改过数据或需要独立副本，换一个样例名，如 `--case 第二组`。这个工作流只处理随包四数算例，不扫描其他目录。程序使用本机 CPU 和 Pandoc，直接运行无需模型、云端计算或网络。

## 改口之后，讲义实际变了什么

原始材料是[口述原件](../../stations/learning/vault/口述原件.md)和[整理后的笔记](../../stations/learning/vault/均值的不确定性.md)。原件保留「标淮差」和「等下，不」这处撤回。笔记把口述者的猜想、作者方法和待判断的问题分开，讲义只报告给定样本时的波动。

**第一次委托**

> 下周读书会我想给同学留一页能继续改的中文讲义。把四个数字 2、3、6、9 那个 Bootstrap 均直例子理清楚，用公开论文核实为什么可以这么抽。别只解释概念，跑一遍学习目录里的脚本，讲清楚 256 是怎么来的，核对 Notebook 和命令行是不是用同一段代码。顺便给枚举、直接代公式和随机模拟按耗时排个名，用一张表解释该选哪个。CPU。别贴图。小数六位。表和根号公式都要能在 Word 里改。固定随机种子，标清什么是论文里的方法，什么是课堂自己举的例子，最后留个别人能按原文件重做的办法。

**中断后收到的修正**

> 不。取消耗时排名，只要实验可复现性。那张表改成核对结果的表，保留原来的一页和其他要求。

| 实际节点 | 接续时能核对的事实 | 对交付的影响 |
| --- | --- | --- |
| 计算完成，尚未计时和导出 | 保存了原话、脚本输出、旧提纲、文件摘要和下一步，用 Ctrl+C 结束该终端进程 | 保存的只是完成过的步骤，无待处理的外部提交 |
| 重新打开任务 | 仓库提交已变化，五份相关材料和三份已存结果的摘要仍一致，目标文档尚不存在 | 沿用原计算，保留旁人的工程改动 |
| 应用后续修正 | 运行上游 `mid-run-steering/scripts/replan.py`，代码核对和计算结果得到 `reuse`，旧提纲得到 `invalidate`，计时表和依赖它的导出得到 `stop` | 没有启动计时，改用四行标准误核对表。脚本只给出判断，实际停用旧步骤由执行者完成 |
| 检查交付 | 讲义中有一张 5 行 3 列的 Word 表格、两个原生数学对象、零张图片。检查了 DOI 链接、正文和表内数值 | 「均直」已改为「均值」，标准误保留六位小数，讲义中没有耗时、排名或工具优劣结论 |

接续方法见上游[交接步骤](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/0129d834c3f03effb7567ab54560ab67c5aa4048/skills/runtime-continuity/SKILL.md)、[重启核对方法](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/0129d834c3f03effb7567ab54560ab67c5aa4048/skills/runtime-continuity/references/restart-drills.md)和[改口时的依赖关系说明](https://github.com/muratcankoylan/Agent-Skills-for-Context-Engineering/blob/0129d834c3f03effb7567ab54560ab67c5aa4048/skills/mid-run-steering/references/steering.md)。在本机可把下面这份实际输入保存为 UTF-8 无 BOM 的 `snapshot.json`，再从该文件所在目录复查上游的判断。这里把排名要求标为已改变，整项委托仍在继续。

```json
{
  "revision": "r2", "cancelled": false,
  "inputs": {"example": "same", "cpu": "same", "ranking": "changed", "editable": "same"},
  "work": {
    "code_check": {"state": "done", "needs": ["example"]},
    "cpu_result": {"state": "done", "needs": ["code_check", "cpu"]},
    "rank_outline": {"state": "done", "needs": ["ranking"]},
    "timing_table": {"state": "pending", "needs": ["rank_outline", "cpu_result"]},
    "old_docx": {"state": "pending", "needs": ["timing_table", "editable"]}
  }
}
```

```powershell
$planner = Join-Path $p.Skills 'upstream\context-engineering\skills\mid-run-steering\scripts\replan.py'
& $p.Python -I -B -X utf8 $planner (Join-Path $PWD 'snapshot.json')
```

## 论文到底支持什么

[Efron 的论文](https://doi.org/10.1214/aos/1176344552)发表在 1979 年的 *The Annals of Statistics* 第 7 卷第 1 期，第 1–26 页。查看[原文影印件第 3 页](https://blogs.helsinki.fi/bk-club/files/2012/05/Efron_Bootstrap_AS1979.pdf#page=4)第 2 节、式 (2.4)–(2.5)。固定观测构成的经验分布后，独立有放回地抽取与原样本等量的观测，再计算所关心的统计量。期刊记录和影印件对应同一篇论文。

**课堂复算。** [脚本](../../stations/learning/bootstrap_mean.py)与 [Notebook](../../stations/learning/bootstrap_mean.ipynb) 的唯一代码单元逐字一致。合成数据为 2、3、6、9，平均数为 5。等概率、有放回地独立抽四次，共有 $4^4=256$ 个等可能的有序序列。按离均差平方和 30 算，重抽均值的条件标准误为 $\sqrt{30/(4\times4)}$。

| 核对项 | 标准误 | 怎样判断结果 |
| --- | ---: | --- |
| 解析式 | 1.369306 | 给定四个观测的条件值 |
| 穷举全部序列 | 1.369306 | 与解析值的未舍入绝对差小于 $10^{-12}$ |
| 随机模拟 | 1.368747 | Python 3.12.16，`Random(741).choices`，50,000 次，绝对差低于脚本设定的 0.03 |
| 常用样本标准误估计 | 1.581139 | 原样本方差分母取 3。增加模拟次数无法消除分母差异 |

这些数字来自本次计算。观测能否代表总体、逐次独立抽取是否适合有时间依赖的数据，仍需要另查原始数据的采集过程。

## 没有指定工具，怎样找到能用的办法

需求里只说「在 Word 里改」。先查本机原版 `officecli-docx`、`officecli help docx` 和 `pandoc --list-output-formats`，确认有表格、公式和 DOCX 输出。剩下的问题是能否从带公式的原稿直接转出可编辑的根号和分数。

[Find Skills](https://github.com/vercel-labs/skills/blob/d39719a60cc463f507bec94c362b15b2bdd08a4e/skills/find-skills/SKILL.md) 和 [skills.sh](https://skills.sh/) 用于查缺口。这次用随包 CLI 1.13.1 在线检索 `pandoc`，返回了 `mengbo/mengbo-skills@pandoc-docx` 等候选。只传公开关键词，未安装或执行检索结果。按第一节取得 `$p` 后，可用下方命令复查，候选和排序会变化。

```powershell
& $p.Node $p.SkillsCli find pandoc --no-config --no-telemetry
```

最终选择随包 **Pandoc 3.15** 转换，**OfficeCLI 1.0.169** 编辑、读回和校验。[Pandoc 手册](https://pandoc.org/MANUAL.html#extension-tex_math_dollars)说明 DOCX 数学式采用 OMML。核对[该版源码](https://github.com/jgm/pandoc/blob/b9c90f7a582ebfc4ae4b5b8a9bd10c6e1ed92ab9/src/Text/Pandoc/Writers/Docx/OpenXML.hs#L1066-L1079)还能看到转换失败有回退分支。所以检查了生成文件中的根号、分数、表格数字和回读公式。首次预览的参考文献落到第二页，精简文字后用 LibreOffice 渲染为一页 A4。Word 本机字体不同可能影响分页。

## 国内商品调查

**合成问题**　中国大陆官网标价不超过 150 元的 Apple 60W USB-C 充电线（1 米），能否既给兼容设备充电又把视频直接送到 USB-C 显示器？

**若必须一线兼顾显示，排除这款。** 先用商品检索核对品牌、功率、长度和销售地区，再按 [Comprehensive Search](https://github.com/ziyue085/comprehensive-search/blob/043f88b4e037863551674e38c850877d065ff1ae/SKILL.md) 的方法追查接口能力限制。购物检索也返回了美国市场 `MW493AM/A` 和另一款 240W 两米线，都不用于核算大陆价格。

| 查什么 | 可核对的公开证据 | 结论和边界 |
| --- | --- | --- |
| 国内型号和入口 | [Apple 中国大陆直营页，MW493FE/A](https://www.apple.com.cn/shop/product/mw493fe/a) | 本轮看到标价人民币 149 元及「添加到购物袋」入口。1 米，双 USB-C，充电上限 60W，电源适配器另购 |
| USB-C 能不能传视频 | [Apple 支持页的充电线对比](https://support.apple.com/zh-cn/118204) | 这类充电线的数据传输最高为 480 Mbps，支持 USB 2，不支持视频输出。接口形状和充电瓦数不足以判断显示能力 |
| 是否值得下单 | 商品页和技术说明都来自 Apple，分别支持销售规格和技术限制 | 未查所在地库存、账户优惠和运费，结算价未知。没有独立实测，也没有加购或下单 |

只需充电和普通同步时，重新打开直营页确认型号、标价与设备功率要求。若需要显示，先查看电脑端口和显示器说明书是否支持相同的视频协议，再核明确标注该协议的线材。公开资料已足以排除本款的视频用途。价格调查限指定直营渠道，未判断全网最低价。

## 设计工具与使用边界

对已有面板，默认用 [Impeccable 4.13.22](https://github.com/pbakaus/impeccable/tree/98b3a9d307d5e2477bac5fba66b557c8728bf3ad) 的操作界面原则和 `critique`、`audit`，结合实际尺寸、原文预览和选择过程复核。另取得两个上游完整版本进行对照，未默认装入工作站。

- [UI UX Pro Max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/c5bf3c9af7498dd38ffc0cf74b3c244208d42ea6) 适合按细节查规则。实跑 `scripts/search.py "dragging movements" --domain ux -n 1` 命中拖动替代操作，提示应能用单击和键盘完成。Skill Dock 可勾选多个方法、看原文、复制命令。在本机可以尝试用 Tab 移至复选框，以空格选择，再用键盘触发复制。没有把必须拖动当作验收条件。
- [Google Stitch Skills](https://github.com/google-labs-code/stitch-skills/tree/5f0a59a4b58fd4e1eac60b95447bfb8005412902) 适合生成新屏幕、做变体和管理 Stitch 项目。生成和上传涉及远端 MCP、账户及资料授权。本次保留现有原生界面，未发起远端设计、传送源码或验证账户额度。

**验证环境。** 施工代理从发行包装配到隔离目录，按作者方法执行并实跑 Linux 版工具。把 Pandoc 路径临时设为不可用后，导出中断，修复路径再运行，原计算文件未重写，正文和公式与正常导出一致。修改已存数字后，工作流拒绝复用。另核对已有文档不会被覆盖。上述操作没有代替本人的 Windows、HarnessKit 窗口和 Antigravity 登录会话。安装后可以依本页第一节，在实际项目核对工作流的发现、批准和执行。上游版本见[专业方法清单](../../delivery/professional.json)与[学习工具清单](../../delivery/learning.json)。
