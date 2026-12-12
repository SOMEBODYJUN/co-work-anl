# 中断后的实验与及时保存

本次从远端76c4f4b恢复：primary首读22、independent首读24、M0自纠16、M1看稿回读16，M2尚无。上一轮消息提及的其他本地内容未在远端，不能按已完成使用。

原first保持不可覆盖，现有两稿足够的22篇可开始M2。剩余两篇primary（ZH-6D55B6C893、XH-57FDA29DC3）由新执行者只读原文重新首读，明确attempt=3，然后在自己上下文做M0。不能让新代理回读他人首稿却冒充同上下文M0。

原dev1最后6篇M0暂缺。开发阶段先比较有完整三臂的固定子集，并单列执行批次/原作者；不能因中断替换有利材料。dev1全24篇仍完成语义研究和两稿融合。dev2/holdout计划保留，未到阶段不得读holdout。

及时保存改为：每位执行者每完成两篇（或一个可复用工具/连接实物）即调用现有checkpoint，提交自己的准确路径。使用轻包装：

python3 research/A/20261212_language_study/tools/publish_progress.py --actor <本路名字> -m '具体进展' <精确文件或本人日志目录>

共享clone由原checkpoint写锁串行提交；只对明确的写锁忙短暂重试，不重复不明失败。不得git add整库或提交别人的工作。输出status=pushed及remote_tip才表示远端可恢复；receipt保存在logs/publications/<本人>，下次本人提交带上自己的receipt目录。不要读取其他实验通道内容；Git内部核验不算模型阅读其答案。Main也检查远端和RESUME。
