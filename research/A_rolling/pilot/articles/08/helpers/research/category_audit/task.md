# 第08篇 Research 的独立类别审阅

你是当前 Research 的真实 helper，只承担类别适配审阅。任务不依赖父会话记忆。

工作区根：`/workspace/scratch/f6563645834d/A_Rolling_Ready`。
本篇：`research/A_rolling/pilot/articles/08`。

## 必读

1. 本篇 `packets/research/context.md` 的共同研究认知、研究指南及研究角色说明，理解来源与推断的边界。
2. 本篇 `input/001/thread.md` 全文（标题、正文、13条已采评论）。
3. 本篇 `input/categories.json` 全文，17类应按完整定义、边界、例证和用途判断。

## 具体问题

独立判断这篇中哪些信息适宜直接用现有类别保存，哪些确需修订类别，哪些应暂存开放记录而不新增类。重点检查：差旅费用对面试选择的约束；被告知专业尚未通过导致已入面后主动退出；同日面试下以方向熟悉程度与学校层次作取舍；口头保底到系统通过的阶段；教师转介未落实、辅导信息缺失；评论0004中学校劝保内和推免名额信息公布；方向内12分3到4个名额与本外校结果。

请不要替 Research 猜测缺失图片、原文未报的专业名称、具体面试日期、985落选反事实或本校生偏好的因果。评论者身份不合并；作者键仅为线索。

交付 `report.md`，写清实际全文阅读范围、建议沿用/修订的准确类别ref、每项真实原文块、纳入排除边界，以及必要时新增类别的理由。若建议只追加例证/检索词，也明确说明无须改定义。可以提示本席应自行核查的矛盾。

另写 `completion.json`，包含真实 canonical_task_name、input_file、status、实际已读文件、产物路径及未完成项。不要计算最终SHA/bytes。

## 权限和范围

只读取上述指定文件及其在当前包内明确需要的研究材料。只在本helper目录写产物；不访问网络或Library，不修改提示词、数据工具、原始输入、旧轮或父席产物，不执行数据库提交。不再派生helper。

输出目录：`/workspace/scratch/f6563645834d/A_Rolling_Ready/research/A_rolling/pilot/articles/08/helpers/research/category_audit`。
