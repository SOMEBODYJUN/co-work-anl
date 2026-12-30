---
name: pp-officecli
description: "借助 OfficeCLI 读取或编辑 Office 文件副本。"
---

# Office 文件

先查 officecli --help 和目标文件结构。写入后用原应用检查分页与渲染。

## 入口

- 在工作文件副本上预览编辑结果。
- officecli 使用本地文件路径，仅操作工作副本。

## 可单独选择的动作

### 检查文档 · `inspect`

使用 OfficeCLI 只读查看目标文件结构，列出匹配位置、原值、样式与潜在依赖，保护批注、修订和公式。

### 制作工作副本 · `edit`

仅在副本中执行已确定的编辑。重新打开并核对页数、表格合计、公式、图层和字体，交付变更摘要与保留的原件位置。

## 验收

- 创建样例 docx、xlsx 和 pptx，并在对应阅读器核对。

## 上游依据

- [officecli](https://github.com/iOfficeAI/OfficeCLI/tree/47dd1fa032077f41f2edc1e138fba265feb18bd9)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `officecli-windows`。
