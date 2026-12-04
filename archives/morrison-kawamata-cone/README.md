# Complete Morrison–Kawamata Cone Conjecture

主问题 **MKC-ULTIMATE**：任意维数复射影 klt Calabi–Yau 对的绝对与相对 nef、movable 锥猜想，以及相应模型和收缩的有限性。当前状态：**OPEN；未达到 PASS**。

- [固定原始任务](state/mission_original.md)与[精确定义及版本差别](state/definitions.md)。
- [WKM 超边研究地图](WKM_HYPEREDGE_MAP.html)：可交互查看已有超边、适用范围和未付前提，也可试算哪些证明能接通子类或全范围路线。页面基于所注明的仓库快照，可下载后用浏览器打开。
- [WKM 研究公屏](board/README.md)：只属于这个存档，记录 Main 的数学家式研究报告和 Boss 之间的路线交流。其他存档使用自己的 `board/`。
- [路线 DAG 与有限验收](ROUTE_DAG_ANALYSIS.md)：把直接入主命题的边按全范围条件桥、已闭合子类和局部有限检查路线分层，列出每个假设成立后的下一跳与失败判定。
- [Boss4 超边合成研究提示词](prompts/boss4-hyperedge-focus.md)：从图上的共同前提选择数学接口，继续攻主命题。
- [Boss4 路线冲刺提示词](prompts/boss4-route-sprint.md)：按路线 DAG 优先攻三维外端、高维端点和全范围条件输入，同时保留自由改道和持续运行。
- [本轮结论与证明障碍](state/research_status.md)、[文献与方法地图](state/literature_and_strategy.md)。
- [WKM 研究断点与三位 Pro 的起点](FRONTIER_REVIEW.md)：核对三组最新成果的范围，记录三维 A 的待复核合成，以及相对提升和高维非大端点的具体任务。
- [三维秩二合成证明与接续点](state/rank_two_threefold_cone_synthesis.md)：把绝对 A 的效性输入缩到有界轴，证明固定源收缩分类，并区分无限数值群的完成分支与有限群的两个未付端点。
- [已完成的抽象引理及反例检验](state/cone_obstructions_and_lifting.md)；这些是辅助结果，不是主猜想的证明。
- [2026 年构造性结果与有界极化路线](state/constructibility_addendum.md)：有限系数格和伴随公式给出精确的绝对条件有限性，统一极化次数界仍未证明。
- [已有 Boss 的恢复与持续研究入口](prompts/pro-loop.md)。首次开工作室用 [新 RUN 启动示例](prompts/pro-start.md)和[新 RUN spec](research-spec.json)。

## 子题与既有稿件

[相对维数 ≤2 的 movable 专题](subarchives/relative-movable-rel2/README.md)作为受限子题关联旧档。旧稿的规范正文继续保存在 `archives/relative-mk-cone`，以保留原引用、冻结字节及工作室恢复路径；这里没有复制或静默迁移旧数学。准确父子关系见 [archive_relations.json](archive_relations.json)。

旧题即使成立，也只处理 terminal、相对维数 ≤2 的 movable 结论，不能使本主问题结题。其既有内部复核记录与本轮新结果分别保存。

## 完成条件

只有全范围 A、B、C 同时得到严格证明，且定义与范围差别全部交代，才是 PASS。资料齐备、推送成功、局部引理、条件提升或某类高维纤维成立均不构成完成。全猜想未解决时保存精确已证结果和未付义务，继续从全范围目标选择下一项实际数学工作；实际会话中断不记为完成。
