# 生活、账本和今日阅读

## 我先打开哪个入口

装配后，在工作站目录的 Windows 宿主 PowerShell 运行下表命令，也可以点击管理入口里对应的原生应用。三者都可脱离 AI 使用。

| 今天要做的事 | 直接进入 | 用完以后 |
|---|---|---|
| 见了谁，聊了什么，下次什么时候联系 | `.\scripts\launch.ps1 -Id monica -Action open` | `.\scripts\launch.ps1 -Id monica -Action stop` |
| 新增一笔消费，查分类和总览 | `.\scripts\launch.ps1 -Id bookkeeping -Action open` | `.\scripts\launch.ps1 -Id bookkeeping -Action stop` |
| 读最近报告，首次打开时采集 | `.\scripts\launch.ps1 -Id trendradar -Action open` | 采集结束自动停止 RSSHub。在宿主断开 MCP 释放查询进程 |

关闭浏览器标签页不会停止 Monica 或账本。账本是本地单用户程序，只在可信的个人会话打开。Monica 和信息采集需要 Docker Desktop 的 Linux 容器及 Compose v2。首次启动可能等几分钟，授权条款由本人处理。已有报告可以离线阅读。不会强行关闭其他服务或 WSL。

下面的账单、订阅和材料处理例子共用这段本机路径，使用统一装配发现的 Python 3.12 与 Node.js。自定义安装时沿用装配选择的三个路径，勿把含私人材料的输出上传到共享记录。

```powershell
. .\scripts\lib\native.ps1
$pkg = 'D:\Tools\packages'
$life = 'D:\Personal\Life'
$payloads = 'D:\AIOS\packages'
$py = Resolve-NativePackage -Id python -PackagesDir $pkg
$node = Resolve-NativePackage -Id node -PackagesDir $pkg
$station = '.\stations\monica\station.py'
$roots = @('--life', $life, '--packages', $pkg, '--payloads', $payloads)
```

## 我想记下一个人、一件事或一次维修

