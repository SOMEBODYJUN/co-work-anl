# 第五批代理订阅出口复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Windows host bootstrap 订阅下载、Debian guest 订阅刷新、DNS/重定向和代理出口隔离。

## 结论

本轮源码复核没有发现新的可达 IP/代理 fail-open。host bootstrap 路径用受控 DoH 解析并只接受公网 IPv4，把 CONNECT 和 TLS SNI 固定到已验证地址；HTTPS 重定向会重新经过同一 transport 和公网地址检查。guest 路径使用 `cage.Egress.DialContext`，不回退到系统直连，IPv6 也不会绕过当前路径。

记录一项兼容性疑点：host 系统代理若是 SOCKS5，当前 Go `http.Transport` 是否支持该 scheme 需要目标工具链确认。即使不支持，代码会失败并保持出口关闭，不构成泄露；本轮不为未经验证的兼容性猜测改动网络边界。
