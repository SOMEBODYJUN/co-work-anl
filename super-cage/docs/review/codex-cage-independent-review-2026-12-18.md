# GPT/Codex Cage 独立反方评判记录

日期：2026-12-18  
范围：GPT/Codex 工作流和共用 Cage 基础设施  
状态：修复前设计评判，未修改产品代码，未运行旧测试

这次评判检查了分类矩阵、网络/沙盒设计草案和统一修复架构。结论是：共享原语方向可以作为修复框架，但当前还不能把产品判定为两类问题已解决，也不能直接开始大规模逐条改动。进入产品修复前，下面的阻断条件必须写进实施计划和代码评审门槛。

## 反方阻断条件

1. 代次必须分层。`environment_generation`、`connection_generation`、`operation_generation` 和 `viewer_generation` 不能混成一个计数器；隐藏或切换 pane 不应自动撤销仍需继续的长上传和显示流，真正断线、连接重建、锁定和操作取消才撤销副作用。
2. 每类副作用必须有提交点、`unknown` 结果和恢复动作。浏览器导航、外部进程、代理连接、文件交付、归档和停止都不能用一个通用 rollback 假设“没有发生”；未知结果不能返回成功，也不能盲目重复副作用。
3. generation/lease 必须由服务端和 guest 共同签发、校验并绑定 `account_epoch`、`connection_id`、environment identity、target ID、owner token 和 request ID。前端字符串或单次 cookie 不能构成安全边界。
4. EgressPolicy 必须在最终 gate 或内核/packet 边界 fail-closed。DNS、IPv4、IPv6、UDP、WebRTC、CONNECT/SOCKS、重定向、loopback、tailnet、Windows Wintun、代理订阅和 host 控制面例外要有分别可审计的 allowlist；不能把 `--no-proxy-server`、环境变量清理或普通 `DialContext` 当成隔离证明。
5. pause、lock、revoke 和 monitor renew 必须共享同一 network/account generation。锁定后旧 job、tailnet listener、HTTP proxy、browser vault、native proof、终端输入和已有长连接都必须撤销或进入 drain/unknown，不能静默续租、重新开网或写入账号状态。
6. 跨窗口、跨 tab、重连和迟到回执必须使用 owner-scoped operation lease。旧窗口的 finish/cancel 不能取消新窗口的 chooser；两个 split pane 必须保留各自合法 target，不能用一个全局焦点锁代替目标归属。
7. 文件和剪贴板修复必须同时满足最小权限、内容身份、断线重试和有界回收。Debian 导入目录不能 world-readable；Windows 文件必须有 owner lease、SHA-256/版本 token、TTL、孤儿扫描和原子发布；TTL 不能删除仍被消费端读取的唯一副本。
8. Codex 身份状态必须保留 source（默认 `~/.codex` 或 roster）、`CODEX_HOME`、account ID、subject、project/session 归属、mobile pinned turn、guest launch manifest 和 quota cache，不能只按 email/subject 粗暴合并。锁定、换号、移除和解锁都要有 epoch 迁移和可恢复结果。
9. Windows/Debian 进程清理必须按 owner、启动 nonce、listener identity、进程组或 Job Object 绑定。viewer relay 的释放不能误杀浏览器本体，单进程 Kill 也不能留下可继续联网或写文件的子孙进程。
10. 跨 JSON/manifest、host/guest、Windows 注册状态和代理配置的更新需要 durable journal、版本和恢复顺序。`temp+rename` 只解决单文件替换，不等于多文件事务；任何中间失败都不能让 UI 同时显示新状态而实际运行旧状态。
11. 人体工学修复必须保留用户意图和上下文。切换中要锁定错误输入目标并显示明确状态；失败要回滚视觉 active 或提供返回/重试；modal、设置、账号菜单和登录弹窗要恢复触发按钮焦点；长传输完成后交付目标必须再次核对，不能让后台回执夺焦或把路径贴入错误终端。

## 必须提交给独立组的证据

| 评判面 | 最低证据 |
| --- | --- |
| 代理/IP/沙盒 | 外部抓包、DNS 记录、IPv4/IPv6/UDP/WFP 或 packet 观察、loopback/保留地址拒绝、proxy pause/lock/revoke、relay crash 和长连接截止；宿主控制面例外单独记录 |
| 账号与恢复 | roster、默认登录、CODEX_HOME、guest manifest、quota cache、mobile turn 在锁定/换号/重启后的状态和 epoch 记录 |
| 文件交付 | 双窗口 chooser、拖拽切 tab、断线重试、消费端已收到后的取消、磁盘满、同尺寸替换、ACL 和孤儿回收日志 |
| 人体工学 | Windows host + Debian guest 的连续流程：登录、Firefox/Chromium、语音、书籍/图片拖拽、Codex 终端、编辑器、停止/归档/恢复、睡眠/唤醒、多窗口和键盘焦点 |
| 静态回归 | changed-path map 证明所有副作用经过 context/lease、状态提交门、EgressPolicy、AccountManager、FocusManager、FileTransaction 或 CapabilityMatrix；新增直连 transport、无 generation 的回执、无 owner 的 Kill、world-readable chmod 都直接阻断 |

## 通过条件

独立组只有在以下条件同时满足时才签字进入产品修复：

- 分类矩阵覆盖每个 active ID，并为每条记录指定 `canonical_owner`、交叉标签、共享原语和目标环境。
- 修复设计明确 `desired intent`、`observed state`、提交点、`unknown` 和恢复动作，覆盖正常、迟到、重复、取消、断线、重启、锁定、暂停和两个窗口。
- 网络路径在最终边界有 fail-closed 证据，账户锁后没有旧 epoch 可写、可续租或可联网。
- Windows host、Debian guest、Windows guest 的能力声明来自同一 capability matrix，并随 connection/environment generation 失效。
- 反方组没有发现新的 N/U/B 问题；任何新增同类问题、未确认副作用被报告成功、或 UX 视觉状态与实际目标分裂，都会阻断修复合并。

当前评判结论：**有条件通过设计方向，尚未通过进入产品修复的实施门槛**。本轮只保存分类、架构和评判条件，未改产品代码。
