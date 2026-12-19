# Codex Cage 代码施工收口记录

日期：2026-12-19  
分支：`codex-sandbox`

本记录补充 `codex-cage-swarm-2026-12-17.md` 的旧台账。它记录本轮代码施工结果，不把真实 Windows、Debian、外部网络或 WebView2 观察误写成已验收。

## 本轮已提交的代码收口

- 网络与沙盒：代理目标保留地址、IPv4-only、T3 目标过滤、Chromium Secure DNS、WebRTC 非代理 UDP、Windows loopback 编辑器权限、Wintun adapter 重连清理、暂停/续租串行化、账号锁作业取消。
- Windows 体验与边界：生命周期事件交接、跨会话 mutex、锁屏输入释放、CLI 明文凭据启动清理、Windows Agent 不支持入口隐藏、编辑器端口恢复、浏览器输出链接和下载焦点。
- 浏览器与 Firefox：OAuth 去重、登录端口分类、Firefox 语言与 TRR 策略、隐藏流/重启/资源预算、浏览器上传导航代次、Vault 标签归属、剪贴板 source 重建、Cookie/历史/下载时区。
- 文件与移动端：下载和桌面文件的 source/ack/TTL/配额/重试、分块写入完整性、失败源清理、移动端锁定/epoch 复核、上传并发与覆盖锁、移动时间和目录代次、设备回执失败处理。
- Codex/状态：账号 epoch、quota/owner 缓存、调度 dirty marker、停止确认、归档未知状态、终端发布闸门、purge 外部 writer 复核、原生 action durable journal、项目删除回滚、共享资源/Skill/VM 模板回滚、资源状态单调发布。
- 连续操作：桌面 viewer 保留、终端断线输入提示、收藏当前标签、地址栏 dirty 草稿、modal/menu/focus trap、移动抽屉焦点、原生 action pagehide unknown、设备指纹降熵、Herdr 停止确认、时间显示统一。

关键提交范围从 `a92253c` 延续到当前 `3500ebe`；当前工作树与远端 `origin/codex-sandbox` 已同步。

## 状态语义

已由源码和聚焦故障夹具收口的条目标为 `code-fixed-awaiting-target-evidence`。真实目标机还需要单独观察：Windows 进程树与 Wintun/UDP/DNS/IPv6、Debian 客机出口、睡眠/唤醒、WebRTC 负对照、官方登录和完整安装版交付。它们不能由 Node/Python 静态检查替代。

Cloud Desktop、T3/Orca/Science 兼容实现保留为排除范围或历史索引；缺少原始 `S-09`～`S-23` 记录的编号继续标为 `historical-index-only`/`missing-record`，不推定已解决。

本轮没有声称产品已经获得目标机发布签字；代码施工、定向验证、提交和推送已完成。
