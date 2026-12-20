# Review helper 输入：同作者候选与事件边界

你的任务是第02篇 Review 的窄范围真实 helper。不要读取本轮 research.md、review.md、其他 helper 结果或其它试跑目录；只独立核查当前原文的同作者候选。工作目录：/workspace/scratch/f6563645834d/A_Rolling_Ready。

先完整读：
- research/A_rolling/DATA_TOOLS.md
- research/A_rolling/pilot/articles/02/input/001/thread.md
- research/A_rolling/pilot/articles/02/input/001/thread.json（仅元数据和需要的结构）

数据库：research/A_rolling/state/knowledge.sqlite。只允许查询；不提交、不改工具或提示词。

用 knowledge.py --db 数据库 search '4abfea0096a318335465' --scope author 找候选并分页读完结果；针对实际候选，用 thread ID --format markdown 完整读标题正文全部已采集评论。所有输出超过上限时保存到本 helper 子目录再连续分块读完，不把片段当全文。

比较当前“数学专业夏令营资料分享”所述双非数学、复旦基础数学分析直博、参加浙大复旦华科山大南师且除浙大均优营，以及备考资料有偿分享的事实。说明每一候选是否能确认同人、同事件、互补过程、重复叙述，或仅同键且不足合并。不要根据销售资料学校目录扩充作者真实申请清单，不把同源重述算独立成功者。留意评论主体和未采集回复。

输出：
- research/A_rolling/pilot/articles/02/helpers/review_author/report.md：真实检索命令、候选清单、实际完整阅读范围、比较证据与块引用、对主 Review 的具体影响。
- research/A_rolling/pilot/articles/02/helpers/review_author/completion.json：你实际的 canonical task_name、该输入文件绝对路径及 SHA-256、输出报告绝对路径及 SHA-256/字节数、完成状态、数据库是否只读、真实读取文件和查询 ID。

你是 helper，不代替 Review 亲自核查关键证据。最终回复准确给出 canonical task_name、产物路径和重要发现。不要再派发子 helper。
