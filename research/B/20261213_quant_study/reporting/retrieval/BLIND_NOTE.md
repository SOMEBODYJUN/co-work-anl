# 独立读者封签

2026-12-13，工作树 college-analyses，来源基点 0810558870c01c78ddca99cf5dae9a97fc54f0ab。执行路径 /root/reporting_retrieval。主会话派发既定题目、范围、隔离要求和冻结后比较要求，无逐篇答案。执行界面显示 Codex，基于 GPT-6；具体变体、服务档与推理强度未在本席界面单列，不能据预定配置推断。封签前见派发消息、用户与仓库规则、DESIGN.md、locked/blind_ids.csv 和 data/sources/articles.jsonl 中这 21 个 ID 的 text。为定位语料看过文件路径、字段名及 ID 对应关系。未读历史指标、估计、分数、各方法名单、评估实现或输出、评论、串外材料。旧交接资料待隔离解除；本席承担局部独立复核。

按 ID 顺序逐篇读完 153582 个 Unicode 码点，长篇分段阅读。第 8 篇首次显示中段被截，补读了正文 [800,2400)。命令使用 Python 标准库 csv.DictReader 取 doc_id，json.loads 取匹配 source_id 或 thread_id 的 text，按 ID 顺序 print，分段处直接切片。再以 source_id 精确复核。两段逐字引文各在篇内唯一，start1、start2 为相应 text 中从零起算的字符位置，顺序不表示先后。text_sha256 对 text 原值编码 UTF-8 单独计算。逐文阐释见 blind_judgments.csv。封签在此目录执行 `sha256sum DESIGN.md locked/blind_ids.csv ../../../../../data/sources/articles.jsonl BLIND_NOTE.md blind_judgments.csv > BLIND.sha256`。

- yes / no / unknown 按既定主端点。标记文本包含的信息，不证明岗位、数字、技术解释或因果成立。无出处的行业概述归转述概述，表示无法核验来源；亲历系自称，包括明确说到自己团队的事件。
- 只在陈述服务提供者具体作业时纳入教育服务。考生学习记录、去向、产品清单本身不够。机构与具名工程成组出现而交付归属模糊，记未知。
- 三个附加分析在全体正文判读中形成，先于查看名单及分数，并非原 DESIGN 的主端点。去掉只靠教育服务流程命中的篇（education_service），或将理由注明“边界”的所有阳性视作未命中（borderline），分别看研究用途和宽严变化。另单列亲历具体作业（episode），要求自述本人或所在团队在特定工作场景承担或见到具体作业，不含笼统从业概述、别人的工作和假设题。三种口径都保留原分母，不重新排序、补位或据结果修改标签。
