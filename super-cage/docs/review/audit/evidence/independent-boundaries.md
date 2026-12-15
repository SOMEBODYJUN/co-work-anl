# I/O 契约工具与持久化探针：独立复核

复核者：`independent_validation`，独立于工具和持久化探针作者。产品基线 `02b3eab0b0d4a3b031924d7d7d5adbe02e3bbc16`。本批没有修改产品实现、网络策略、正式账号或真实用户数据。

## 实际执行

```sh
python3 -I -B -m unittest discover -s super-cage/docs/review/audit/tests -p 'test_boundary_tools.py' -v
python3 -I -B super-cage/docs/review/audit/cases/persistence_contract.py
python3 -I -B super-cage/docs/review/audit/tools/target_lab.py --role windows-host --scratch .. --run-id independent-capability-probe-only
python3 -I -B super-cage/docs/review/audit/tools/target_lab.py --role debian-guest --scratch .. --run-id independent-capability-probe-only
```

以上从仓库根执行。单元测试退出 `0`，24 项通过；持久化探针退出 `1`，两个写入器均有可重复的清理断言失败；宿主与客机预检分别退出 `2`，均为 `BLOCKED`。两种预检中的 TCP 回环收发与临时文件往返成功，不作为完整环境或产品通过。

## 门禁工具复核

[测试脚本](../tests/test_boundary_tools.py)包含 22 项证据格式、完整性和反例测试，以及两项提取器测试。测试输入是明确标注的合成审查记录，用于测试审查工具本身，不能计入产品测试、用户旅程或目标环境证据。

实际验证的拒绝条件包括：25 项最小矩阵缺项、重复编号、E3、Mock、UNVERIFIED、同一操作者与复核者、缺少复核者、运行或提交号不一致、证据文件被修改、空证据文件、目录外路径、把操作回执当独立观察、Unix 套接字阻塞、旧 Windows/其他 Linux/错误架构被标成 PASS、READY 与额外 BLOCKED 检查矛盾、身份字段类型错误、缺少基线失败证据、回归脚本实际哈希与声明不符、基线和候选使用不同脚本哈希。

静态复核指出并由作者修正的两类工具问题：原校验只看平台标签与 PASS，未校验 Windows 构建号、Debian 13 和 x64 的具体字段；原断言使用真值判断，错误拒绝零流量或无残留的数值 `0` 和布尔 `False`。最终测试分别验证矛盾环境被拒和这些精确结果可保留。身份字符串、预检模式与探针哈希字段、额外阻塞检查和回归脚本实体也已增加约束。

完整的合成格式样本仅返回 `EVIDENCE_READY_FOR_REVIEW`；命令输出 `product_release_approved=false`。这只表示记录结构达到复核入口，不表示产品通过。工具不能认证操作者是否说真话、两个别名是否实际独立、抓包是否来自同一真实环境、观测是否充分；这些必须由独立执行者核对原始产物。25 项矩阵只是最低边界要求，不能替代全产品验收、已有发布阻塞和跨日长跑。

## 持久化发现复核

独立读取完整生产模块及探针，再直接运行原探针。正常内容断言由只看 `revision==2` 加强为与完整预期字节逐一比较后，已再次独立复跑新版本，退出仍为 `1`。两个实现都由独立子进程加载完整生产模块，未替换文件系统或写入调用；`RLIMIT_FSIZE=4096` 在内核产生 errno 27 `EFBIG`。父进程重新读取文件，而非采信生产函数返回值。

| 独立观察 | `agent-runtime.atomic_write_text` | `codex-account.write_json` |
| --- | --- | --- |
| 正常写入 | 内容完整，目录只有最终文件 | 内容完整，目录只有最终文件 |
| 真实故障 | errno 27 / EFBIG | errno 27 / EFBIG |
| 旧最终文件 | 58 字节，SHA-256 保持原值 | 58 字节，SHA-256 保持原值 |
| 失败残留 | 1 个临时文件，4096 字节 | 1 个临时文件，4096 字节 |
| 成功恢复 | 完整内容恢复，原残留仍在 | 完整内容恢复，原残留仍在 |

独立运行的旧文件 SHA-256：`1141403cb09543639960fb553cee6818e9626ec7c9b3f53d03fbdc9f2d94d17a`；两个残片 SHA-256 均为 `86fa18976f6d758cae30c81f3bd32ef5134c422caca0d37a3f30b81b919124ae`。随机临时文件名不固定，断言不依赖该名称。

新版本两个写入器的完整预期、正常写入、恢复写入三个 SHA-256 均相同：`c1c5834606b09b964e7a63c66ef278e6477a7e511d918f9ee0de25e0d6ca1e1e`，最终内容均为 24,601 字节。脚本仍明确输出 `evidence_level=E2` 和 `target_acceptance=UNVERIFIED`，没有从组件结果提升目标环境证据等级。

确认一组 P2 清理缺陷 `PERSIST-TEMP-01` 的两个实例，证据 E2，目标实机 `UNVERIFIED`。这次观察不能证明配置损坏、启动白屏、ENOSPC、强杀或断电恢复、Windows 锁、真实宿客挂载；旧最终文件完整这一正常保护应保留。探针以普通生成配置为输入，没有使用任何真实账号或凭据。

## 环境与清单限制

独立预检实际观察：当前系统 Debian 13 x86_64；Windows 宿主条件不成立；网卡枚举与 Unix 套接字返回 errno 1；`nft` 和 `tcpdump` 不存在。完整闸门、真实网卡/套接字、Windows 文件锁、真实安装包和宿客传输继续 `BLOCKED` 或 `UNVERIFIED`。

I/O 提取器对 Python 使用 AST；其他语言使用带明确限制的词法候选。独立测试确认字符串和注释中的伪调用没有被当作示例边界调用，且 Go 候选仍带 `lexical_candidate` 标记。接收者解析、动态调用、内嵌脚本、全部调用链和入口可达性没有因此获得证明；提取数量不能当作审查覆盖率。

## 本次复核脚本哈希

| 文件 | SHA-256 |
| --- | --- |
| `tools/boundary_gate.py` | `64455a237bf5685b3044c48466cdb137b82eb2d7fba652cd6bdb1713115f9c5a` |
| `tools/target_lab.py` | `af8ac2c7fd2c987a4f366f571826f2a5ef0f29a05b1666c0f86f21bbc58576c3` |
| `tools/io_boundaries.py` | `4e7d2a2287697124069d5a7d2cb3ae2c607f853cea83188eb2d98f5a763a7074` |
| `cases/persistence_contract.py` | `2fff20d5ad75acbd8c358799ff8927ba41a0fe1ccf7f33d8ddde86b334b14757` |
| `tests/test_boundary_tools.py` | `da5e2aa5a6e415cd8bc6d4b02432b5d1e37a392dd3399138a3d4f6c32be2c94a` |
