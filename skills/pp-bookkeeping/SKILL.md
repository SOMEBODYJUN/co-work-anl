---
name: pp-bookkeeping
description: "用上游账本导入导出流水、排查重复并核账。"
---

# 记账

先核对 --db 指向的状态目录，调用 scripts/bookkeeping.py 自带命令。仅在本机分析，账号与交易细节不进入外部模型。

## 入口

- 本地 Bookkeeping Dashboard
- 本地 CLI 读取标准账单副本，避免将原始流水送入模型。

## 可单独选择的动作

### 预检导入 · `preview`

只在临时数据库或可丢弃的备份副本上用 import-check 预检标准 CSV，不改原账本。列出格式差异、转账配对和重复候选，保留原始交易号。未知对方的转账可能重复，交由人工核对。

### 核对收支 · `balance`

通过 Bookkeeping 的本地查询与看板复核期初、收入、支出、转账及期末余额。指出未分类项和误差，不改余额或删除重复项。

## 本机操作

只接收已获准的单个文件。需要本地留档时用 `python scripts/inbox.py <文件> --kind finance --dest <私有收件目录>`，对同一内容复用记录，保留人工修改。

用锁定源码中的 `scripts/bookkeeping.py --db <状态目录>/bookkeeping.db db-path` 核对路径。`bookkeeping-init` 保留已有非空账本。上游 `import-check`、查询与看板可能先初始化或迁移数据库，预检及核账均指向临时库或可丢弃的备份副本。只向上游导入经过核对的标准 CSV。按交易号、金额和时间人工比对未知对方的转账、退款及未确认记录。

## 验收

- 用虚构账单重复导入，核对去重、余额及恢复。

## 上游依据

- [bookkeeping](https://github.com/bingchuH/Bookkeeping/tree/138d0f138e59f0069bddb6ca51ea6dacb7019bfb)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `bookkeeping-check`、`bookkeeping-init`。
