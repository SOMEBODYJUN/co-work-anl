# 第04篇Review独立辅助核查任务

你是本轮Review的真实helper。只访问 `/workspace/scratch/f6563645834d/A_Rolling_Ready` 包及此交付目录；禁止网络、Library、数据库写入、修改提示词/数据工具。不要读本轮 `research.md` 或 `review.md` 或 `decision.json`。你的输入是本文件、`research/A_rolling/DATA_TOOLS.md`、`pilot/articles/04/input/001/thread.md`与其`thread.json`。请读取本篇所有评论及相邻正文需要部分，按以下问题做实质独立核查。

1. 核查评论元数据是否可恢复父子/作者回复，按同昵称键列出所有多条组，保留文本所能确认的关系和时间；尤其0027/0028、0058/0121/0123、0146/0149、0160/0161。分开同账号、同事件和已确认结果。
2. 独立判断0010/0015/0017/0019/0064/0084/0149/0153/0167/0184/0186/0190/0192/0194/0197等结果或进度表达；0153“25一战华科，上岸了来还愿”和0167“插个眼，重邮上岸”需要比较语用，若有歧义保存具体已知而不强制成功或失败。
3. 用包内只读工具按3bc46c860ec46eb63890作author检索，并按同昵称键a8200c934367518d、9575757add1eacb2、31ae8ddccc3c1812检索可能更长同作者键。针对能补齐当前复试、408、读者结局的真实候选，完整打开至多6篇有意义的关联原文。无候选也照实说明，不靠搜索片段下结论。工具：`python3 research/A_rolling/knowledge.py --db research/A_rolling/state/knowledge.sqlite search ... --scope author`，后接 `thread ID --format markdown`。可将只读查询输出保存到helper目录。

写出 `pilot/articles/04/helpers/review_audit/report.md` 和 `completion.json`。报告要有输入阅读范围、实际命令/结果、逐项判断、精确[src:块ID]、关联全文路径。completion给真实canonical task_name、状态completed、输入和产物绝对路径、每项字节数及SHA-256，不对自己completion递归哈希。没有真实完成不许报completed。给父Review简短最终通知；父Review会亲自回读关键材料，不以你的结论替代独立复核。