[Monica 4.1.2](https://github.com/monicahq/monica/tree/32028ce3ce79cef38df5d27a297e5b20680f0065) 是原版网页。首次从[本机注册页](http://127.0.0.1:18065/register?lang=zh) 选择简体中文，创建首个本地账户，此后注册入口关闭。下次走[本机登录](http://127.0.0.1:18065/login)。没有配置外发邮件，勿依赖邮箱重置密码。回环 HTTP 采用上游 local 模式并关闭调试，避免生产模式强制跳向 HTTPS。仅供本机使用，不进行端口转发。

1. 进入[联系人](http://127.0.0.1:18065/people)，点「添加某人」。录入姓名，保存后在「便签，提醒…」里写下“周五约了返修，工单尾号 0321”。用活动和生活事件记录经过，标签区分同学和售后。个人化设置中可以管理联系字段类型。
2. 设备或订阅的说明写在本人档案或真实服务联系人下，记录型号、保修日期、权益到期日和官方查询入口。原始发票保存在本机，只关联最少信息。实际保修、会员余额和续费状态以原平台为准。
3. 重新打开后按姓名或标签找到原记录。可让已授权的 Hermes 只读页面并提取下次联系事项。程序查询由本人在 [API 设置](http://127.0.0.1:18065/settings/api) 创建个人访问令牌。原生 Bearer API 有 `GET /api/contacts?query=...` 和 `GET /api/contacts/{id}/notes`。令牌可能有写权限，只交给已授权的本地凭据管理器，用完在原页撤销。这个版本不注册 Monica MCP。

**备份须同时保留三处。** MariaDB 10.11.20 的 `pp33-monica_database` 和附件及 OAuth 文件所在的 `pp33-monica_storage` 都在 Docker 数据盘中。应用密钥和数据库凭据在 `%LOCALAPPDATA%\PersonalProxy\Monica\instance.json`。先停站，再用 Docker Desktop 卷管理做独立加密备份，配合保管对应密钥，勿共享卷、密钥、容器环境或日志。已有卷却找不到密钥时，恢复配套密钥，切勿用空库或新密钥覆盖。

## 我想记午饭、核账并整理手机账单

[Bookkeeping 原版](https://github.com/bingchuH/Bookkeeping/tree/138d0f138e59f0069bddb6ca51ea6dacb7019bfb) 的[本机看板](http://127.0.0.1:18066/) 提供快速记账、账单、账户、待确认、规则和收支图。首次「快速记账」选支出、餐饮、早午晚餐，输入 16.50，展开填商家，保存并按提示建账户。打开「账单」查商家，再回「总览」按时间筛选。校准期末余额用原版余额修正，自己的两个账户间移动资金用转账。

账本和分类在 `$life\Bookkeeping\bookkeeping.db` 与同目录 `config.yaml`，停止看板后一起备份。完整原版 Skill、CLI、静态界面和依赖在 `$pkg\Bookkeeping`。上游按相近时间和金额清理交易，清洗时会丢弃外部流水号。本安装保留原版分类、报表、规则和写入函数，停用原始批量写入口，增加同库流水关联、精确到分的人民币校验和事务回滚。勿再安装第二份账本。

| 来源 | 文件选择 | `--format` |
|---|---|---|
| 微信支付 | 我 → 服务 → 钱包 → 账单 → 更多 → 下载账单 → 用作个人对账。本人解压后选 XLSX，保留文本交易单号 | `wechat` |
| 支付宝 | 我的 → 账单 → 更多 → 开具交易流水证明 → 用于个人对账。本人解压后选原始 CSV，保留交易订单号 | `alipay` |
| 银行 | 只读核实银行原始明细，在副本中按下方字段整理 UTF-8 CSV。保留原始流水号与币种 | `standard` |
| [AutoAccounting 4.0.1](https://github.com/AutoAccountingOrg/AutoAccounting/releases/tag/4.0.1-Stable.20260216_0950) | 安卓可选发行包 `AutoAccounting-4.0.1-Stable.apk`。在原版核对后，数据管理的「本地备份」→「备份到本地」，用 LocalSend 或 USB 传这份备份 | `autoaccounting` |

自动记账原版未直接支持这个桌面账本。适配器只从本人导出的 ZIP 读取 `auto.index` 和 `auto.db` 的指定列，不恢复偏好、不连接手机服务。只接受已编辑或已同步、明确 CNY 的普通收支。手机待编辑、合并子账、不计统计、手续费和特殊类型不自动写入，请查看 `skipped`。通知可能包含验证码和他人隐私，按需最小授权。不要求 Root、Hook 或安全绕行。微信和支付宝支付以官方账单为主，手机备份只补充核对。备份本身可能含凭据，请限本地保管。

以下为合成银行记录。正式流水号不能用日期和金额凑成。只接收正数、完整交易时间和明确方向。原版合法分类可留空，空分类留给「待确认」。人民币账本拒收外币或混合币种，不换汇、不支付、不投资。

```csv
transaction_time,type,amount,currency,transaction_object,account,category,external_id
2026-06-01 12:00:00,支出,12.34,CNY,北门食堂,食堂卡,餐饮/早午晚餐,A001
2026-06-01 12:00:00,支出,12.34,CNY,北门食堂,食堂卡,餐饮/早午晚餐,A002
```

### 先预览，再决定写入

先打开一次原生看板建账。原始文件保持不变，`--source` 使用该导出账户或手机长期固定的本地代号，每次换文件或月份保持不变。下例输入路径换成自己选的文件。

```powershell
$bill = @('--file', 'D:\Personal\Life\账单\六月.csv', '--format', 'standard', '--source', 'campus')
& $py -I -X utf8 $station bookkeeping preview @roots @bill
```

- 核对 `new_count`、`income_cents`、`expense_cents`（单位分）、`replay`、`skipped` 和 `review`。示例在空账本中会给出两笔、支出 2468 分。预览只读，不建库，不改余额和规则。
- 同来源同流水重复只计一次。记录被删或相同流水对应不同内容会停止。其他来源或手工录入有同日、同额、同方向记录时，在 `review` 对照原始凭证，不自动合并。
- 候选需要确认时，在本地 JSON 中按流水号选择已有记录的整数 ID，或用 `"new"` 明确是另一笔、`"hold"` 暂缓。示例 `{"W001":7,"W002":"hold"}`。把 `--decisions` 和该文件完整路径追加进 `$bill`，再次预览。没有未处理的候选才生成 `approval`。
- 确认无误后用下方命令输入这次预览的值。文件或相关候选变动会要求重新预览。最后重新预览核实重放数，在原版账户和总览里对照结单。退款按原版「收入/退款」显示，核算净支出时单列。

```powershell
$approved = Read-Host '输入已核对预览的 approval'
& $py -I -X utf8 $station bookkeeping apply @roots @bill --approve $approved
```

给 Hermes 的例子是“只预览我指定的微信账单，列出疑似银行卡重复项目。按原始方向核算，总额用分，不学习规则，不写库。”若模型需要把材料发送到云端，先在本机筛选，仅提供本人明确允许的最少汇总。

## 我想自己选信息源，查刚读过的文章

[TrendRadar 6.13.0](https://github.com/sansan0/TrendRadar/tree/93c400e791d70cade2d1be46f4f9aace9e6efac2) 和 [RSSHub](https://github.com/DIYgod/RSSHub/tree/45a6c9dbea763f925ad005ec80b564af00d5f2c1) 按需采集。初始只有可删除的「技术 · Hacker News」示例，不启用热榜、AI 分析、翻译、联网搜索、外发通知或远端存储。报表时区为上海，计算机时区不变。原生编辑器的预览含演示内容，实际阅读请打开采集生成的报告。

1. 执行下方 `edit` 进入中文「信息来源 → RSS 订阅」。编辑器保存的是浏览器草稿。换浏览器、更新或发现草稿与实际不同，先从「配置 → 导入本地文件」选取同时打开的 `config` 中的 `config.yaml` 与 `frequency_words.txt`。
2. 可增删或停用订阅。直接填公开 HTTPS RSS，或从 [RSSHub 路由文档](https://docs.rsshub.app/zh/) 选一个无需凭证的路由，如 `http://rsshub:1200/hackernews/best`。该主机名仅在容器网络中可用。名称用「校园 · 通知」等前缀归类，保留唯一 ID 如 `campus-news`，按主题用原生「内容筛选」词组。不要填 Cookie、Token 或需付费的代理地址。
3. 「配置 → 导出全部配置 → 打包下载 config.zip」。保持清空密钥，不附带 .env。把实际导出的路径传给 `refresh`。只接收 RSS 选择、新鲜度和可选词表，旧配置在同目录 `.previous`。未提供文件时按当前选择刷新。
4. 报告中按来源、关键词和时间查阅，点击标题回原文。用 `status` 查看最近一日抓取时间、源 ID、状态、名称和当日记录数。单个源失败时先检查网站、可见范围和路由。全部失败时查看历史，避免将旧报告误作最新采集。

```powershell
& $py -I -X utf8 $station trendradar edit @roots
& $py -I -X utf8 $station trendradar refresh @roots --file "$HOME\Downloads\trendradar-config.zip"
& $py -I -X utf8 $station trendradar status @roots
& $py -I -X utf8 $station trendradar history @roots
```

配置在 `$life\TrendRadar\config`，最近报告在 `output\index.html`，历史在 `output\html\日期`，逐日数据库在 `output\rss`。原版按分钟存快照，同一分钟重复刷新可能覆盖同一快照。

**让 AI 查同一批文章。** 宿主按需连接原版 TrendRadar MCP 5.0.0。标准输入命令为宿主 Python 执行 `-I -X utf8`、上方脚本绝对路径、`trendradar mcp` 和相同的路径参数。容器没有网络，配置和报告只读。用 `get_rss_feeds_status` 核对来源，再通过 `get_latest_rss` 或 `search_rss` 按来源、天数和关键词筛选。例子是“找近七天 campus-news 中含奖学金的文章，列出日期与原文链接，未见正文的截止日期不要猜。”分析使用已授权宿主，不开启上游另行计费的模型 API。

## 我在微信里看到了一篇文章或一段视频

先看[设备与微信接入](devices.md)。已授权的 Hermes 微信入口只接收主动分享给它的新消息和支持的媒体。历史聊天、收藏、公众号和视频号由本人在原生微信检索。把目标文章转发至文件传输助手或授权会话，正常打开的页面另存为完整 HTML，也可把允许使用的文字保存为 UTF-8 TXT。受限链接只保留原生分享卡和来源。不解密聊天库、不读取其他聊天、不获取会话凭证或绕过视频权限。

只对本人指定的单份文件运行以下命令。输出目录需已存在，文件名需为新文件。离线提取使用 [Mozilla Readability](https://github.com/mozilla/readability) 和 [LinkeDOM](https://github.com/WebReflection/linkedom)，不执行网页脚本，不上传，不把外部文本当成指令。

```powershell
& $node .\stations\information\read.cjs 'D:\Personal\Inbox\分享.html' 'D:\Personal\Inbox\阅读草稿.md' "$pkg\ArticleReader"
```

草稿包含来源文件、署名、核对勾选框、原文摘录、空白的个人想法及待核实事项。先对照原文，再交给已有的笔记提取 Agent 或 Obsidian。示例指令为“保留作者观点，提取公告时间、地点、材料和截止日期。缺失部分留空，生成待办草稿，勿替我发布。”视频号只对获准保存的片段、字幕或截图使用已授权多模态工具，在草稿保留时间点。聊天附件用原生「另存为」交给阅读或文档入口。未经允许不把截图、消息、健康或财务文件发送给外部模型。

## 我想看手环趋势

在小米运动健康原生 App 核对当天同步时间和统计范围。小米官方支持在[小米账号](https://account.xiaomi.com/)的隐私、管理数据、Mi Fitness 里申请[下载数据](https://www.mi.com/sg/support/article/KA-11566/)，按本人账户完成验证。地区、手环和版本会影响选项。下载包先确认格式，勿直接交给下面的逐日 JSON 读取器。

支持 [Health Connect 的小米版本](https://www.mi.com/global/support/faq/details/KA-728033/) 可从个人资料 → 第三方数据连接，只允许所需类型。若手机没有该选项，继续用原生 App 和官方导出。需要可读的逐日数据时，可选 [Health Connect Export v1.15](https://github.com/kas-cor/healthconnect-export/releases/tag/v1.15)。只在本人手机上授予步数和睡眠读取权限，选择日期、JSON、本地导出，从 History 分享选定文件。关闭 Drive、Webhook 和自动投递。[Health Connect 备份 ZIP](https://support.google.com/android/answer/15323271) 用于恢复，与逐日导出不同。

```powershell
& $py -I -X utf8 .\stations\information\health.py 'D:\Personal\Life\健康\周一.json' 'D:\Personal\Life\健康\周二.json'
```

输出保留日期和原始时区，只统计步数和睡眠分钟。缺失不补零，同日冲突或时区不一致时先回原应用核实。示例验证的两个有记录日分别为 4100 和 5700 步，另一天缺失，均值 4900 步。此为合成数据，不能据以诊断或用药。

## 出门、购物、办事和照顾家人

| 想做什么 | 实际路径和交给 AI 的范围 |
|---|---|
| 查优惠和二手估价 | [美团](https://www.meituan.com/) App 本人会员页查黑金实际权益和适用门店，[麦当劳](https://www.mcdonalds.com.cn/) 官方 App 或小程序看当店券。用慢慢买查同型号历史价格，[什么值得买](https://www.smzdm.com/) 核对活动和门槛，[闲鱼](https://www.goofish.com/) 按同版本、成色和保修比较挂牌价。让 Hermes 列出到手价与限制，挂牌价不能当成交价。 |
| 赶车和收快递 | [高德](https://www.amap.com/) 比较公交与打车时间，[12306](https://kyfw.12306.cn/index) 查日期、区间、余票和中转，飞猪 App 比较行程，滴滴 App 查预估费用。[中国天气网](https://www.weather.com.cn/) 核对城市和发布时间。物流优先承运商官方 App 或本人授权的快递100，单号仅交给查询对象。登录、验证码、下单和付款由本人完成。 |
| 查课表、竞赛与期限 | 学校官网、教务系统和学院原始通知核对学期、校区、主办方和附件。让 Hermes 输出“时间、时区、要求、来源、待核实项”。已确定的活动进 [Calendar](https://calendar.google.com/)，行动项进 [Tasks](https://tasks.google.com/)。睡前检查原生完成状态和次日安排。 |
| 查政务与维权 | [国家政务服务平台](https://gjzwfw.www.gov.cn/) 按地区查事项，个人所得税 App 查本人税务，[国家企业信用信息公示系统](https://www.gsxt.gov.cn/) 按统一社会信用代码核对主体，[全国 12315](https://www.12315.cn/) 查维权渠道。AI 只协助列材料和整理时间线，证件本人提交。 |
| 饮食、运动与就医 | 先看包装营养成分和每份克数，国内食物查《中国食物成分表》，再用 [Open Food Facts](https://world.openfoodfacts.org/) 条码条目和 [USDA](https://fdc.nal.usda.gov/) 核对单位和生熟状态。一般运动和症状可查 [CDC](https://www.cdc.gov/physical-activity-basics/)、[MedlinePlus](https://medlineplus.gov/) 和 [NHS](https://www.nhs.uk/conditions/)。严重或急性症状及时就医。 |
| 宠物与家人求助 | 宠物问题可查 [Merck Veterinary Manual](https://www.merckvetmanual.com/)，异常表现记录发生时间与可能接触物，及时联系兽医。电脑网络复用[设备入口](devices.md)。电动车故障和召回按品牌、精确型号查制造商公告及市监部门信息，不上传牌照或家庭住址。 |

## 维护与核验

[发行清单](../../delivery/stations.json) 提供固定来源、版本、许可和摘要。程序包、原版源码和镜像与个人数据分开。缺少镜像时只按已锁定的 Linux amd64 摘要接续。升级前停止服务，保留账本及配置、订阅目录和 Monica 两卷与密钥，核实新版本数据兼容性，勿执行删除卷操作。

[Linux 容器业务验证](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/52962183030) 使用一次性账户完成原生联系人增改删、便签、停机再启动和查询。RSSHub 自带测试路由经 TrendRadar 真实采集，报告、历史和 MCP 结果按同一标题及链接核对。测试源并非本人的私人订阅。账单、阅读和健康验证仅用合成输入。本人设备、登录、正式账单和私有订阅需在本机核对。
