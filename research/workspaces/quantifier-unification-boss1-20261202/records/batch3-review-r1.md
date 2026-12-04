# Batch 3 r1 非作者定向复核

**Verdict：changes-required。** 数学上界、Bell 下界及两条逻辑关系已核通；有且仅有下述一项已确认的登记元数据缺陷，须改字节并新 freeze 后复核，不能原样批准。

- review_id：`qu-batch3-review-r1`
- freeze_id：`qu-batch3-harmonic-bounds-r1`
- freeze_revision_pin：`b68008b63cf176ea80e83929c5fcf757803be1728889e6927700f71c62a4826d`
- reviewer_agent_id：`/root/reviewer`；independent：`true`
- evidence_level：`internal-independent`

## 1. 输入、身份与完整审读范围

本线没有参与生成该批证明、登记 batch、state 或边。曾复核 Batch 2，复用相同字节的已核普通步骤；本轮在准确 freeze 到达后才读取新构造。独立性指非作者审查，不声称这是 obstacle-profile 的盲态探索。未修改受审字节，未提交/推送，也未调用 studio review。

本 freeze 实际含 **14 项** content_refs。初读时逐项重算 SHA256，14 项全部匹配；全部正文和元数据已经实读，无漏读段。artifact-note 与正式 state 另经逐字节比较确认相同。旧原题、定义、packet、Batch 2 正文和 literature 均与前次完整实读的已核字节相同；按同一准确内容复用。下表列审读所针对的 r1 字节，作者后续的定向修订不由本次报告覆盖。

| # | 文件 | 实读 SHA256 | 范围 |
| --- | --- | --- | --- |
| 1 | `research/runs/quantifier-unification-boss1-20261202/studio/artifact-notes/73443012df48b304858834c3404e694583757bb2d7b550d8fdf0fc9926863d69.md` | `73443012df48b304858834c3404e694583757bb2d7b550d8fdf0fc9926863d69` | 全文已读；本轮逐项实读 |
| 2 | `research/workspaces/quantifier-unification-boss1-20261202/records/batch3-registration.json` | `1560d61d5124bf0526981cbfc968674938435c683e1499871df98bc6cf754961` | 全文已读；本轮逐项实读 |
| 3 | `map/edges/quantifier-unification-batch3/qu-batch3-small-family-specializes-countable.json` | `b02cbc180511c86cdfe1135e4ef7e58adf83d66056a06a174f9a48bf155a2f35` | 全文已读；本轮逐项实读 |
| 4 | `map/edges/quantifier-unification-batch3/qu-batch3-two-bounds-to-harmonic-interval.json` | `c1b4866de80f523cc5471fce88ed68728006ec680ca9423e9c6bde2d690d09d0` | 全文已读；本轮逐项实读 |
| 5 | `research/runs/quantifier-unification-boss1-20261202/studio/artifacts/qu-batch3-harmonic-bounds/2032a6f2f1f6efd9d48191a2e287d0205e77435ec6c3f8311d85ee81908e8f76.json` | `75fb6ffc32b3248dde4a4c53a6372bcfcf8e4e0856b3fd2d6dd72d92d4f17d64` | 全文已读；本轮逐项实读 |
| 6 | `research/workspaces/quantifier-unification-boss1-20261202/spec.json` | `f6a86c2918f3e36918dfbb66b8177c1654e1cdf8e3b9b65325edb5cdc1fd44d3` | 全文已读；同字节旧材料复用前次逐步复核 |
| 7 | `research/runs/quantifier-unification-boss1-20261202/packet-full.json` | `3763635bfa648d143d4b08a5da9bd8f27b83e6075798887e2bc2feab44cc1f3b` | 全文已读；同字节旧材料复用前次逐步复核 |
| 8 | `archives/quantifier-unification/problem.md` | `24909240c285364d4be863d35248d5fc9196ddf34b0f1cb7a1ba7239119e8556` | 全文已读；同字节旧材料复用前次逐步复核 |
| 9 | `archives/quantifier-unification/definitions.md` | `71b344718950bffbea65152cc0250ab2a78ef98c824e25384c1f9e6ec35616e8` | 全文已读；同字节旧材料复用前次逐步复核 |
| 10 | `research/runs/quantifier-unification-boss1-20261202/packet-obstacle.json` | `2c22290e939f664f6cf93cbb4a32cc89c214d44c9003171cc07d9a89c68d9f32` | 全文已读；同字节旧材料复用前次逐步复核 |
| 11 | `archives/quantifier-unification/state/batch3-harmonic-threshold-bounds.md` | `73443012df48b304858834c3404e694583757bb2d7b550d8fdf0fc9926863d69` | 全文已读；本轮逐项实读 |
| 12 | `archives/quantifier-unification/state/batch2-ideal-bridges.md` | `e583625ba2b78f030dec95bcf6bcd8d2df2f0989d0716a26f383900d0a2af935` | 全文已读；同字节旧材料复用前次逐步复核 |
| 13 | `archives/quantifier-unification/workspaces/Boss1/batch2-literature.md` | `447c438192158b8c5758a3dccd54f6d25acd34c78cdb4c793744fc7579acfd10` | 全文已读；同字节旧材料复用前次逐步复核 |
| 14 | `archives/quantifier-unification/workspaces/Boss1/batch3-threshold-construction.md` | `972482e7d54586c8ada61f01733440555df1ca4c6783cdf470ee4166ce726971` | 全文已读；本轮逐项实读 |

