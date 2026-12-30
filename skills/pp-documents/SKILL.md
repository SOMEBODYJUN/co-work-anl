---
name: pp-documents
description: "用 PDF4QT 处理页面，借助 Pandoc 转换文档。"
---

# 文档转换与 PDF

只处理副本。复杂版面、密码保护和 OCR 分别评估，不绕过保护。

## 入口

- PDF4QT 编辑器
- Pandoc 转换副本，核对公式、脚注、目录。

## 可单独选择的动作

### 调整 PDF 页面 · `pages`

按指定页码创建映射，核对页签、方向和书签。使用 PDF4QT 输出新文件，复查页数。

### 转换文档 · `convert`

核对 Pandoc 支持的输入输出格式，处理相对路径资源，检查公式、脚注、引用和图片，报告样式丢失。

## 验收

- 检查导出前后页码、图片与公式，原件未改变。

## 上游依据

- [pdf4qt](https://github.com/JakubMelka/PDF4QT/tree/2139786d6279c21e7700a61958112d0c4524a321)
- [pandoc](https://github.com/jgm/pandoc/tree/8df700c457e0b0f9b6c9c6f475bdd58e5fb69d30)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `pdf4qt-windows`、`pandoc-windows`。
