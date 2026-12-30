---
name: pp-math-ocr
description: "区分公式转写、文档解析与图示理解。"
---

# 数学公式识别

本机优先单页和裁剪区域。Document AI 的 Math OCR 与 Gemini 分账，确认材料可上传和预算后才调用。

## 入口

- 本地 PP-FormulaNet 或 https://console.cloud.google.com/ai/document-ai
- 清晰公式交本地流水线，语义和手写图示交授权多模态入口。

## 可单独选择的动作

### 识别公式 · `formula`

用 PaddleOCR 公式流水线识别选中区域，返回页码、原图位置、LaTeX 与渲染预览。重点核对上下标、负号、范围和矩阵。

### 理解手写图示 · `context`

对获准的笔记用多模态入口分别转写、描述图示和表达推断，对缺字与连接关系标明不确定性，保留原图索引。

## 本机操作

只接收已获准的单个文件。需要本地留档时用 `python scripts/inbox.py <文件> --kind document --dest <私有收件目录>`，对同一内容复用记录，保留人工修改。

核对 [PaddleOCR 公式示例](https://www.paddleocr.ai/latest/en/version3.x/pipeline_usage/formula_recognition.html) 和 [Google Document AI 公式选项](https://docs.cloud.google.com/document-ai/docs/enterprise-document-ocr)。保留一页有真值的样例进行逐符号对照。

## 验收

- 先逐符号核对非敏感公式。云端先确认地区、价格和上传范围。

## 上游依据

- [paddleocr](https://github.com/PaddlePaddle/PaddleOCR/tree/5cf92330404ea5860077b488557bdce2268e980e)

用 `pp run-recipe <id>` 预览相关配方。可用编号有 `paddleocr-env`。
