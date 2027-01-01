# DG REVIEW-1 建议修复

以下只给协调者的可执行建议，不覆盖正文。原稿黑字笔误继续保留在 `source-transcript`，学习稿采用蓝色订正并回链来源区。

| ID | 页/来源区 | 建议动作 |
|---|---|---|
| DG-R1-01 | p5 `r1c1,r2c1` | 在学习稿明确 `F=-V'(x)`、`u=\dot x`，补 `d(\frac12mu^2+V(x))/dt=0`，并标原稿 `dV/dt` 为错误。 |
| DG-R1-02 | p6 `r3c1,r3c2` | 统一 `r_2'(0)`、`T_2(0)`、`B_2(0)` 的系数。按 `g'(0)=2` 回代首分量应为 `-\sqrt2/2`，并保留原稿候选与核验。 |
| DG-R1-03 | p9 `r1c2,r2c2` | 保真稿照录，学习稿将链式法则写成 `r_{\tilde v}=u_{\tilde v}r_u+v_{\tilde v}r_v`。 |
| DG-R1-04 | p11 `r1c1,r1c2` | 将叉积向量和其范数分开，写 `\|r_u\times r_v\|=\sqrt{EG-F^2}`。 |
| DG-R1-05 | p14 `r1c1,r2c2` | 保角变换的二维面积因子统一为 `\lambda^2`，并写明 `\lambda>0`。 |
| DG-R1-06 | p32 `r2c1,r2c2` | 修正升降指标两处 `V_2`→`V^2`。 |
| DG-R1-07 | p33 `r1c1,r2c1` | 变分族补回 `tV^\alpha(s)` 与 `V(a)=V(b)=0`。 |
| DG-R1-08 | p35 `r1c1,r2c1,r2c2` | 修正 `F=m d^2x/dt^2`，并补 Maxwell 第三式 `\nabla\cdot B=0`，标明原稿停笔。 |
| DG-R1-09 | p46–47 `p0046-r2c1,p0047-r1c1` | 将长度积分排版为 `ds=|dt|/t`、`L=\int_0^1dt/t^2`，避免 `dt/dt` 误导。 |
| DG-R1-10 | p57、p59–60 | `Y` 展开改 `Y^\beta`；测地线改 `D_{\dot\gamma}\dot\gamma=0`；曲率分量补齐 `X^\beta Y^\gamma Z^\delta` 并固定指标约定。 |
| DG-VS-R001 | p34 `r2c1,r3c1` | 保留上一轮已修订的极小曲面方程及 1200 dpi 证据，冻结时更新统一正文和 ledger 哈希。 |

修复后需重新生成 `source-target-map`、`ledger` 受影响条目的哈希，并重新跑结构审计。若仅改蓝色说明，仍应保留本轮报告与历史版本。
