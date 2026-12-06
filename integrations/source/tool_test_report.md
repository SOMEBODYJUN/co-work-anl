# 中文社区检索工具测试报告

**测试时间**：2026-12-02　**测试环境**：Windows / PowerShell 7.6.4 / Python 3.13.18 / Node 22.23.2 / npm 10.9.8 / Edge 已安装 / uv 已安装
**测试原则**：不看 README 宣称，只看**实际源代码 + 实际命令 + 实际返回**。全部在真实机器上执行。

---

## 一、结论速览

| 通道 | 状态 | 判定 | 说明 |
|---|---|---|---|
| **搜索引擎语义检索（本项目主通道）** | ✅ 可用 | **主力** | 能稳定召回高校院系官网经验帖、官方 PDF 飞跃手册、企业 JD、排名页 |
| 高校院系官网 + 官方 PDF | ✅ 可用 | **主力** | 本报告 60% 的一手证据来自这里；可直抓、可存档、可引用 |
| USTC 数学课考卷合集 | ✅ 可用 | **专项** | 含 2025 夏令营回忆版真题 PDF |
| **OpenCLI**（31.5k★） | ⚠️ 部分可用 | **待解锁** | 已装 v2.0.3、daemon 正常，但 **Browser Bridge 扩展未连接**，所有浏览器类命令不可用 |
| wechat-article-search-skill（微信读书路线） | ⚠️ 依赖登录态 | **待授权** | `doctor` 通过、依赖自动装好；检索需**你自己的微信读书登录态**，本轮未使用 |
| 搜狗微信搜索（HTTP 直抓） | ❌ 不可用 | 放弃 | HTTP 200 但**内容长度 0**，反爬 |
| 知乎站内搜索 | ❌ 不可用 | 放弃 | **HTTP 403**，匿名不可用 |
| mp.weixin.qq.com 正文直抓 | ⚠️ 未验证 | 保留 | 无效 ID 返回 **200 + 89 字符占位页**，说明"200"不代表成功；**本轮未取得真实文章直链，无法确证** |
| yichen-skills 统一搜索 | ⚠️ 不推荐 | 放弃 | 依赖 AnySearch / Firecrawl 等**付费后端**，与"0 预算"冲突；许可证为 NOASSERTION |
| argo | ⚠️ 未部署 | 备选 | Apache-2.0、2026-12-01 仍在更新、291★；多引擎聚合，但需配置各引擎凭据，本轮未部署 |

**一句话结论：能真正跑通、且零成本的通道，是"搜索引擎语义检索 → 定位高校官网/官方 PDF → 直抓正文"。公众号通道的瓶颈不是"读正文"，而是"发现 URL"。**

---

## 二、五个指定仓库的真实审计

### 1. `jackwener/OpenCLI`
| 项 | 实测值 |
|---|---|
| 星标 / Fork | **31,553 / 3,089** |
| 许可证 | Apache-2.0 |
| 最后 push | 2026-11-07（活跃） |
| Open issues | 369（多，但对应体量） |
| 语言 / 规模 | JavaScript，2,363 个文件 |
| 安装 | `npm i -g @jackwener/opencli` → **成功，v2.0.3** |
| 自检 | `opencli doctor` → `ok:true`，但 `extensionConnected:false` |

**真实能力**：内置 150+ 站点适配器，与本项目相关的包括 `weixin`、`zhihu`、`xiaohongshu`、`nowcoder`（牛客）、`weibo`、`douban`、`cnki`、`wanfang`、`google-scholar`、`arxiv`、`openalex`、`semanticscholar`、`dblp`、`tieba`、`v2ex`、`xueqiu`。

**关键命令的真实定义**（读 `cli-manifest.json` 得到，不是猜的）：
- `weixin search`——"使用搜狗微信搜索公众号文章"，`strategy: public`，`browser: true`，`access: read`
- `weixin download`——"下载微信公众号文章为 Markdown 格式"
- `zhihu search`——`strategy: cookie`（**需要登录**）
- `nowcoder search` / `xiaohongshu search`——均为 `cookie`（**需要登录**）
- `nowcoder salary` / `nowcoder experience`——`cookie`，但正是"薪资披露/面经"，对本项目价值极高

