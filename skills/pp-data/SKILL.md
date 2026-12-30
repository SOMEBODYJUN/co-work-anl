---
name: pp-data
description: "用 DuckDB 检查本地表，在 PyGWalker 探索结果。"
---

# 数据分析

使用授权副本，只向可视化层提供必要字段。

## 入口

- 本地分析 Notebook 与 DuckDB 查询
- 使用隔离 Python 环境读取获准的本地表。

## 可单独选择的动作

### 核对数据质量 · `query`

通过只读 DuckDB 查询检查列类型、重复、空值和异常，保存可重放 SQL 与统计口径。

### 探索图表 · `plot`

将脱敏结果交给本机 PyGWalker，选择维度与图形并复核聚合、单位与汇总，不对外发布。

## 验收

- 用脱敏 CSV 对账行数、合计及可视化结果。

## 上游依据

- [duckdb](https://github.com/duckdb/duckdb/tree/d70224d61917bbf0a93f52a4e9248929e51d15eb)
- [pygwalker](https://github.com/Kanaries/pygwalker/tree/077bea631f1609eb261bb6c35ebb82ef2b5b24b5)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `duckdb-cli-windows`、`duckdb-env`、`pygwalker-env`。
