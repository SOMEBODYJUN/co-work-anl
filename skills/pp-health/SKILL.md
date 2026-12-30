---
name: pp-health
description: "整理小米官方导出，按医学问题核对原始证据。"
---

# 健康与证据

导出由本人通过小米官方隐私中心操作。原始健康数据本机留存，检索使用去身份化主题，设备读数不能单独用于诊断。

## 入口

- https://www.mi.com/sg/support/article/KA-11566/
- 使用小米官方导出副本，医疗资料单独按问题检索。

## 可单独选择的动作

### 预检健康数据 · `import`

核对本人导出的文件、记录时区、单位和设备，区分真实零值、缺测及重复。只读汇总趋势和异常区间，不上传原始记录。

### 检查医学证据 · `evidence`

将问题拆为人群、影响因素与结局，在 PubMed、主管部门和学会查原始研究、指南与更新日期，说明适用范围、研究限制和就诊时可询问的问题。

### 核对用药资料 · `medicine`

先核对物种、药品通用名、剂型和司法辖区，查看对应官方说明书与监管通知，列出需交医生、药师或兽医核对之处，不自行换算或更改用药。

## 本机操作

只接收已获准的单个文件。需要本地留档时用 `python scripts/inbox.py <文件> --kind health --dest <私有收件目录>`，对同一内容复用记录，保留人工修改。

[小米导出说明](https://www.mi.com/sg/support/article/KA-11566/) 与 [PubMed 检索说明](https://pubmed.ncbi.nlm.nih.gov/help/) 分属个人数据入口和研究文献入口，查询文献不得携带个人身份。

## 验收

- 用合成记录核对日期、设备、单位与缺失值。

## 上游依据

- [scientific-skills](https://github.com/k-dense-ai/scientific-agent-skills/tree/cf1d86a151032053f89089b79f24642240b754cb)
