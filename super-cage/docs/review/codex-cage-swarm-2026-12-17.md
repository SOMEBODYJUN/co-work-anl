# Codex Cage swarm 审查汇总

日期：2026-12-17  
分支：`codex-sandbox`  
基线：`e3d9fc586a69e0111fbf2a63b7e229608c0d835e`

本记录只保存审查结果。六个 6.3 Astra 方向均按只读方式复核，没有修改产品代码，也没有重复运行已完成的测试。

## 结论状态

当前问题应按两类继续维护。

1. 用户体验、操作归属和数据完成状态
2. 网络、IP、代理和沙盒边界

当前发布状态仍是 `UNVERIFIED`。真实 Windows、Debian 客机、macOS、移动设备、外部网络观察器和完整安装版链路没有形成 E4/E5 证据。

## 一、用户体验、操作归属和数据完成状态

### 仍未关闭的高优先级问题

| 编号 | 残留问题 | 主要证据 | 关闭条件 |
| --- | --- | --- | --- |
| S-01 | 空白终端可能认领错误会话 | `internal/workbench/codex_sessions.py:382` | 只按 account、thread、project 三元组恢复，空白终端不得宣称已有会话 |
| S-03 | 旧会话的 fork 或 exec fork 可能落到当前账号 | `internal/cage/client_runtime.py:678`、`internal/cage/codex-account.py:938` | fork 保留原 account/subject，跨账号必须显式选择 |
| S-05 | 停止后旧孙进程仍可与下一轮并行 | `internal/cage/codex_sessions.py:180,1339,1352` | 释放下一轮前核对整个 PGID 和受管子孙进程 |
| S-08 | A 轮迟到的 Esc 可能写入 B 轮 | `internal/workbench/cli_channel.go:944,957,970`、`terminal_session.go:264,349` | 输入携带 turn、lease、generation，失效动作丢弃并返回未确认 |
| F-01 | 桌面应用收到附件后迟到取消仍可能删除副本 | `internal/cage/desktop-files.py:158` | 消费端已收到后保留副本，取消只影响未交付请求 |
| L-01 | 停止状态 503 或任务替换会误报或持续等待 | `ui/src/quit.js` | 按 task ID 查询，有界重试并展示最终状态 |
| L-02 | Windows updater、工作台 catalog 和随包文档来源不一致 | `desktop/windows/AppUpdater.cs:13`、`internal/appupdate/catalog/catalog.go:18` | 统一发布来源、版本、哈希、签名和安装渠道 |
| S-31 | 连续浏览器 reset 失败可能覆盖唯一恢复副本 | `internal/cage/browser-data-profile.mjs:65-66,91-134` | 当前结果与未恢复副本分开保存，只有成功或明确确认才解除保护 |

### 仍未关闭的中低优先级问题

| 范围 | 编号 | 现象 |
| --- | --- | --- |
| 会话与终端 | S-04、S-06、S-07、S-24、S-49 | 历史发现、创建回执、结束落盘、迟到打开和失败打开会改变错误焦点或产生重复终端 |
| 项目与资源 | S-25、S-27、S-28、S-30、S-35、S-36、S-38 | 迟到列表、共享链接、Skill 断链、模板替换、损坏记录和部分恢复会造成错误状态或不可恢复入口 |
| 下载与文件 | F-03、F-04、F-05、F-06、F-07、F-08、S-32、S-33、S-39、S-41、S-42、S-45、S-47 | 保存、清理、剪贴板、批量传输、上传、目录切换和宿主打开的阶段回执不完整 |
| 连续工作 | S-51、S-52、S-53、T-01、T-02 | 缓存刷新入口、终端焦点、同名项目标签和断线输入仍有问题 |
| 手机 | M-01、M-02、M-03、M-04 | 未确认发送、停止提示、草稿附件和迟到创建结果会冻结或覆盖用户当前页面 |
| 文案与小交互 | S-26、S-29、S-34、S-37、S-40、S-55、S-56、L-03、L-04、L-05、L-06 | 协议大小写、历史集合、兼容入口、缓存保存、macOS 恢复、筛选、迁移和提示语不一致 |

`PERSIST-TEMP-01` 仍保留为历史持久性问题。原子写失败后会留下 4096 字节临时文件，尚未完成现行清理逻辑的统一复核。

### 已标记为候选修复但仍需真实验收

`S-02`、`S-43`、`S-44`、`S-46`、`S-48`、`S-50`、`S-54`、`S-57`、`S-58`、`F-02`、`N-01`、`L-07` 已在当前审查记录中标注为代码候选修复。它们需要 Windows WebView2、真实 Debian 客机、外部编辑器、真实浏览器、官方 ChatGPT 登录、断网、重启和旧数据场景验收后才能关闭。

