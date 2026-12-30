---
name: pp-graphics
description: "按数据结构选择图形，交付可编辑源文件。"
---

# 专业绘图

外发图表先脱敏。数值以原始表为准，关系仅采用已核对边。

## 入口

- draw.io 编辑器与 AntV
- 在专业项目中选用图表与可编辑图源。

## 可单独选择的动作

### 关系图 · `diagram`

从输入提取实体、方向和关系类型，标出不明确的连线，用 draw.io 生成可编辑图并重新打开核对。

### 数据图表 · `chart`

根据比较、分布或趋势选择 AntV 图表，核对单位、轴范围、缺失值与图例，交付数据口径。

## 验收

- 验证图源可二次打开，数字与关系逐项匹配。

## 上游依据

- [drawio-mcp](https://github.com/jgraph/drawio-mcp/tree/bf6bd3e396861b3cfb019c4cbba97c26b3cdb716)
- [antv-charts](https://github.com/antvis/chart-visualization-skills/tree/abbec8d5e535fd2ce218c99483442c4edbd6f5eb)
