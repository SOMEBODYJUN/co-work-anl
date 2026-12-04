# 反驳报告：超边兼容性与广义应用边界

- **报告角色**：反驳者
- **RUN**：RUN-20261204-ppa-integration-applications
- **总体状态**：兼容性字段观察为 derived-checked；“完全相同读取”与“广泛替代代码”均为 refuted；保留的适配命题为 candidate

## 1. “读取完全相同”不能直接成立

PPA 的权威图是 research/graph.json，顶层有 schema、nodes、edges 和 meaning。边的核心字段是 id、inputs、output、relation、scope、status。research/build_graph.py 读取这套数组，生成 research/HYPERGRAPH.md 和 research/map.html。research/validate_assets.py 检查节点、边、链接、关系枚举和输入存在性。

origin/rebuild/research-v2 的工作室使用另一套分层数据。research/registry.json 保存版本化对象、正文、材料和状态。map/edges/*.json 保存 premises_mode、relation_mode、conditions、roles、explanation、scope、证据路径和 SHA。RUN 还绑定 spec pin、对象 pin、freeze、review、promote 和 remaining obligation。

两者的逻辑思想相近，都把多个前提合取到一个结论，并要求范围和证据。读取协议、状态字段、证据绑定和 RUN 入口不同。PPA 的自由文本 status 不能直接当成通用 registry 的 truth_status。PPA 边也没有通用工作室的 ALL/OR、条件欠账、对象 pin 和 freeze/review 记录。

可保留的弱命题是：PPA 的节点和边可以被适配层读取为通用工作室的局部超边。适配时必须把 inputs 映射为 ALL 前提，把 output 映射为目标，并显式补齐 scope、状态、证据路径和未付条件。适配层不能凭空生成 PPA 没有记录的 OR 替代证明、对象版本 pin、证据 SHA 或 review 状态。

## 2. 最小范围反例

PPA 的 E03 写明输入为 R01、CMP、LOC 的合取，输出为 R02，范围是局部 J_G 轨道，完整 J_{lambda F} 另需 FULL。若读取器只取 inputs、output 和 relation，丢掉 scope，就会把局部图块收敛结论错误读成完整原图收敛。

E05 的 relation 是 conditional，scope 要求幂次预算、coverage、完整真残差 EB、留域以及完整纤维排他。把 conditional 当成普通 implies 会支付尚未证明的前提。

超边读取的最小安全合同是 inputs、output、relation、scope、status 和 evidence/obligation。缺少任一项时只能展示导航，不能作数学推导或正式回流。

## 3. DD 广泛替代现有代码的边界

research/candidates/dd_cross_domain_transfer.md 给出随机平均条件的反例。只控制平均比值 E/s 不能控制平均距离。文中 F=I、lambda=1 的构造满足平均比值门，却得到平均距离增长到 1.45 d(x,S)。

随机应用至少要保留同一原图和同一近端关系，扰动发生在求根之前或显式证明扰动后的输出仍属于该图，条件均值或条件二阶矩合同，同一过滤概率空间和可测性，以及轨道留域和失败回退。把随机梯度、求根后的量化误差或无条件均方小直接代入 DD 不成立。

PPA 多条边只对局部图块、固定分支或指定轨道成立。完整近端关系的其他纤维可能有额外根。一个局部单值 J_G 的停止门不能自动成为完整 J_F 的认证器。

代数部分已有“每一步可用有理式，但极限选择函数可为非代数”的例子。因此 DD 尾长界可以认证数值误差半径，却不能单独证明极限是有理数、代数数或半代数函数。精确收尾必须另加有理输入、活跃集唯一性、分母界或可验证的算术结构。

当前证据支持把 DD 作为以下环节的候选替代：QP/MPC 的内层停止和输出认证，分布式隐式求根的通信精度调度，浮点 LP/QP 的活跃集锁定和精确收尾。它们都需要同基线、同最终精度、同失败回退和端到端成本对照。有限算例中的 Newton 次数下降不能推出整个求解器都更快。

## 4. 可保留的广义应用命题

| 类别 | 可使用的 DD 信息 | 当前可主张 | 仍需复核 |
|---|---|---|---|
| 隐式求根和近端迭代 | 真图残差、步长、距离收缩、尾界 | 停止/认证接口候选 | 原图映射、完整纤维、端到端成本 |
| 随机和概率 | 条件均值、条件二阶矩、路径尾界 | 明确滤过和扰动位置下的概率保证 | 生产通信、噪声模型、回退率 |
| 有理 LP/QP 和精确算术 | 尾界、活跃约束锁定、精确验证 | 浮点到 exact 的桥 | 分母界、退化活跃集、总成本 |
| 离散动力学和编队 | 连通性/留域的位移预算 | 某些轨道性质的认证 | 根选择、状态约束和规模扩展 |
| 代数极限理论 | 误差区间和非代数边界 | 研究何时能精确恢复 | 不能由 DD 单独推出代数性 |

这些是理论能接入的对象类别，不是已经完成的现实部署或普遍代码替代。

## 5. 下一步最小复核动作

先做一个纯格式适配器，不修改正式 Claim：

1. 读取 PPA graph.json 的一条边。
2. 将 inputs、output、relation、scope、status 逐项映射到通用超边记录。
3. 对 E03 和 E05 故意删除 scope 或把 conditional 改成 implies，验证适配器拒绝。
4. 保留“缺少证据 pin 时只能导航”的状态。
5. 用一条随机应用候选记录验证原图、残差和滤过字段缺失时不能提升状态。

这项复核能同时确认“能接过来”的技术路径和不能偷换语义的边界。
