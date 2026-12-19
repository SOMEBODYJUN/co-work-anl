# 第三批 Windows Wintun fail-closed 复核

日期：2026-12-19
分支：`codex-sandbox`
范围：Windows 客机 packet relay 的 Wintun 发送失败、连接线程退出和宿主代理 gate 关闭。

## 结论

`WintunAllocateSendPacket` 返回空指针表示 ring 满或驱动不能继续接收发送包。旧代码直接返回，`incoming` 线程继续读包，relay 仍写 ready receipt，宿主 gate 也继续保持打开；用户看到的是卡顿，但无法知道代理出口已经不可信。

当前补丁把空指针转换成 `NetworkFailure("wintun-send", ...)`。异常从 `incoming` 线程经过现有 `Connection` 的取消和 socket teardown 传播到 host pipe，`ServeWindowsPacketNetwork` 的既有断开路径随后执行 `gate.Close(windowsPacketDisconnectedReason)`。不在发送函数内重试，避免把驱动故障隐藏成假在线。

## 不变量

- ready receipt 和旧 relay 在连接结束时被清理。
- gate 在新一轮已认证 relay 建立前保持关闭。
- 不读取或写入 packet 内容、路径、身份密钥或异常文本到诊断文件。
- `WintunSendPacket` 的 native delegate 仍按官方 `void` 签名处理；本批只处理可观测的 allocation failure。

## 针对性验证

- `SelfTest` 新增非空 allocation 通过、空 allocation 拒绝两条断言，覆盖 `wintun-send` 的分类入口。
- `git diff --check` 通过。
- 当前执行环境没有 Windows/.NET 工具链，未宣称 C# 编译或真实 ring-full、relay teardown、gate close 测试通过。目标 Windows 机仍需做一次 Wintun allocation failure 故障注入，确认旧 adapter 不复用且 gate 保持关闭。
