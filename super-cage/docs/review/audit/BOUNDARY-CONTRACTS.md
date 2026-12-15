# 真实边界审查：执行与交付契约

本次接续 `02b3eab0b0d4a3b031924d7d7d5adbe02e3bbc16`，保持既有产品、安全策略、发布配置及用户数据不变。旧的文件、场景和接口清单用于定位，不再作为通过分数。当前未完成目标实机验收，不发布安装包。

## 本轮已执行

- 从不可变 Git 源码生成 [I/O 边界候选](product-inventory/io-boundaries.json.gz)及[摘要](product-inventory/io-boundaries-summary.json)：Python 使用 AST；其他语言使用去除注释与字符串的词法候选。列出函数声明、边界调用位置与名称匹配的潜在调用者。机器总账使用 gzip 保存，避免巨量生成行淹没可审阅的脚本与断言；解压为 JSON，摘要同时记录压缩前后 SHA-256。接收器、动态分派、内嵌脚本、平台可达性与完整调用链尚须追查；候选总数不是审查覆盖率。所有候选初始 `UNVERIFIED`，验收分数为零。第三方、测试及审查材料另列，不平均分配源码阅读任务。
- 执行 [实际能力探测](tools/target_lab.py)：[宿主探测](evidence/lab-host.json)确认当前不是 Windows；[客机角色探测](evidence/lab-guest.json)确认系统是 Debian 13，但 AF_UNIX 和网卡枚举返回 `EPERM`，且没有防火墙及抓包观察工具。回环 TCP 和临时文件读回可用，不能据此声称已接入产品客机或通过宿客边界。没有尝试降低权限限制、修改防火墙或绕过隔离。
- 用完整生产模块和真实内核写入错误确认 [PERSIST-TEMP-01](findings/persistence-contract.md)，[机器证据](evidence/persistence-contract.json)中两个写入器均留下 4096 字节临时残片。旧内容完整、正常及恢复写入完整。故障是 `EFBIG`，不是 `ENOSPC`；只确认清理缺陷，不能推导断电损坏或 Windows 文件锁问题。
- 新增 [最小边界证据门禁](tools/boundary_gate.py)，[当前输入](evidence/boundary-manifest.json)与[阻塞输出](evidence/boundary-gate.json)可复跑。它核对实验环境、同一版本/运行、独立操作者、实际证据文件及 SHA-256；没有证据就退出 `2`。它只能检查证据结构与完整性，不能证明 JSON 声明真实，最终必须由独立执行者复跑并核对真实系统。

## 两种分工及共同断言

白盒审查员逐入口追踪生产调用者、输入输出、提交点、权限校验、取消传播、回执、落盘及恢复。黑盒操作者只接用户目标与初始数据，从真实安装版入口连续工作，不预先获知实现或既有测试路线；在操作尚未完成时切项目、暂停、取消、断线或更改文件。独立验收员从同一快照另跑失败与正常对照，检查系统证据，不只读报告。

每条链都覆盖：正常、执行前、执行中、提交后但回执丢失、恢复。五个阶段的 25 格是首批最低风险矩阵，**不是全产品范围的自动分母**；40 个场景、49 个文件用例、长期运行、安装更新迁移与权限边界仍需继续扩展。