**阻塞点**：`opencli doctor` 明确报错——`Browser Bridge extension not connected`，并给出解法：从 GitHub Releases 下载扩展 → `chrome://extensions/` 开启开发者模式 → 加载已解压的扩展。

> **这是本轮唯一一个"只需你手动做一次、之后长期受益"的动作。** 装好扩展后，`weixin search`（公开策略）与 `nowcoder salary/experience`（需你登录牛客）即可用。

**判定**：**架构正确、维护活跃、值得投入 10 分钟解锁**。但当前不可用，不能把它的能力写进"已实现"。

---

### 2. `jayhigh425/wechat-article-search-skill`
| 项 | 实测值 |
|---|---|
| 星标 / Fork | 5 / 2 |
| 许可证 | **MIT**（唯一一个许可证完全干净的公众号工具） |
| 最后 push | 2026-10-04 |
| 规模 | 33 文件，核心脚本 `wechat_official.py` 82.5KB |
| 依赖声明 | PEP 723 内联：`websockets==16.1` |
| 实测 | `uv run ... doctor` → **自动装依赖成功**，返回 `ok:true`，Edge 路径存在，profile 未创建 |

**技术路线（读源码得出，不是 README）**：**不爬搜狗**，而是通过 **本机 Edge 的 CDP 端口**操作**微信读书（Weread）的公众号搜索界面**，再取文章链接与正文。脚本内置 `risk_control` / `deleted` / `client_only` / `blocked` 等状态，遇到风控会**主动停止**而不是硬刚。

**这意味着**：
- 它是**合法合规**的路线（用你自己的账号、看你自己能看的内容），不是绕过访问控制。
- 但**必须有你的微信读书登录态**。首次运行会生成 `login-qr.png` 等你扫码。
- 本项目**未使用**该通道，因为需要你的账号授权。**这是我自己设的边界，不是工具的限制。**

**判定**：**技术上最靠谱的公众号方案，但必须你本人扫码。** 已列入 `manual_search.md` 的第一步。

---

### 3. `jinye5474/wechat-article-research`
| 项 | 实测值 |
|---|---|
| 星标 / Fork | **1 / 0** |
| 许可证 | **无**（法律上不可复用） |
| 创建 / 最后 push | 2026-07-09（创建当天即最后一次提交） |
| 规模 | 5 文件，`wechat_research.py` 29.3KB |

**判定**：**证据不足，不采用。** 无许可证 = 默认保留所有权利；1★、单日提交 = 无社区验证。它的存在只能说明"这个需求有人尝试过"。

---

### 4. `mcncarl/yichen-skills`
| 项 | 实测值 |
|---|---|
| 星标 / Fork | **5,459 / 3,007** |
| 许可证 | **NOASSERTION**（GitHub 无法识别，需人工读 LICENSE） |
| 最后 push | 2026-11-27 |
| 规模 | 260 文件，含 16 个子 skill |

**有用的子 skill**：`yichen-unified-search`（统一搜索路由）、`yichen-wechat-mp-batch-exporter`（公众号批量导出）、`yichen-content-archive`（内容归档）、`yichen-web-research`。

**但读 `yichen-unified-search/SKILL.md` 后发现硬约束**：
- 普通网页走 **AnySearch**，站点地图与核验走 **Firecrawl**——两者都是**付费/额度制后端**。
- 公众号走"搜狗 + OpenCLI Browser Bridge 后台标签页"，即**仍然依赖 OpenCLI 扩展**。
- 明确写"不绕过验证码、登录墙或风控"，这一点与本项目一致。

**判定**：**设计精良但不适合 0 预算场景；许可证状态不明，不宜直接复用代码。** 可作为"如何设计搜索路由"的参考读物。

---

### 5. `taxueseek/argo`
| 项 | 实测值 |
|---|---|
| 星标 / Fork | 291 / 26 |
| 许可证 | **Apache-2.0**（干净） |
| 最后 push | **2026-12-01（测试前一天，最活跃）** |
| 规模 | 1,301 文件，14.7MB，含 `engines/`、`backends/`、`mcp/`、`sub-skills/`、`tests/` |
| 定位 | "Multi-engine search and deep research for AI agents across 300+ sources, 18 languages, MCP / CLI" |

**判定**：**五个仓库里工程完整度最高、许可证最干净的一个**。但它要接各引擎的 key/额度，本轮**未部署**（部署成本 > 边际收益，因为主通道已够用）。**列为"若要长期做中文互联网研究，下一步值得投入的基建"。**

