# Claim remediation proposal

`claims_rewrite.json` 是对生产库当前 41 个 Claim 的可执行改写方案。它读取 `research/A_rolling/state/knowledge.sqlite` 的每个 current Claim 及其 report 绑定，数据库未被修改。

每条方案包括旧版本、改写标题和方向性摘要、六个质量字段、报告版本绑定和报告重写段落。六个质量字段要求报告先给出当前证据下最强的局部判断，再说明机制、学生决策阈值、竞争解释、改判证据和边界。边界放在 `boundary`，不能把“不能证明/需核实”单独当成 Claim。

这是审查和版本化修订的输入资产。实际落库时应保留旧版本，由 Research/Review 根据报告锚点逐条确认、补证或改写后提交新 Claim 版本。