| 边界契约 | 必须实际制造的干扰 | 独立断言与观察 | 当前目标结果 |
| --- | --- | --- | --- |
| `file-publication` | Windows 文件占用、真实限额卷 `ENOSPC`、写入中终止、宿客并写、特殊文件名/大小写冲突、授权路径与软链接 | 旧/新文件路径、归属、大小、SHA-256、内容可打开、临时残留与重启后结果；按持久化承诺核对刷盘与提交点，不能只看成功提示 | UNVERIFIED |
| `network-revocation` | 长连接传输时手动关闸、重检/暂停竞争、代理故障、已授权实验网中的 IPv4/IPv6/UDP/DNS 旁路尝试 | 外部网络观察器核对关闸时刻之后的数据及存量连接，不使用网关自己的成功状态证明零流量 | UNVERIFIED |
| `process-tree-stop` | 后台子孙进程占端口时暂停/恢复/停止/重开竞争，VM 异常退出 | 宿主进程树与客机进程树、句柄/文件描述符、端口、Unix Socket 文件与任务归属；停止后无该任务残留 | UNVERIFIED |
| `session-ownership` | 多 worktree/多账号并发、流式工具调用中终止、尾部截断历史、重开与分叉 | 会话 ID、真实项目/账号绑定、Git 工作树与锁、审批状态、历史完整性、未授权工具不得自动续跑 | UNVERIFIED |
| `ipc-backpressure` | 零字节/损坏文档、畸形大输入、超长单行、并行工具调用期间取消、截断/重复/乱序消息 | 实际 IPC/RPC 字节、消息体上限、内存/背压、取消后子进程、错误码与脱敏；不得用理想返回值替代桥接 | UNVERIFIED |

保留旧问题及正常行为，发现一种故障就按边界清单扩查同类提交/回执/恢复路径。真实账号和外部服务仅使用明确授权的实验账号；凭据和私人载荷不进入 Git 证据。并非所有临时输出都要求同等耐断电承诺，应先确定该数据的实际契约，再用反例检验。

## 复跑命令

以下从仓库根目录运行。JSON 直接记录真实退出码；不使用 `|| true` 把失败转绿。能力不足时不退回 Mock。当前本地探针与已有 E2/E3 诊断只用于定位问题，目标验收始终是 `UNVERIFIED`、零分。

```sh
python3 -I -B super-cage/docs/review/audit/tools/io_boundaries.py --ref HEAD > io-boundaries.json
python3 -I -B super-cage/docs/review/audit/tools/target_lab.py --role debian-guest --scratch /absolute/isolated-test-directory --run-id shared-lab-run > guest.json
python3 -I -B super-cage/docs/review/audit/tools/target_lab.py --role windows-host --scratch C:/isolated-test-directory --run-id shared-lab-run > host.json
python3 -I -B super-cage/docs/review/audit/cases/persistence_contract.py
python3 -I -B super-cage/docs/review/audit/tools/boundary_gate.py super-cage/docs/review/audit/evidence/boundary-manifest.json
python3 -I -B -m unittest discover -s super-cage/docs/review/audit/tests -v
```

文件残留探针在当前产品基线上预期退出 `1`，是可以交给 CI 的红色断言；修复候选使用同一脚本转绿，保留正常路径、旧文件完整性、故障后清理与恢复断言。当前没有批准修改产品，故不伪造绿色修复结果。

真实靶场证据按同一 `run_id` 保留宿主与客机预检、候选完整提交、基线提交、操作轨迹、独立观察、断言输出和原始文件哈希。每格必须为 E5、未使用替身、操作者与复核者不同；操作轨迹、观察及断言不能共用一个文件代替。声明修复的用例还须提供相同测试脚本哈希与基线失败记录。即使最小门禁齐全，也只进入独立复核，不批准产品发布。

## 后续批次与停止条件

先接通一台可恢复的 Windows 11 x64 宿主及实际 Debian 13 产品客机，实际运行上述预检；再从现有 P1 与五类边界推进真实故障时序。保留同一组项目、会话和交付文件，经历中断、重开、跨日，再检验更新/迁移/卸载。靶场未就绪的项保持 `BLOCKED` 或 `UNVERIFIED`，继续可独立查证的源码与组件契约，但不能抵扣目标验收。

每批交付执行脚本、失败断言、正常对照、原始观察、同类扩查范围和未完成项，不能只交 Markdown，也不能以读过几个文件替代结论。成果质量按契约证伪能力、可重复性、独立复现和变异检出能力评估；不设最低 Bug 数量，不允许为了达到三个或更多发现而降低证据标准。没有发现问题也必须有足够的攻击面、时序、负对照和独立验收依据。
