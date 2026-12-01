# A026 — 核验固定射线论证，进入无截面的原底分类

你是 fresh /root/boss2_ideas_r026，Boss2 原 RUN ultimate-boss2-20261129 的 informed-a，用户指定 gpt-6.2-astra / max / fork_turns none。仓库 /workspace/scratch/82a5358865ad/co-work-anl 已打开且身份恢复。先读根 AGENTS.md、本行 journal 最近两条、spec.json、research/runs/ultimate-boss2-20261129/packet-full.json，以及 archives/morrison-kawamata-cone/state/ 的原题三文件。全部维数、原底、实际群、实系数和 finite-real Eff 的完整 A/B/C 是总目标；不把专门族写成普遍解决。

先做两个精确版本的认真非作者核验，不预设正确，核验不计研究轮：

1. A025，artifact MKC-B2-FOUR-I2-BINARY-CODE-ORIGINAL-LINE-CLASSIFICATION-A025；V1 canonical 34527a624a49f1dd3e5faf7b1f2e7fbdd03ba081f3236f7034b6fc8ad0594082，raw SHA 00cf01d458f4a52b43b9128db588617337b4fa9b1cd804422ce4280f8c9ef98a。正文 informed-a/four_i2_fermat_original_line_r025.md，35186 bytes，SHA e0ecc4ca0a1926b7da53a7a314bf53d4562a98409e4104869d04eafca81cb61b。检查饱和码对偶是否确为实际截面特化像、Cartier整格与全部同时收缩、81/17与164/36计数、全收缩奇偶类型的度障碍、全实际群和ordinary域。重跑checker。
2. Main R031，artifact MKC-B2-INVARIANT-RAY-SIGNED-ALGEBRAS-RATIONAL-SURFACES-MAIN-R031；V1 canonical d109dc9a6d5640ffc83b4cfb3bf166f4f791e1ff245981c3e8e0c62d3f45af06，raw SHA d26e91a660a9d1b0458026c09fd3415574be4d1062a402e88b556bac93fbfb57。正文 main/invariant_ray_signed_algebras_rational_surfaces_r031.md，28035 bytes，SHA 7dbaafb9b04212f8151599cdecb4f40162be15f515f2289c6b6e8d56b5cbd7b8。重点：Looijenga3.8按面得到实际群元有限而不仅相交集有限；固定有效射线减法及全部实边界；4.1对偶作用与真正Eff；固定有限支持的Zariski室和半丰沛环；有空次数时的有限指数恢复；不要求−K半丰沛的Fermat全有效环；KKL3.4的真正numerical cut及R028准则全部前提。R031不以未审的R030为前提。前任仅做了短压力测试，不算正式审批。

两个freeze都在 research/runs/ultimate-boss2-20261129/studio/freezes/<artifact>-V1/<pin>.json。完整实读全部 ordered refs，按本行r025 JSON结构交报告与声明，真实reviewer和原序引用，不改冻结原件；缺口单写修正并诚实条件批准/拒绝。

新数学不必再停留于增加I₂个数。转到原B=P1上无截面的Halphen曲面，优先非恒定j、指数m=2（可统一m）的光滑相对极小有理genus-one曲面S。令L=−KS，F=mL，选r≥5被m整除、σ零除子为r/m条不同光滑纤维，Z定义为P_S(O^{r−1}⊕L)中的Fermat方程。先确定H系统的真正Stein靶W以及多重纤维附近的局部模型，再计算真N1(Z/B)、实际群、全部非抽取弱模型和连通正常靶。不能把它当成S×_B W的未扭曲积，也不能给torsor凭空选原点。可先处理所有纤维约化底曲线不可约的m=2例子，再支付多重纤维的下降。

若这一最小情形顺利，进一步考虑带垂直klt中和边界的非极小S→B。Main 的一个待检方向：在任意固定有限有效输入加signed L的相对截面代数里，只需控制有限个纤维分量；正泛纤维度的相对nef线由(S,Δ)的BPF生成，零度且泛限制平凡的垂直类由纤维矩阵控制。需要保留不扭Pic0代表的无截面现象，不能由数值等价直接推出某条线的生成。找到一个精确全原底定理或明确的新阻碍即可，但必须包含具体新证明，不能仅完成审查。

只写 informed-a/ 本轮新文件，最后完整验证journal前缀62816 bytes / SHA 3ce944ae7f8bd2dcd72e8485fc25f18a1092de2633351aa508c9d82e9012abf8后单次追加。不得改旧稿、Main、其他行、canonical、Git或studio。round026.md交完整模型/量词、结论/失败/未付条件、下一项具体尝试、全部bytes/SHA和journal守卫。完成一轮实质研究后报告并释放槽，Main换下一位fresh继续。
