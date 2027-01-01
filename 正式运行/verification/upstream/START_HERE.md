# 直接交给本地豆包开工

完整解压后，把含本文件、AGENTS.md与RUN_A.md的这一层作为工作目录，向本地主控发：

> 读取AGENTS.md和RUN_A.md，马上从现有生产断点接续方向A。先查status并运行refresh_context.py，分段读完返回的read_now文件，然后按RUN_A实际调度独立Research/Review会话，逐轮研究、复核、提交、读回和保存，直到status.coverage.done为true。不要重新建库、重做K0。先核对当前未完成现场，保留原有工作成果，按实际路径和现行方法重新生成需要派发的packet。中断时保存真实断点后继续，不启动B。

环境：Python 3.10或更新版本，只用标准库；独立模型会话由本地豆包/Agent宿主提供。Python工具本身不调用模型。RUN_A的shell示例可在Bash/WSL执行，或按实际宿主转换等价命令。

生产库：research/A_rolling/state/knowledge.sqlite。原始文章及评论、分类、语义、观点、报告和已提交轮归档均保存在库中。
