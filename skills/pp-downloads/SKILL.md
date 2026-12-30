---
name: pp-downloads
description: "通过 Gopeed 管理授权下载、暂停及文件核验。"
---

# 互联网下载

仅使用获准资源和目标位置，临时签名链接不写入共享日志。

## 入口

- Gopeed 桌面版
- 只使用已授权的公开链接或用户指定下载地址。

## 可单独选择的动作

### 准备下载队列 · `queue`

按给定资源逐项核实来源、预期大小、磁盘余量和重名冲突，确定保存路径后再提交给 Gopeed。

### 检查下载 · `verify`

核对任务状态、已完成大小和发布者提供的校验值，区分暂停、网络中断与文件不匹配。

## 验收

- 下载公开小文件，验证暂停、续传与目录。

## 上游依据

- [gopeed](https://github.com/GopeedLab/gopeed/tree/b1c5681cdb283c638fa9a5bc71b55effd093d714)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `gopeed-windows`。
