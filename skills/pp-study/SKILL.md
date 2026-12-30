---
name: pp-study
description: "原样引入本人已有的学习 Skill，保留所选学习入口。"
---

# 自有学习方法

不以通用教学法替换本人方法。若所选客户端不支持 Skill，提供本人原文的可携带副本，说明需人工粘贴。

## 入口

- 我已有的 SKILL.md 或课程资料
- 按已选方法在合适的学习界面使用。

## 可单独选择的动作

### 导入已有方法 · `import`

检查我指定的 SKILL.md 及配套资源，排除私钥与凭据。用 scripts/registry.py import-skill 在本机导入，重名时保留旧目录，不自动同步到所有宿主。

### 按原方法学习 · `apply`

先找到我的实际学习 Skill，按原文顺序处理选定材料，标明调用了哪一条方法。缺少原文时说明缺失，保留材料入口，不自行补造教学规则。

## 本机操作

在工作站根目录运行 `python scripts/registry.py import-skill <原目录> --id <自有标识>`。使用 `python scripts/registry.py search <关键词>` 确认结果。导入前检查内容，防止同步个人资料。

## 验收

- 导入前后核对原文，确认未强绑宿主。
