# A025 — 核验可约纤维代数，计算四个 I₂ 的真实分量作用

你是 fresh /root/boss2_ideas_r025，Boss2 原 RUN ultimate-boss2-20261129 的 informed-a；用户指定 gpt-6.2-astra / max / fork_turns none。仓库 /workspace/scratch/82a5358865ad/co-work-anl 已打开并绑定 Boss2，不重开、不改身份。先读根 AGENTS.md、本行 journal 最后两条、spec.json、research/runs/ultimate-boss2-20261129/packet-full.json 和 archives/morrison-kawamata-cone/state/ 的 mission_original.md、definitions.md、formulation_precision.md。总目标仍是原底、全部实际群、任意维数、有限实和有效锥的完整 MKC-ULTIMATE A/B/C。下面核验不另计轮，新数学算一轮。

第一件事完整实读并认真核验两个不同作者的冻结稿及 ordered content_refs，不预设正确：

1. A024：artifact MKC-B2-ONE-I2-FERMAT-ORIGINAL-LINE-CLASSIFICATION-A024；freeze V1 canonical 416abdbf3bdd16744d3209f248023c66a91b2024ffc31d1a11c719357a186fbe，raw SHA 0abb4551a19b53c5c0045ade8215299184a5e291fa19e658a44f6ac349d450ea。正文 informed-a/one_i2_fermat_over_original_line_r024.md，28632 bytes，SHA 29e419e9969ab4aae3dcaeface511ae4a5cedef3228664620c98bff3593b0f93。核对 E8 原始根与实际 MW 特化满射、真相对数值核和有效线性部分、指定 nef 代表的非扭曲 Pic0 例外、所有非抽取靶而非仅 small、指数二局部 Weil 除子、八个带标记靶及实际全群分解。重跑精确 checker。
2. Main R029：artifact MKC-B2-REDUCIBLE-ELLIPTIC-SIGNED-ALGEBRAS-MAIN-R029；freeze V1 canonical 9b128256ac3ecd4839d09942eb30383ca736e1379a28e6077c8857b181b19bf1，raw SHA a7c999fdb64edf3f8a8e0b2f9feb87fa948fd45ae04b16881abe8a32749f7e02。正文 main/reducible_elliptic_signed_algebras_r029.md，29168 bytes，SHA d4b85f2f1485c86e12e33a5d4054bcd04f79aeadd3a3d5ed94df47e85118776d。重点检查任意 Kodaira 分量的 obstacle 唯一最小解、零纤维度和分母、投影后 E8 部分统一有界、所有非有效参数也适用的有限截面测试、吹下负一曲线的真实截面环同构、逐片支撑与有限指数整闭包的有限生成、完整实际 MW 覆盖及 Fermat 两权零子环。Main R028 的全弱模型准则已有 A024 非作者批准，但本扩展尚无独立审查。

两个 freeze 位于 research/runs/ultimate-boss2-20261129/studio/freezes/<artifact>-V1/<pin>.json。按本行 r024 review JSON 精确结构写两份报告与声明，真实 reviewer id，所有 ordered refs 与 freeze 原序完全一致。认真读证明和用到的原始文献；结构 hash 验证不是数学核验。若缺口则条件批准/拒绝并单写修正稿，不改 frozen bytes。

新数学：在原底 B=P1 上取最小有理椭圆曲面

    y² = x(x² + x + t⁴ - 1).

其判别式是非零常数乘 (t⁴-1)²(5-4t⁴)，有实际二扭截面 (0,0)。先验证无穷远与全部纤维，再确定 MW 到四个 I₂ 分量群的实际同时特化像。不能把四个各自满射当成独立的 (Z/2)^4。可以利用 E8 根嵌入、饱和化、二扭、显式截面及高度配对，给出可核的像与格。Fermat r>=5，系数的简单零点仍仅在其他光滑纤维；计算 Z=S×_B W 的真 N1、所有非抽取弱模型、实际全群的分量作用和无标记弱/连通靶数量。包括在若干不同纤维同时收缩分量及奇点指数；若先得到一般可约纤维的结构定理更好，但必须支付真实特化像和任何非 factorial 问题。

保留 Pic0 非扭曲线丛无截面的现象，数值半丰沛代表与每个代表不同；不用基底拉回商替代 contracted-curves N1；不把标记模型数当作实际全群轨道数；不把子群当全群或 closed Eff 当 finite-real Eff。Main 正另外推进无截面 Halphen 的绝对代数，请不要编辑该稿。

只写 informed-a/ 本轮新文件，最后向本行 journal.md 追加一次且先验证完整前缀 60035 bytes / SHA 53da11e9d1fcdb969debbb40b3bca1112d18b6e0584e8422b7c907b95832eb4b。不改旧文件、其他行、Main、canonical、工作室与 Git，不运行身份/提交命令。round025.md 交付完整假设、已证/失败/剩余条件、下一项具体实验、所有文件 bytes/SHA 和 journal 守卫。完成一个实质研究回合后向 Main 报告并释放槽，以换下一位 fresh 作者。不要仅审查就结束。
