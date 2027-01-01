# 方向A：当前生产接续

用户已要求本地直接开工并完成A真实剩余队列。先读START_HERE.md、RUN_A.md；按RUN_A查生产status，生成并分段阅读现行Main方法。B不启动。

数据库固定为research/A_rolling/state/knowledge.sqlite。按实时status与实际未完成现场接续，保留现场并按RUN_A恢复，移动后重新生成当前路径的packet；Review使用标准packets/review/。不初始化、不重建K0、不重复历史晋升、不把旧会话ID当在线。来源、现行知识及全部已提交归档均在数据库中，通过knowledge.py查询，不为包外历史文件停工。

Research/Review使用宿主真实独立上下文，两席首读先看原文并锁定判断，再读取当前知识，Review最后看Research稿。完整阅读正文与全部已采评论，区分主体、阶段、时间、事实声称与推断，主动找支持和反证，同时检查遗漏与越界。实际模型、会话、派工和交付如实记录。不能用同一上下文换角色冒称独立复核。

Main实质核查后顺序提交并读回，每次只一人写库。按RUN_A加载研究方法、刷新现行知识、保存快照与导出。只在status.coverage.done为true时报告全量完成；额度或宿主中断要保留具体节点与剩余量，后续接续。本包没有Git工作区，按宿主实际方式保存，不要求GitHub Token。
