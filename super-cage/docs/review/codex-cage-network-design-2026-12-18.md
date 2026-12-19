# GPT/Codex Cage 网络与沙盒整合设计草案

这份草案只讨论代理、IP、账号锁、凭据和宿客边界。它把当前账本中的 N 与 B 条目归到共享状态原语，避免逐条修复产生新的旁路。没有修改产品代码，也没有运行测试。

## 目标不变量

1. 任何 GPT/Codex 外连都必须有一个可核对的 `connection_id`、`environment_id`、`account_epoch` 和 `network_generation`。
2. 目标地址、DNS、代理重定向和浏览器 packet 都使用同一份保留地址与地址族策略。
3. 账户锁定或手动暂停先使旧代次失效，再撤销 gate、连接、listener、queue、proof 和进程。旧代次的迟到回执只能变成 `unknown`，不能重新打开网络或写入账号状态。
4. 只有持久化成功后，内存中的 roster、launch manifest、proxy state、tailnet keys 和文件交付状态才切换到新版本。
5. 用户看到的成功必须表示外部副作用已确认。停止、取消、上传、归档和交付未确认时显示 `unknown`，给出可恢复动作。

## 共享状态模型

| 状态 | 说明 | 允许的副作用 |
| --- | --- | --- |
| `desired_closed` | 用户暂停、账户锁或环境停止已提交 | 不允许新连接，只能撤销旧资源 |
| `opening` | 新代次正在建立 gate、代理和客机通道 | 目标检查、租约建立和健康探针 |
| `open` | gate、代理、客机和出口观察均匹配当前代次 | 允许 GPT/Codex 请求 |
| `draining` | 代次失效，等待连接和进程退出 | 只允许回收和记录结果 |
| `unknown` | 回执丢失、连接断开或持久化未确认 | 禁止重试副作用，提供核对或人工恢复 |
| `failed` | 已确认未完成 | 可在新 request ID 下重试 |

每个副作用都携带 `{request_id, connection_id, environment_id, account_epoch, network_generation}`。服务端在开始和提交时检查这些字段。代次不匹配只能返回 `stale_generation`，不能复用旧请求的结果。

## 代理和目标地址

`netguard` 应成为 host bootstrap、guest Egress、订阅下载、HTTP CONNECT、SOCKS、浏览器 packet 和 DNS redirect 的唯一目标检查入口。它需要同时处理数值地址、域名解析结果、重定向链和代理握手目标，并拒绝 loopback、link-local、RFC1918、CGNAT、benchmark、文档网段、Class-E、IPv6 未允许地址族和任何未声明的本地端口。代理订阅的每次 redirect 都重新执行检查，不能只检查初始 URL。

手动代理刷新只更新配置和节点，不改变用户的暂停意图。只有用户明确恢复、切换代理并成功完成新的 gate lease，才允许 `desired_closed` 变为 `opening`。安全 monitor 的 renew 末端必须再次检查暂停、账户 epoch 和 network generation。

Windows browser packet 模式不能把 `--no-proxy-server` 当成隔离证明。relay 写包失败、Wintun ring 分配失败、DNS/ACK 丢包、adapter 重连失败或 gate lease 失效时，relay 必须报告失败，关闭 gate，清理旧 adapter、地址和路由，并让浏览器长连接进入 `unknown` 后重建。普通终端、Git、npm、pip、gh 和语言服务的环境使用 allowlist，不能复制 relay 的完整环境。大小写代理变量、ALL_PROXY、NO_PROXY、PAC、WinHTTP 和凭据变量都要明确清理或转换为 Cage 代理配置。

## 账户锁和远程访问

账户锁开始时先递增 `account_epoch` 并写入 `desired_closed`。随后按依赖顺序撤销代理作业、tailnet listener、HTTP proxy、浏览器 vault、native proof、mobile queue、terminal lease 和 guest process tree。已有连接必须收到截止信号，新的请求在入口和提交点都拒绝旧 epoch。锁操作只有在资源 drain 完成或被记录为 `unknown` 后才返回。

尾网 key、listener、HTTP proxy 和持久配置使用同一事务。add/remove key 失败时恢复内存，logout 持久化失败时保留旧可核对状态或回滚连接，不能出现内存已登出而旧连接仍可用。重新解锁时创建新 epoch，所有默认登录探针、额度、identity 和 browser vault cache 以 epoch 为缓存键。

## 宿客文件与剪贴板

共享文件目录只对受控 UID 或专用组可读。Debian clipboard import 不应使用 `0755/0644` 的 world-readable 临时目录，Windows attachment/source manifest 需要 TTL、owner lease、SHA-256 和孤儿扫描。finish、deliver、cancel、ack 之间使用文件 lease。消费端已经收到后，取消不能删除唯一副本。回执丢失时保留可核对 source，不能重复交付或误报成功。

## 持久化与恢复

所有状态文件使用临时文件、`fsync`、原子 rename 和保留上一份备份。manifest、roster、launch.json、tailnet keys、proxy state 和 session metadata 需要版本号与 generation。恢复先校验 generation、owner、文件 hash 和运行进程，再决定是否继续。运行中终端、浏览器标签、代理作业和 tailnet listener 不能因为旧 `running` 字段而自动复活。

## 集成顺序

1. 先落地 context、epoch、generation 和结果状态定义，保留兼容读取。
2. 统一 netguard 与 gate desired state，并接入订阅、代理刷新、浏览器 packet 和 Windows relay。
3. 接入 account lock drain 和进程树清理，再接入 tailnet、native proof 和移动请求。
4. 把文件、剪贴板和 session metadata 切到 lease、atomic persistence 与 unknown 结果。
5. 最后接 UI。UI 只消费服务端状态和 capability matrix，避免单独猜测可用性。

## 独立反方检查

反方组需要在设计不变的情况下注入代理切换、暂停与 renew 并发、账户锁等待锁、DNS/IPv4/IPv6/UDP、CONNECT 重定向、Wintun 发送失败、Windows 睡眠唤醒、tailnet logout 写盘失败、旧 browser SSE、终端断线、文件取消和重启恢复。每个场景应证明四件事，旧代次不能产生新副作用，gate 不会意外打开，文件和凭据不会跨账号可见，用户看到的结果与外部事实一致。
