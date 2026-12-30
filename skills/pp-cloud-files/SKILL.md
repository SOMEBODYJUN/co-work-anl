---
name: pp-cloud-files
description: "通过 Rclone 预览和核对单向复制。"
---

# 跨网与云盘传输

不默认执行双向同步、删除或直接覆盖。远端配置及授权明细不回显。

## 入口

- Rclone 配置与传输进度
- 首次仅用 rclone copy --dry-run，核对远端与目标目录。

## 可单独选择的动作

### 预览复制 · `preview`

以 rclone copy --dry-run 核对源和目标、文件量、预计流量及冲突，说明源和目标各自会保留的内容。

### 核验已传文件 · `check`

用 rclone check 或远端可用校验方式比对本次选择的文件，区分缺失、大小差异和不支持校验。

## 验收

- 只读列目录，再以测试文件核对复制和取消。

## 上游依据

- [rclone](https://github.com/rclone/rclone/tree/b4c8d8d09880f772cb719d3685d5f2bb628cdd2e)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `rclone-windows`。
