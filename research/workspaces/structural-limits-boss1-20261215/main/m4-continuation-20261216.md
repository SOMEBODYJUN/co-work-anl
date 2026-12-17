# M4 接续核验与适应边界

本次恢复从 `archives/structural-intelligence-limits/state/signal_cost_adaptation_draft.md` 继续。先核对原稿的共同局部核模型、机构激活门槛和角色泄漏购买比较，再检查复制噪声与单边响应。

## 已完成

- 在共同局部核下，若第二信号为 `S_2=B⊕N` 且 `Pr(N=1)=ε`，信号不同概率为 `q=1−ε`，有限程序枚举仍给出 `V=max(1/2,q)`。
- 每人每轮成本 `c` 相对不采购的 `1/2` 基线有严格正净增益，当且仅当 `c<max(0,1/2−ε)`。
- 发现并修清适应段的量词边界。互补信号保证成功率 1 依赖合同要求双方使用同一个局部核。若玩家一用 `A_1=S_1`，玩家二同时行动时单边改用 `A_2=1−S_2`，在无噪声互补关系下两动作相同，反协调成功率为 0。顺序响应是另一条独立的失败机制。
- 角色泄漏下的购买剖面只是在局部核预先固定时的购买动作子博弈。若策略核也可任意改变，原剖面不应称完整均衡。

## 复核证据

`archives/structural-intelligence-limits/state/signal_cost_adaptation_check.py` 已加入复制噪声门槛和同时单边匹配响应的断言。运行结果为 `procurement, copying, noise, and timing checks passed`。`python -m py_compile` 与 `git diff --check` 均通过。

## 未付义务

本次没有把 M4 接续稿升格为冻结定理，也没有处理多人超边、重复采购预算或对手同时付费复制的动态博弈。下一步应对带预算的重复采购写出明示状态和量词，再决定是否需要独立核验后回流。
