# 首批补充运行记录

产品和构建范围对应 `1d5c7081e155a7fc0e861f6948d44bfdf8338ade`。实验环境为 Linux x86_64，使用 Go 1.26.10、Node.js 24.24.0、Python 3.12.16 和 zstd 1.5.7。Go SDK 的 SHA-256 与官方发布目录一致。

| 运行 | 观察 |
| --- | --- |
| `make cage-ui` 与 `npm --prefix ui test` | 实际前端构建成功，校验 329 项资源。原有前端测试 542 项通过。 |
| `go test -count=1 ./internal/transfermeta` | 34 条测试观察通过，含子用例。 |
| 工作台保存、存储和手机上传现有定向组 | `TestSettingsJobRetainsSaveWhenNetworkCheckFails`、`TestStorageFirstSelectionAndMigrationThroughWorkbench`、`TestMobileUploadCreatesDirectoriesAndVerifiesContent` 通过。 |
| `TestPauseAndResumeStorageFailuresKeepGateClosed` | `BLOCKED`。两个子用例在准备夹具时均报 `stat /tmp: no such file or directory`。独立探测中回环 IPv4 可以绑定，Unix 套接字绑定返回 `Operation not permitted`。 |
| 使用真实 Go 控制器复跑 F-07 | 普通上传及落盘对照 `PASS`。在合成项目中丢弃第一次完成响应，使用原编号取消返回 204，继续确认返回 404，同文件名重试返回 409。实际目录只有一件成品，19 字节，SHA-256 与上传载荷相同。此次使用真实工作台处理器和文件系统，回执丢失在测试边界注入，等级 E3。 [机器证据](mobile-server.json) |

新控制器探针通过 Go overlay 加入审查用例，产品源码保持原样。需要先在 `super-cage/` 构建 UI。从仓库根运行：

```sh
python3 -I -B super-cage/docs/review/audit/cases/mobile_server.py --go go
```

工作台定向组在本机使用测试中已有的 `CAGE_TEST_SSH_SHIM` 与 `CAGE_TEST_SSH_CONTROL` 入口，把夹具目录设于工作区。它们不改变应用权限或生产闸门。Windows 环境缺口及更新包对照独立记录在[实机实验室](../cases/platform.md)。
