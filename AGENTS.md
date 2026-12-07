# 仓库工作规则

按用户给的目标和授权开始工作。用 `work.py open` 读根规则，按需取文件。续接研究时，先从原 Boss 的工作区找最近的日志和断点。普通仓库任务可以直接做；研究身份和存档绑定留给需要写研究工作室的任务。

有实质进展就保存并提交。任务未完成也记录已经验证的结果、文件位置和下一步，按授权推送。及时报告影响任务的发现、卡点和实际提交结果。

写提示词或交接稿时，读 [提示词和交接稿](prompts/writing.md)。其他任务按需要查阅下面的仓库规则。

## 项目分支

- 继续已有任务时沿用原目录和分支。换到新目录时用 `work.py open --branch <已有分支>`，开新任务分支时用 `open --branch <新分支> --from <来源分支>`。用 `--repo` 给各项目分配独立目录。
- 创建项目分支时，先核对基准提交的目录树。在项目首笔提交里清理无关的继承文件和工作流，并提供项目自己的根 `README.md` 和 `AGENTS.md`。
- 首次推送前运行 `git ls-tree --name-only HEAD`，核对每个顶层目录属于当前项目，并打开根 `README.md` 和 `AGENTS.md` 确认入口正确。

## 研究入口

- 需要研究写入身份时，用 `work.py start --resume` 绑定原有 Boss 和研究存档；续接已有记录时沿用实际 RUN。
- `research studio` 保存 Main、独立障碍线、idea 和执行线的 RUN、journal、反馈、冻结和回流记录。
- `research search/show/context/frontier` 读取现有对象、完整超边、替代路线和未付义务。
- `research check/build` 做当前 registry、证据和超边的结构核对与投影构建。
- `checkpoint` 保存指定研究资产；任何成熟结果都要在准确版本上复核后再回流。

研究结果必须说明模型、定义域、量词、假设、证据、实际得到的结论和剩余义务。联合超边的全部前提必须共同满足；独立证明保留为替代分支；开放等价、局部贡献和有限计算不能自动升级为一般定理。

Main 负责理解自己的整体研究脉络，亲读关键证明与接口，结合超边和子代理结果选择路线、派工和发布。idea 子代理提方案。执行与复核子代理实读正文和证据、完成证明与计算。接近上下文上限时，先保存精确断点，再派 fresh 子代理按原引用接续。

## 论文评价（用户要求时执行）

先运行 `python work.py research evaluate --paper <稿件路径>`，按生成的 TASK 做完证据审查，再用 `--run <ID> --report <完成的评审JSON>` 出报告。需要时传 `--include` 和 `--target-file`。详细用法见 [论文评价](tools/PAPER_EVALUATION.md)。评审草稿留在本地；评价不改变研究 RUN 或数学登记。

## 文件边界

正式数学在 `archives/`；必要复现输入、程序和证书在 `tools/evidence/` 或 `tools/evidence/canonical/`；唯一当前登记是 `research/registry.json`；正式超边在 `map/edges/`。阶段证据迁移后只能引用新的 canonical 路径，不能保留旧阶段路径或悬空 SHA。

个人未完成研究可以保存到 `archives/<问题>/workspaces/<Boss>/`，连续 RUN 状态在 `research/runs/`。旧阶段流程已退役。失败和开放问题照实保存。
