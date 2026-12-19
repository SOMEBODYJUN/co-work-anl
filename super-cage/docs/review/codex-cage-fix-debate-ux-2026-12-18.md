# GPT/Codex Cage 人体工学修复方案辩论稿

日期：2026-12-18  
范围：Windows host + Debian guest 的 ChatGPT/Codex、Chromium、Firefox、终端、编辑器、文件交付和长时操作  
状态：方案辩论，不改产品代码，不跑旧测试

## 共同根因

当前 UX 缺陷不是按钮文案各自错误，而是同一类状态在多个地方重复猜测：工作台 active、后端 browser active、RemoteView 输入 target、登录 context、终端 lease、文件 chooser owner、job previous ID 和用户看到的成功提示没有一个共同操作上下文。迟到响应因此会覆盖新意图，隐藏 pane 会误撤销长任务，断线后 UI 又可能继续宣称成功。

## 主要方案争论

**焦点方案。** 全局单焦点锁实现快，但会破坏双窗格、后台长上传和 Firefox 登录回调。推荐按 environment、connection、operation、viewer 四层管理；切换流程为 `request → activating → active/rollback`，pane 隐藏只降低刷新，不撤销 connection/operation。split 保留两个合法 viewer owner，输入只发给当前 operation target。

**文件方案。** “切走就取消”会丢掉大书籍或图片上传；“一直交付”会把路径贴进变化后的 Codex 终端。推荐分离 transfer lease 和 delivery lease：传输可继续，finish/paste/drop 前重新检查 connection、tab、terminal、geometry 和 owner；目标失效时进入 `unknown`，保留源文件和返回原目标入口。

**错误方案。** 通用 rollback 会误把已导航、已写文件、已发网络包当成未发生。每类操作定义 commit point：activate 后端确认才提交 active；deliver/ack 后才提交文件；paste 在同一 WebSocket lease 下才提交；stop/archive 未确认只能是 `unknown`，禁止自动重复。

**登录方案。** 仅按 URL 识别会把普通导航当登录并落盘 OAuth state；只记录初始 tab 又会丢 popup 返回终端。推荐服务端签发 login context，popup 继承 context、terminal owner、connection generation 和过期时间，返回终端按 context 查找。

**快捷键方案。** 全局捕获 Ctrl+L/Ctrl+W/Ctrl+D 会截走 Debian shell 语义；完全交给终端又让浏览器快捷键失效。推荐 target-aware dispatch，先判 modal、browser chrome、terminal、editor 和 viewer；RemoteView 销毁时补发所有 keyUp。

**缓存方案。** pane 隐藏立即清缓存会丢回切状态，无界保留又会让数千会话/环境切换后内存增长。推荐 connection teardown 清理、活跃 owner 保护、有界 LRU 和 generation key。

## 共享边界和反方裁决

- `FocusManager` 只管理 target ownership 与视觉/输入一致性，不能决定 Egress、账号或文件权限。
- `FileTransaction` 管 transfer/delivery/ack，不因 pane 可见性强行取消后台传输。
- `CapabilityMatrix` 必须由后端按 connection/environment generation 提供，UI 不得猜测 Windows guest、Debian guest 或远程 Windows 能力。
- session 状态由 `AccountManager`/`SessionStateMachine` 提供，UX 只消费 confirmed/failed/unknown，不能把旧 transcript 当服务端事实。
- 代理暂停、锁定和网络代次由 `GateLifecycle`/`EgressPolicy` 负责，FocusManager 不能为了顺滑恢复旧连接。
- 不能用 pane unmount 撤销 connection；不能用 email/subject 代替 connection、environment、provider、CODEX_HOME、account ID 和 session owner；不能让新组件覆盖现有 activeRef、desktopFocusRevision、remote input context 和 key-release 护栏。

## 推荐实施顺序

先建立 OperationContext、分层 generation 和 IntentState，再接入 browser activate、login context、terminal input、file delivery 和 job status；随后接入 FocusManager 的 UI 状态与 capability 文案；最后清理 Map/Set、keepalive 和下载焦点。每批都必须覆盖正常、迟到、断线、双窗口、重启和 Windows 键盘路径。