## 2. 唯一 confirmed 缺陷：一般 Fσ 对象误套调和模型与弱误差说明

位置：`batch3-registration.json` 中对象 `QU-FSIGMA-SMALL-FAMILY-v1` 的 `assumptions[1]`，原文为：

> 正伪交要求仍在原I_h正集空间，误差仅要求可和而非有限

该对象的 model/statement/quantifiers 和正文 §8 实际陈述的是：对**任意** proper Fσ 理想 I⊇Fin，少于 𝔭 的 I⁺-FIP 族有 **I-positive、模有限** 的伪交。这一 assumptions 字段却固定为 I_h，并将误差说明成仅可和而非有限。它把具体调和上界的契约复制到了通用下界对象，与其一般模型和强结论不一致。

反向核自己的疑点：正文 §8 的一般命题和模有限证明确实正确；这不是数学证明被反例推翻。但 registry 的 assumptions 是消费该对象的承重声明，不能指望读取 statement 后静默丢弃不合模型的假设。特别是本批第一条边要把该源用于所有 Fσ 理想的 Batch 2 Q3，错误固定 I_h 会破坏这次一般实例化的元数据范围。故这是一项真实且需修的准入字节缺陷，不能按措辞偏好忽略。

最小修复：只将各对象的 assumptions 与其真实范围分别对齐。一般源应保留一般 I、I⁺-FIP 和模有限强结论，明确 Bell 用在该一般下界；调和上界的正性/可和误差属于其具体模型，且不依赖 Bell。修改后需重绑受影响 endpoint/review pins，重建 artifact/freeze，再针对准确新版本审查。复核者不改这些字段。

## 3. 已完整核通的上界构造

| 承重步骤 | 实际挑战与核验 |
| --- | --- |
| ρ 网格 | `ρ(i,j)+1=2^i(2j+1)` 由唯一的 2-adic 分解给双射；第 i 行权重 `2^(-i)/(2j+1)`，确实每行发散，有限删点仍发散 |
| 矩形穷尽 | `Q(n,m)` 有限，固定 n 随 m 递增，任何 i≥n 的点最终进入，故并为 T_n；m≤n 时为空不会破坏单调性 |
| C_f 的逐行有限性 | 固定行 i 只可能被 n≤i 的有限多个矩形触及，每个横向宽度 f(n) 有限；不需要 f 单调或 f(n)>n，也没有据此断言整个 C_f 可和 |
| 正有限交 | 对有限个尾行和 A_f，取最大尾行指标 N；R_N 删去有限个行内点，仍有无限调和质量；包括空交和只选一种要求的边界 |
| 假想 B 的尾质量 | B 正且 `μ(B\T_n)<∞`，由质量分解知每个 `μ(B∩T_n)=∞`；没有把每行有限质量误当有限个点 |
| g_B 的存在 | 有限矩形递增穷尽 T_n，非负级数单调收敛给质量趋∞；故每个最小 m>n 且矩形质量>1 存在，同一个 g_B 只依赖 B |
| 误差尾消失 | 对固定 f，E_f=B∩C_f 总质量有限；先选有限高质量核心 K，再让行尾避开 K，得 `μ(E_f∩T_n)→0`；这一步使用总可和性，非逐行有限性 |
| 回收最终支配 | 若 f(n)≥g_B(n)，相应矩形包含于 C_f∩T_n，迫误差尾质量>1；这只可能有限次；故每个 f 最终小于同一个 g_B，起点可依赖 f，符合 ≤* 定义 |
| 基数 | 可数函数族都有对角上界，所以 𝔟≥ℵ₁；加入可数尾行后族大小仍≤𝔟。无需 f↦A_f 单射；仅“至多”足够。与无界族矛盾，支付上界 |

