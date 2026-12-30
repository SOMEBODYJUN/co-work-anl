---
name: pp-discovery
description: "先查本地能力，再查外部可信候选。"
---

# 能力发现

宿主理解自然语言，目录执行关键词匹配。无需另装本地重排模型，搜索结果不能直接当作可信代码。

## 入口

- 通过共享库查找现有工具。
- 先用 find-skills 或 hf-discover 做外部发现，不自动安装。

## 可单独选择的动作

### 本地检索 · `local`

保留我的原始请求，将用途、输入输出和限制提炼为多个关键词，分别调用 find_skills，再用 get_skill 查看匹配项及子动作。说明哪些已有能力足够。

### 发现外部方案 · `external`

本地有缺口时读取 Vercel 的 skills/find-skills，必要时用 hf-discover 搜索技能与 MCP。对候选核对原始仓库、许可、平台、权限、费用和安装步骤，不直接安装。

## 本机操作

通过 MCP 的 find_skills 搜中文名称、标签和目的。若组合查询无结果，拆成不含隐私的关键词分别检索。用 get_skill 读取本地正文，再选择其中一个子动作。

## 验收

- 用不含个资的提示词搜索，验证许可证和依赖可追溯。

## 上游依据

- [vercel-skills](https://github.com/vercel-labs/skills/tree/d39719a60cc463f507bec94c362b15b2bdd08a4e)
- [discovery](https://github.com/huggingface/hf-discover/tree/1952b41ed37a7ec32ca9630a0a86ffbe2a5c54e4)