## 二、网络、IP、代理和沙盒边界

### 仍需定性或收口的网络策略

| 编号 | 残留边界 | 主要证据 | 当前判断 |
| --- | --- | --- | --- |
| NET-01 | 退役 T3/Magpie 等 external 模式使用宿主 `net.Dialer`，可绕过 Cage Egress | `internal/workbench/t3code_proxy.go:266-294,648-699` | Codex-only 默认路由已过滤。兼容代码仍需永久禁用或明确标记为隔离边界外 |
| NET-02 | 订阅和代理基础设施 DNS 经 hostproxy 与固定数值 DoH | `internal/managedproxy/fetch.go:21-75,105-110`、`store.go:303-304` | 这是主机控制面例外。严格无宿主 DNS/IP 暴露目标需要产品策略和外部观察证据 |
| NET-03 | 配置允许数值 IPv6 代理端点 | `internal/cage/config.go:68-86` | `net.ParseIP` 接受 IPv6。若目标是 IPv4-only，需要补充地址族策略 |
| NET-04 | Lima 保留迁移或外部配置中的额外 `portForwards` | `internal/vm/networkconfined.go:18-37`、`internal/vm/lima.go:270-275` | NetworkConfined 未覆盖端口转发残留，需要拒绝或显式白名单 |
| NET-05 | SSH agent/X11 关闭只在部分入口被强制 | `internal/vm/lima.go:740-742`、`internal/workbench/entry_config.go:804-806`、`runtime.go:98` | Workbench 主路径有关闭参数，直接 Lima.Shell、迁移配置和未来调用者仍需覆盖验证 |
| NET-06 | Incus 是共享内核降级边界 | `internal/tenant/incus_policy.go:98-109` | 没有逃逸证据，但不能与 QEMU/VZ 使用相同隔离强度表述 |

### 已有防护但缺真实边界证据

源代码中已看到代理绑定回环地址、`allow-lan=false`、IPv6/UDP 默认关闭、Egress 代次和租约检查、旧连接清理路径，以及 QEMU/VZ 网络限制。这些属于源码层结论。

仍需在真实 Windows 宿主和 Debian 客机中观察 IPv4、IPv6、UDP、DNS、长连接暂停、代理故障、租约失效、重启、显式恢复和旧连接截止时间。还要核对宿主下载、bootstrap DNS、Lima 自定义端口、SSH agent/X11、进程树、Unix socket 和监听地址。

### 宿客边界的待验项目

- 文件共享需要覆盖 symlink race、跨挂载、权限、大小、取消、重试和迟到释放。
- 剪贴板和附件需要覆盖文本、图片、文件、断线恢复和消费端已收到后的取消。
- 账户锁需要覆盖 browser、file、proxy、terminal、native queue、claim、result 全部入口。
- vsock 失败后的 exec 降级需要验证 guest 身份、命令白名单、网络门禁和退出清理。
- 启动、崩溃、停止、重启后要采集宿主和客机进程树、监听端口、SSH 环境与转发清单。
- Incus 需要单独做 capability、mount、device、proc/sys、unshare 和 cgroup 边界验收。

## 台账完整性

当前审查文档明确延续到 `S-58`，但 `S-09`～`S-23` 的原始独立条目没有在现行文档中完整恢复。`S-09` 和 `S-23` 只有历史索引，`S-10`～`S-22` 没有现行条目。它们不能被推定为已解决，后续需要从历史登记逐条回填并去重。

统一状态应使用 `discovered`、`code-fixed-awaiting-target-evidence`、`target-verified`、`blocked-environment`、`historical-index-only` 和 `missing-record`。每条记录都要保存首次发现版本、当前 HEAD、证据引用、复现范围和目标环境缺口。主记录中的旧基线只能作为历史证据，不能证明当前 HEAD `e3d9fc5` 已通过。

相近条目保留不同编号，因为触发条件不同。`S-49` 与 `S-52` 分别是打开失败和切换外部应用后的焦点丢失。`S-44`、`S-45`、`S-50` 分别是下载源身份、写入后登记失败和迟到查询覆盖。`S-24`、`S-46`、`S-49` 分别是迟到打开夺焦、恢复后列表失败和打开失败清除焦点。

## 后续顺序

先完成 `S-09`～`S-23` 的历史回填和两类问题的统一编号。随后冻结网络和沙盒边界策略，再对会话归属、停止树、文件完成状态和发布渠道做统一设计。用户体验细节放在这些状态不变量确定之后处理。每个实现项都要保留正常、失败、迟到回执和目标平台验收条件。
