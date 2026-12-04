# Shop Search

Shop Search 是一套由 AI 执行的采购研究流程：理解需求、研究品类、展开市场、搜索并读原文、核对型号和证据、主动反查、比较、复核，然后给出有依据的购买建议。所有需要理解和判断的工作由 AI 做。

## 直接使用流程

把 [购物研究流程](plugins/shop-search/skills/shop-search/SKILL.md) 的正文交给有联网搜索和网页阅读能力的 AI，再给它购物需求。AI 用所在平台的工具直接开展调查，不需要先安装 Python、配置专用模型或调用本项目的程序。有已有调查记录时一起交给 AI，它应从断点继续。

这份文件也可作为支持 Skill 的 Agent 的入口。它不会给模型增加联网能力；没有搜索或网页读取权限的平台需使用可用材料，并说明限制。Claude、DeepSeek、Work 的实际客户端适配没有在本次环境中验证，不能据此声称所有平台已实测可用。

## 可选：保存和恢复记录

CLI 和 MCP 只是 AI 的记录和搜索工具。它们不会理解“不要电池”等自然语言，不判断证据是否独立、安全或充分，也不会自动生成推荐。`search` 的返回表示已经建档，AI 必须继续执行研究。

在 Python 3.11 或更新版本中安装：

```sh
python -m pip install .
shop-search doctor
shop-search workflow
shop-search search '办公室有线USB鼠标，不装电池，预算100元以内'
shop-search schema entry
```

AI 用宿主的搜索和网页工具调查，然后把实际过程写成条目列表。例如 `round.json`：

```json
[
  {
    "id": "plan-1",
    "kind": "plan",
    "author": "research-agent",
    "content": {
      "need": "办公室有线USB鼠标，不装电池，预算100元以内",
      "next_action": "查对称办公鼠标的尺寸、官方目录和国内渠道"
    },
    "references": []
  }
]
```

```sh
shop-search resume RUN_ID --entries round.json
shop-search report RUN_ID --format markdown
shop-search audit RUN_ID
```

`source` 保存读过的原文及其局限；`candidate` 保存由 AI 识别的商品版本；`evidence`、`review` 保存 AI 对证据范围和推荐的审查；`assessment` 保存 AI 的最终建议；`checkpoint` 保存断点。内容由 AI 根据品类组织，不要求把语义硬塞进布尔值、固定比较运算或打分表。条目有作者和引用 ID；程序只检查格式和引用存在性。`audit` 也只是记录结构核对。

assessment 的 content 必须包含 `status`（recommended/options/insufficient/no_match）、`summary` 与 `recommended`（candidate 条目 ID 列表）。结论标注作者。程序不鉴定这个判断是否正确。后续新材料或查询会使旧结论退出当前展示，保留原记录，等待 AI 复查并提交新 assessment。

### 可选搜索适配器

AI 可直接用宿主的搜索，不必另接服务。若已有有权使用且启用 JSON 的 SearXNG，可传入 **AI 自己写的** 查询列表：

```sh
export SHOP_SEARCH_SEARXNG_URL=https://your-search.example.com
shop-search resume RUN_ID --queries queries.json
```

`queries.json` 是字符串数组。程序执行查询、保存线索、处理错误和统计额度；不会为 AI 编排查询。外部网页仍需 AI 打开阅读。记录预算仅计算经本工具发出的搜索，宿主的调用和费用由 AI 在记录中另列，不能混算为零。

运行文件默认保存在 `.shop-search/`，可用全局 `--state-dir` 指定。请求和条目接口分别用 `schema request`、`schema entry` 查看。CLI 退出码 0 表示命令执行成功，不代表推荐正确或研究已经完成。

## 从 0.1 升级

0.2 移除了 0.1 的风险关键词、固定查询生成、证据资格判定、型号语义合并、Pareto 推荐裁决及对应规则评分。旧版程序产生的结论不自动继承；读取旧记录会提示迁移，保留原文件。新建一份运行，把旧材料作为待重新核实的历史来源交给 AI。旧代码和虚构夹具仍可在 Git 历史的 `7cd433341` 查看。

## 开发与实际验收

```sh
PYTHONPATH=src python -m unittest discover -s tests -v
python scripts/build_release.py dist
```

自动化测试检查存储、预算、工具、接口和安装。采购效果要单独检查 AI 的搜索记录、原文、候选发现和结论合理性；程序不能用自己写的规则证明自己推荐正确。

- [架构和判断归属](docs/architecture.md)
- [真实任务、复核与验证范围](docs/evaluation.md)
- [平台接入及限制](docs/platform.md)
- [开发断点和推送记录](docs/progress.md)
- [开源调查历史](docs/open-source-review.md)
