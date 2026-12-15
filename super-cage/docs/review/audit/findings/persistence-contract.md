# PERSIST-TEMP-01：写入失败后临时配置文件未清理

严重程度：P2。组件结果 `FAIL`，本地 Linux 组件证据 E2；目标 Windows 宿主与 Debian 客机验收 `UNVERIFIED`。这是一个故障类型在两个生产写入器中的实例，不按两个独立用户缺陷计数。

基线：`02b3eab0b0d4a3b031924d7d7d5adbe02e3bbc16`。本轮仅加载生产 Python 模块，未改变产品实现、真实账号、用户数据或网络配置。所有内容都是临时目录里生成的普通 JSON 配置。

## 复现和独立断言

在仓库根目录运行：

```sh
python3 -I -B super-cage/docs/review/audit/cases/persistence_contract.py
```

探针在独立子进程加载完整生产模块，以真实 `RLIMIT_FSIZE=4096` 和忽略 `SIGXFSZ` 使内核返回 `EFBIG`（errno 27）。没有替换 `open`、`write`、`replace` 或文件系统。没有抽取函数源码重新执行。每个写入器依次经历正常写入、已有文件上的失败写入、解除故障后的恢复写入；父进程独立读取磁盘，核对最终文件与临时文件的大小和 SHA-256。

| 断言 | `agent-runtime.atomic_write_text` | `codex-account.write_json` |
| --- | --- | --- |
| 普通写入内容完整，目录只有最终文件 | PASS | PASS |
| 内核确实返回 `EFBIG` | PASS | PASS |
| 失败后旧文件的字节与 SHA-256 保持不变 | PASS | PASS |
| 失败后不存在本次写入的临时残留 | FAIL：1 个，4096 字节 | FAIL：1 个，4096 字节 |
| 恢复写入与普通写入的完整内容一致 | PASS | PASS |
| 恢复后目录只保留最终文件 | FAIL：原残留仍在 | FAIL：原残留仍在 |

探针预期在当前基线退出 `1`。退出 `2` 表示无法执行，不能解释为通过。其临时根目录在观察后清理，不对现有用户目录做清理。

## 实现与调用链

- [agent-runtime.py](../../../../internal/cage/agent-runtime.py#L258)：`atomic_write_text` 在第 261 行以 `delete=False` 创建临时文件；写入、关闭、`chmod`、`replace` 的失败没有 `finally` 清理。`atomic_write_json`（第 268 行）复用它；普通缓存与组件状态写入也复用该入口，例如探测缓存（第 1037 行）与组件运行状态（第 5205 行）。本次直接验证写入器，不声称运行过这些上层用户流程。
- [codex-account.py](../../../../internal/cage/codex-account.py#L285)：`write_json` 同样创建 `delete=False` 的临时文件，并在没有异常清理的情况下尝试 `os.replace`；`note_identity`（第 353 行）和用量状态保存（第 506 行）调用它。本次没有读写真实账号数据或运行真实 CLI。

根因已从源码与真实失败写入同时确认：写入过程抛异常后，永久保留模式的临时文件失去引用。旧最终文件没有被半写覆盖，因此不能把这次结果描述为“已证明配置损坏”或“启动会白屏”。已证明的影响是失败写入遗留部分配置文件，成功重试也不会回收它；重复故障可能累积占用，累积规模未做长跑验证。

## 证据边界与修复验收

`EFBIG` 与 `ENOSPC`、强杀、断电、Windows 文件锁和宿客挂载错误不同。本次没有真实配额卷、目标安装版、实际宿客传输、休眠或跨日证据。这些项继续 `UNVERIFIED`，本地结果不能抵扣目标验收。

候选修复应使同一个探针的临时残留断言转绿，同时保持失败时旧内容不变、普通写与恢复写内容相同。清理范围必须局限本次创建的临时文件，不能扫描并删除目录里来源不明的 `tmp*` 文件。目标环境还需分别验证真实低空间、锁占用、提交前后终止和重启后的结果；缺少 `fsync` 的耐断电能力只能作为待验证契约，不能从本次 `EFBIG` 推导。

独立复核：主执行者与另一位独立验收者均另行复跑，退出 `1`，核对两个写入器的真实 `EFBIG`、旧文件哈希、4096 字节残留及恢复后状态，结果一致。[机器证据](../evidence/persistence-contract.json)与[独立复核](../evidence/independent-boundaries.md)。这仍是 Linux 组件缺陷复核，不是目标宿客验收。
