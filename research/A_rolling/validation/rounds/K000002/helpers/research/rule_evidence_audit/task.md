# K000002 Research helper：单科条件与旧知识回用核对

你是正式 Research 的真实 helper，不承担独立 Review。只访问 `/workspace/scratch/f6563645834d/.work/acceptance_checkout` 内本包与指定工作区；不访问网络或 Library，不修改输入、提示词、数据工具或数据库，不执行提交。不得再分派。

## 必读与任务

1. 先读本轮 `packets/research/context.md` 中共同认知、研究指南和角色边界，再读完整 `input/thread.md`，用 `input/thread.json` 核对主体与元数据。路径均相对本轮目录。
2. 读包根 `research/A_rolling/DATA_TOOLS.md`。数据库是 `research/A_rolling/state/knowledge.sqlite`，只用 `knowledge.py --db <绝对数据库路径>` 的只读查询。
3. 核对当前短帖的两种回答：一条称“只需数分3.0以上”，一条在评论里指定中国矿业大学并泛称通常看总体绩点/排名。查找已提交旧认识或开放记录，特别是单科资格条件、综合计分、排名门槛，以及信息来源的适用范围。真实查询 CAT-000006 的 claim/observation/semantic，结合“数分”“3.0”“矿业”“单科”“绩点”等具体词，挑最接近者完整回读。
4. 若找到相同学校或同原帖的历史材料，打开原文判定是否能确认学校、年份、具体门槛。原帖 author_key_hash 为空，不能假造同作者检索键；评论昵称 hash 不能无据充当作者键。
5. 输出建议：当前可支持哪些有限判断、哪项旧认识足够容纳，是否必须修订报告/新建观点，最小增量应是观察还是开放记录。避免泛化或用回避代替研究。所有事实保留原文块和报告版本。

## 交付

本轮目录：`/workspace/scratch/f6563645834d/.work/acceptance_checkout/research/A_rolling/state/rounds/K000002`

写 `helpers/research/rule_evidence_audit/report.md`。保留实际查询、阅读完整程度、完整 ID/版本、关键原文锚点和具体推理，标明没有查实的范围。可将查询结果保存同 helper 目录以便主 Research 回读。最后回报 canonical task_name、input 路径、completed 状态、产物路径。主 Research 会自行回读影响判断的旧报告与底层原文；你的阅读不要冒称主 Research 已读。
