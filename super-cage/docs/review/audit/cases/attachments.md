# F-01 桌面附件交付后丢失回执

基线 `1d5c7081e155a7fc0e861f6948d44bfdf8338ade`，Linux x86_64，Python 3.12.16。使用仓库内 Debian 桌面文件 Broker、真实文件系统和工作区内的合成附件。夹具接收应用路径并模拟回执未送达，证据等级 E3。缺陷和两条对照各复跑四次，结果一致。

从仓库根执行 `python3 -P -B super-cage/docs/review/audit/cases/attachments.py`。脚本输出各断言的 JSON 记录，有产品断言失败时退出 `1`，运行错误退出 `2`。每次运行在当前工作目录生成独立临时目录，退出时自动清理。

| 断言 | 状态 | 独立观察 |
| --- | --- | --- |
| `F-01-NORMAL` 正常完成后读取 | PASS | 接收方收到同一批次下名为 `报告 📎.csv` 的路径。新的读进程按该路径读到 43 字节，SHA-256 与宿主原件一致。 |
| `F-01-CANCEL-BEFORE-FINISH` 完成前取消 | PASS | 接收方得到取消通知，暂存目录消失，宿主原件和同一 Broker 中先前交付的路径仍可读，哈希一致。 |
| `F-01` 完成后丢回执再取消 | FAIL | Broker 已交付路径并生成成功回执。取消前从路径读到 43 字节且哈希一致。夹具丢弃成功回执并触发取消，取消返回成功。随后新的读进程在同一路径收到 `FileNotFoundError`。宿主原件及较早交付的对照副本仍可读，内容一致。 |

43 字节附件的 SHA-256 为 `ca481b936263206fef86737805e176b39a3d749587912b72fdb22001b4b0cb37`。读取进程使用接收方实际得到的路径，检查路径归属、Unicode 文件名、存在性、长度和哈希。每次重新读取都会新开进程及文件句柄。

源码链路显示，工作台的原生文件选择流程在 `finish` 抛错时会为同一批次发送 `cancel`，Debian 工作台 API 经 SSH 和客机套接字转交 Broker。`Broker.finish` 先交付给应用，然后移除请求并保留文件供应用稍后读取。`Broker.cancel` 即使找不到活动请求，仍会移除同一个批次目录。实测覆盖 Broker 级别的状态变化和文件落盘。[选择窗口](../../../../ui/src/browser-downloads.jsx#L122) · [工作台入口](../../../../internal/workbench/file_input.go#L227) · [Broker 完成](../../../../internal/cage/desktop-files.py#L158) · [Broker 取消](../../../../internal/cage/desktop-files.py#L190) · [实际 Portal 回调](../../../../internal/cage/desktop-files.py#L577)

| 同类调用链 | E1 源码核对 |
| --- | --- |
| 工作台文件拖放和粘贴 | `sendFiles` 在等待完成请求出错时同样会取消原批次。需要在同一应用内分别验证正常交付、完成期间中断和完成后丢回执。 [上传调用方](../../../../ui/src/file-transfer.js#L13) |
| 浏览器附件 | `UploadManager.finish` 将完成项移出活动表并为页面保留路径。`cancel` 只删除成功从活动表移除的暂存项。提交已完成后取消这一分支有静态防护，真正完成事件与异步取消交错仍待执行。 [浏览器附件](../../../../internal/cage/browser-uploads.mjs#L100) |
| 手机项目上传 | `save` 先验证、同步并重命名文件，`mobileUploadFinish` 清理活动条目后回执。`mobileUploadAbort` 只清理活动上传。已落盘文件和回执查询分别验收，沿用既有 F-07 记录。 [手机落盘](../../../../internal/workbench/mobile_uploads.go#L305) · [既有缺陷](../../codex-cage-audit.md#更早登记的文件复现) |
| 普通终端附件 | 客机 `--save-file` 把路径打印到 stdout，工作台终端取消只返回当前请求成功。需要检查批量传输或 stdout 回执丢失后保留的副本，沿用既有 F-06 记录。 [客机保存](../../../../internal/cage/desktop-files.py#L694) · [工作台取消分支](../../../../internal/workbench/file_input.go#L309) |

相关对照通过 7 项现有 Python Broker 测试和 4 项现有前端测试。2 项依赖 D-Bus 的原测试跳过。另尝试启动独立 D-Bus，会话守护进程创建 Unix 套接字时被执行环境拒绝。Windows 原生文件选择、实际客机应用和真实通信在目标设备上继续验收。生产 Broker 启动会清理图形会话暂存目录，本批回读的范围是同一图形会话内新进程延迟读取。[会话启动](../../../../internal/cage/desktop-files.py#L716)
