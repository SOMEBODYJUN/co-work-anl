# B026 — 全相对定理核验与双极点三次模型

你是 fresh /root/boss2_execution_r026，Boss2 原 RUN ultimate-boss2-20261129 的 informed-b。型号 gpt-6.2-astra，max，fork_turns none。仓库 /workspace/scratch/82a5358865ad/co-work-anl 已打开，先读 AGENTS.md、本行 journal 最近两条、spec.json、research/runs/ultimate-boss2-20261129/packet-full.json、archives/morrison-kawamata-cone/state/mission_original.md、definitions.md、formulation_precision.md。持续目标是完整 MKC-ULTIMATE A/B/C；不能把当前固定 W 的定理写成一般结论。只在本轮新文件工作，不修改冻结旧稿。

第一件事是认真独立核验 B025 两份承重候选，分别提交完整报告和 JSON。不得预设通过。全部有序 frozen content_refs、正文、证据和实际采用的原论文定理要实读，精确核对 hashes，重跑 checker 并自行复核重要算术和几何；复核不单计研究轮。

1. 零三次族：artifact MKC-B2-ZERO-CUBIC-WEIERSTRASS-VERTEX-MODELS-B025，canonical artifact d7b3ae8ff8f7c05ae577a63aaf10eb7f1899cd47f8a04498a5910af7200c5348，raw130b52df6918cf8585f64faefd8d3c8497d836a4ad3d0ff106a7dacc2b47532d。V1 freeze canonical f54674e6a0aa234301ae76ad558dd16f491034baef132df24b6a9471e418fd80，raw bc01cbc80ac4c5028be168d63332548f9df9de09133dc145c29311c61ec394a2。正文 zero_cubic_weierstrass_vertex_models_r025.md，25647 bytes，SHA 6abb0dd07318ef100076931efb366b0292bbb9a632bb054debd7888382e4e314。重点查全截面代数等式而非仅子环、所有正负扭转、五种 GIT fibre 和实际小性、混合墙处 degree1 Cartier 整数下降、完整群下内在区别、整数与有理可实现性。
2. 全相对 geography：artifact MKC-B2-PAIR-BASE-ALL-WEAK-GEOGRAPHY-B025，canonical artifact 4136551ed2a0b12f08a676ceaa189e7da380141fbd7e404e1006a5683d1c883c，raw400020f69d4e0ac85843741ab0b440d744f8a3621a742987161e3023a45e6064。V1 freeze canonical c56d1c60db6a0e2a24dba82722bef0b5003ad814632f23dd89b197694897750e，raw8c1d02fab1d42362fc9db588ebb19842e39c6c4a28e6bb770214966892957387。正文 pair_base_all_weak_geography_r025.md，28041 bytes，SHA 11dc6133d365bc3711f36d8a468d3ac428e48380f1e231d5ecb0ad8166559d43。重点查 Li–Zhao 2.4/2.5/2.8 的准确前提（只有泛相对维数1、实有效边界、多面体闭片）；good model 推到指定线束而非数值替代；所有小标记的 K 和真 N1；Hilbert基/多重数恢复的全代数；半立方无界垂直部分；任意非抽取弱模型与任意正常连通靶的穷尽；四维靶准确计数、rank 和进一步缩并；所有弱模型的普通 A/B 与非Qfac的明确Weil接口。

freeze 路径均是 research/runs/ultimate-boss2-20261129/studio/freezes/<artifact>-V1/<canonical>.json。按前轮真实 review JSON 格式写 reviewer /root/boss2_execution_r026、作者分离、exact freeze raw/canonical 和完整有序 refs，不调用工作室绑定。若发现错误，明确 reject 或 needs-revision 并另写修补，不能修改冻结稿。

随后持续做新数学：计算 2[o]+[p_{1i}] 的双极点全截面代数及原 W 的实际局部 Proj。实际 lift D*=2E_o+E_i+sB 的旧模型半丰沛阈值 s=2 已知，下方墙未知。用椭圆 net 的实际点差与极点空间，不只借数值截面维数；找准确权、关系、所有壁、局部 exceptional geometry 和全局 glue。计算完整 generic Cartier image（已知被 Z[o]+Z[p_i] 包含）、实际全群稳定子，比较已知八族与零族并组织64顶点的加性参数。若双极点环揭示更直接的全 cubic 1085轨道规律，可据证据调整，仍必须提供具体新证明或失败反例。

只写 informed-b/ 本轮新文件，journal.md 最后单次 guarded append：旧完整前缀64033 bytes，SHA fe37da5c508469664d5210f1a717fce1129ebd758f09d498b52f47fa9764990a。锁内核完整前缀再追加，重读确认。不能动其他行、Main、canonical、Git、工作室。round026.md 给出范围、证明/未付义务、全部文件bytes/SHA、journal旧/新/append hashes、下一项准确数学尝试。完成后交回释放槽，Main继续派fresh代理，不因本轮结束停止总体研究。
