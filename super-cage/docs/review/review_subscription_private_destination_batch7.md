# 第七批订阅私网目标隔离复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Debian guest 订阅刷新使用的 `cage.Egress` HTTP transport，以及 Windows host bootstrap 的既有公网 pin。

## 结论

host bootstrap 已经校验公网 IPv4；guest subscription 之前直接把 `Egress.DialContext` 交给 HTTP transport，数值私网地址或 DoH 返回的私网 A 记录会交给上游代理自行解析，缺少 host 路径同等的目标 pin。

当前 guest subscription transport 改用 `DialPublicContext`：hostname 先通过同一代理 DoH 查询，只接受公网 IPv4，再按校验后的 IP 建立连接；数值私网、loopback、link-local、CGNAT、benchmark 地址在连接代理前拒绝。HTTP 重定向每次重新进入同一拨号器，TLS SNI 和 HTTP Host 仍由标准 transport 保留原始 hostname。

通用 guest 浏览器 egress 没有被这批改写，避免改变普通客机 TCP 行为；收紧只作用于 host 控制的订阅下载。

## 针对性验证

- 新增 `TestDialPublicRejectsLiteralPrivateSubscriptionDestination`，断言私网订阅目标在触达代理前被拒绝。
- `git diff --check`：通过。
- 当前环境标准 Go 工具链不可用，未宣称 Go 编译或 DoH 私网回答故障注入通过。目标机仍需验证公网域名、重定向和私网 DNS 回答的三条路径。