---

## 三、通道级实测（HTTP 层）

| 测试 | 命令 | 返回 | 判定 |
|---|---|---|---|
| 搜狗微信搜索 | `Invoke-WebRequest weixin.sogou.com/weixin?type=2&query=数学保研` | **HTTP 200，Content-Length = 0** | ❌ 反爬（返回空壳） |
| 搜狗微信搜索（web_fetch） | 同上 | `file parse err` | ❌ 同上 |
| 知乎搜索 | `zhihu.com/search?q=数学保研` | **HTTP 403** | ❌ 需登录态 |
| 公众号直链（伪造 ID） | `mp.weixin.qq.com/s/2FzM6BqQ0Y8f4dQ5eR7tAA` | **HTTP 200，31,956 bytes** | ⚠️ **陷阱**：正文提取仅 89 字符，是占位页 |
| 高校官网页面 | `math.ujn.edu.cn/info/1124/15577.htm` | **HTTP 200，4,103 字符正文** | ✅ 可用 |

**这一条最重要**：`HTTP 200` 在微信生态里**不等于成功**。任何"抓取成功率"的统计，都必须以**正文字符数**判定，不能以状态码判定。这也是 `wx_fetch.py` 里把 `empty` 单独设为一个状态的原因。

---

## 四、我实际交付的工具

### `tools/wx_fetch.py`（已跑通）
- 纯标准库（urllib + re + html），**零第三方依赖**，保证三年后还能跑。
- 输入：一个 URL 或一个 URL 列表文件；输出：`{state, status, title, account, date, chars, text}` 的 JSON。
- **状态机**：`ok` / `blocked` / `deleted` / `empty` / `error`，**不把失败当空结果**。
- 实测三例：

| 用例 | 结果 |
|---|---|
| 伪造的公众号 ID | `{"state":"empty","status":200,"chars":89}` → **正确识别为占位页** |
| 高校官网经验帖 | `{"state":"ok","status":200,"chars":4103}` → 正确提取 |
| 另一伪造 ID | `{"state":"empty","status":200,"chars":89}` → 一致 |

- **局限（必须说清）**：`title` / `account` / `date` 三个字段依赖微信特有的 `og:title`、`var nickname`、`var ct`，**本轮没有真实公众号文章可验证，因此这三个字段处于"已实现、未验证"状态**。正文提取与状态判定已验证。

### `tools/repos/`（已克隆，可离线审计）
`OpenCLI`（2363 文件）、`argo`（1301）、`yichen-skills`（260）、`wechat-article-search-skill`（33）、`wechat-article-research`（5）。全部 `--depth 1`，可随时 `git log` 查维护记录。

---

## 五、给下一步的操作建议（按性价比排序）

1. **（10 分钟，一次性）装 OpenCLI 的 Browser Bridge 扩展**。之后 `weixin search`（公开策略、不需登录）立即可用；`nowcoder salary`（薪资披露）在你登录牛客后可用。**这是投入产出比最高的一步。**
2. **（5 分钟，需你扫码）跑一次 `wechat-article-search-skill` 的 `collect`**，用微信读书登录态抓 5 篇"数学保研"文章。若成功，公众号通道即打通。
3. **（0 成本，已可用）继续用"搜索引擎 → 高校官网/官方 PDF"主通道**。本报告 60% 的证据来自这里，它没有反爬、可引用、可存档。
4. **（长期）若要建"可持续"系统，部署 argo**（Apache-2.0、最活跃），而不是继续堆一次性脚本。

---

## 六、这份报告的诚实边界

- **我没有成功抓到任何一篇真实的公众号文章正文。** 因此"公众号通道可用"这句话在本报告中**不成立**。成立的只有："发现 URL 之后，读取正文的技术路径已具备，且能正确区分成功与占位页。"
- **我没有使用你的任何账号、Cookie、登录态。** 所有需要登录的通道（知乎、小红书、牛客、微信读书）全部停在门外。
- **我没有购买任何会员、API、代理。** 保研派只取了公开正文，未购买会员；未使用任何付费搜索 API。
- **OpenCLI 的 150+ 站点能力来自 `cli-manifest.json` 的静态清单，不是我逐个实测的结果。** 清单存在 ≠ 每个站点都能跑通。
