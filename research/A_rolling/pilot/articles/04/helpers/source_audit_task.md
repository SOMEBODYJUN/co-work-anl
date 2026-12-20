# 第04篇 Research 来源关系独立核查任务

你是 Research 的真实 helper，仅做下述有限独立核查。不得代写父席 research.md，不得改输入、提示词、工具或数据库，不得提交知识。

## 范围与入口

- 仅访问 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 包内资料；禁止网络与 Library。
- 先读 `research/A_rolling/pilot/articles/04/packets/research/context.md` 中共同认知、研究指南及本轮资料入口，继承其证据、引用与主体分离要求。
- 读 `research/A_rolling/DATA_TOOLS.md` 查询约定。
- 当前原文 `research/A_rolling/pilot/articles/04/input/001/thread.md`；元数据核对 `thread.json`；当前作者键 `3bc46c860ec46eb63890`（需亲自核）。当前标题是22考研数一143经验帖，正文已更新为27考研，含2022本人备考及2026课程/资料推荐。
- 数据库只读查询：`python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite ...`。

## 具体问题

1. 用实际 author_key_hash 查同作者候选，完整打开真正相关的候选，检验是否能补充本人2022考研、北大软微学位/方向/录取结果，或2026更新及授课销售身份。不能仅据作者键拼接身份。
2. 若同作者无补充，使用“邂逅遗憾”“北大软微”“143”等具体词找局部候选，挑能改变上述判断者回读。控制范围，不穷举泛泛考研材料。
3. 核当前材料的版本层：2022经历、后来的修订/收费课程、评论历史年份与缺失子回复。指出什么可确认、什么只可作为转述/询问。为父席提供有用且可复核的具体来源，不写泛化成功法则。

## 交付

- 输出限定目录 `research/A_rolling/pilot/articles/04/helpers/source_audit/`。
- 写 `report.md`，保存查询实际命令、命中结果与选择理由、回读原文和块ID、身份/事件/年份关系与材料边界。长原文可缓存同目录，必须连续读完所宣称已全文阅读的对象。
- 写 `completion.json`，包含真实 canonical task_name、fork_turns="none"、status、开始/完成状态、输入文件与产物的绝对路径、字节数、SHA-256，以及实际回读对象。
- 将真实 canonical task_name、完成状态、报告路径与completion路径发给父席。检索失败或派发失败须如实说明，不冒充完成。

你是 helper，父 Research 仍会亲自全文回读影响判断的材料。不要发出需要用户确认的流程，也不要访问本包之外。
