---
name: pp-bookkeeping
description: "用上游账本导入导出流水、排查重复并核账。"
---

# 记账

先核对 --db 指向的账本，使用工作站的单文件导入命令。仅在本机分析，账号与交易细节不进入外部模型。

## 入口

- 本地 Bookkeeping Dashboard
- 本地 CLI 读取标准账单副本，避免将原始流水送入模型。

## 可单独选择的动作

### 预检导入 · `preview`

用 scripts/bookkeeping_import.py 只读预检标准 CSV，报告文件是否已导入、入账及未确认笔数。保留相似交易，跨文件按原交易号另查重叠。没有明确授权不得写账本。

### 核对收支 · `balance`

通过 Bookkeeping 的本地查询与看板复核期初、收入、支出、转账及期末余额。指出未分类项和误差，不改余额或删除重复项。

## 本机操作

只接收已获准的单个文件。需要本地留档时用 `python scripts/inbox.py <文件> --kind finance --dest <私有收件目录>`，对同一内容复用记录，保留人工修改。

用锁定源码中的 `scripts/bookkeeping.py --db <状态目录>/bookkeeping.db db-path` 核对路径。`bookkeeping-init` 保留已有非空账本。上游 `import-check`、查询与看板可能初始化或迁移数据库，只在临时库或可丢弃的备份副本上运行。

`python -I -X utf8 scripts/bookkeeping_import.py <标准.csv> --script <锁定的上游脚本> --db <账本>` 默认用内存副本预检。仅当用户明确授权本次入账、完成备份且核对目标后，追加 `--apply --expect-sha256 <本次预检的摘要>`。相同字节的文件重放整批跳过，不依据相近金额或时间删除交易。不同文件、重新导出或改动后的文件需另外核对重叠。旧库有账户或流水却没有回执时停止，保留原库，在独立根重建。只接受手册列出的标准列，交易号写入 `note`，时间使用 `YYYY-MM-DD HH:MM:SS`。借入、借出、收款、还款只支持 CNY，不自动换汇。预检前正常关闭账本程序，不手工删除事务伴随文件。具体命令见 `docs/HANDBOOK.md`。

## 验收

- 用虚构账单重复导入，核对去重、余额及恢复。

## 上游依据

- [bookkeeping](https://github.com/bingchuH/Bookkeeping/tree/138d0f138e59f0069bddb6ca51ea6dacb7019bfb)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `bookkeeping-check`、`bookkeeping-init`。