没有把重叠矩形的质量相加，没有从无穷多个点误判不可和，也没有将 mod-I_h 误差加强成 mod-Fin。尾行要求必需：删掉后可把 B 的无限质量集中在单行，原证明不再适用。正文已准确保留此条件。

故 state §§1–7 与 construction 全文给出的 `p(I_h)≤𝔟` 自足证明成立；这项确认不批准错误对象字段。

## 4. 下界与两边的数学核验

正文 §8 的 Fσ 表示已由准确 Batch 2 Q3 自足证明支付。有限条件 `(s,F)` 的传递性、固定茎 centered、可数茎覆盖均正确。D_A 只添加约束即可稠密；E_n 由正有限交删有限茎后仍有无限 φ 值及 lsc 选高能有限块支付。稠密集数≤max(|𝒜|,ℵ₀)<𝔭，使用已明示的经典 Bell 定理。滤子内部共同更强条件保证 `B\A⊆s_A` 有限；不假定条件可比较。正性由全部 E_n 支付。空/有限族与可数族不另成障碍。

这给通常 p(I) 的下界，且实际得到模有限增强。Bell 是已建立的标准 ZFC 输入；它没有被当作本项目另行证明。上界无 Bell 依赖。

第一条边的**预期数学关系**成立：𝔭≥ℵ₁，故 countable<𝔭，保持同一 I 和模有限结论可特化为 Batch 2 Q3；但 r1 的源对象 assumptions 必须按第2节修复，才与这条一般边的消费范围相符。

第二条 ALL 边的数学合成也成立：先核同一 I_h 是 proper Fσ 并含 Fin，用一般源得下界；显式族给同一正性、模 I_h 误差、底集的上界；夹逼得到 `𝔭≤p(I_h)≤𝔟`，且仅在附加 `𝔭=𝔟` 时取等号。未把条件等号移为无条件结论。

三对象 statement、quantifiers、truth_status=proved 的数学内容均有证明；区间对象没有声称 𝔭<𝔟 时的精确值或原题全局闭合。除已指出的 assumptions 元数据外，未确认第二处缺陷。

两次带本批 batch 的 edge-check 均返回 `edge-structure-valid-not-a-mathematical-verdict`，并且 `canonical_registry_modified:false`；实际源/目标 pins 与该批声明结构相配。程序无法解释这个自然语言 assumptions 的模型冲突，结构检查通过不消除该缺陷。

## 5. 来源核验及其限度

复用前次实际打开的 Filipów–Kowitz–Kwela 2022 作者稿 §2.6–2.7、Theorem 2.9 完整证明，核对一般下界与模有限增强的来源；本轮又实际打开 Flašková 2011 原始幻灯，第8页的 p(I) 定义与第18页报告的 Fσ P-ideal 区间吻合。上界的成立依靠冻结正文构造，不依靠幻灯中没有展示的证明，也不声称当前构造等于该幻灯的原证明。

外部链接：

- https://mat.ug.edu.pl/~akwela/papers/Characterizing_existence_of_certain_ultrafilters.pdf
- https://home.zcu.cz/~blobner/research/Budapest11.pdf

无须以“未认定原创”拒绝登记；本批已经明确这是已知界的证明重建。历史最早来源和 2026 年精确值状态不在本次保证内。

## 6. not-real / unresolved 与最终处置

**not-real：** 每行 C_f 有限不保证其总质量有限，但正文没有作此错误推断；B 每行质量有限不保证尾质量有限，正文反而证明每个尾质量∞；矩形重叠不影响尾误差趋零反证；不同 f 的最终起点可以不同；≤𝔟 不要求变换单射；Bell 外引已明示，不能指控成未声明的循环或假设债。

**unresolved（范围外）：** 𝔭<𝔟 情形的精确 p(I_h)、后续文献状态与2020 thesis同名定义，正文正确留为后续核验；不是当前区间证明的未付前提。

**处置：** r1 不批准。保留本报告全部已核数学，修唯一元数据缺陷并重绑两边后给新 freeze。新一轮可复用未变且已核的数学正文，重点重核对象模型/assumptions、受影响 endpoint pins 与冻结清单；不能用本次 changes-required 当成数学上界被否定。
