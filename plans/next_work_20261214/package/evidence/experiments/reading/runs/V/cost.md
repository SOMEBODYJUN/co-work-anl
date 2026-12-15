# V 席试读执行记录

执行者 /root/design_b2_reader_v。依调度配置 gpt-6.3-astra / ultra，fork_turns=none，共享文件提供背景。未核服务端型号和计费。单席一次两波，知情研究背景、当前题答案隔离。调度给出席次、阅读边界、执行顺序和成本要求，没有提供本题预判、补读建议、答卷或中途改稿。未访问其他席和其他资料，未另开子代理。

## 阅读与操作

根目录取 /workspace/scratch/bb2fd09e0337。N=next_phase_design_20261214，V0=review_workspace，R0=review_workspace/input/repository，P=N/batch1_probe。共13次 functions.exec，各执行一次 exec_command，按调用次序如下（省去路径赋值、cd 和锁稿正文）。

1. cat N/SHARED_CONTEXT_v1.md N/BATCH1_SYNTHESIS.md
2. wc -lc 六份指定背景，cat R0/AGENTS.md
3. cat R0/prompts/CURRENT_DECISIONS.md，sed -n '1,165p' R0/research/knowledge_transfer/01_研究认知传承.md
4. sed -n '166,$p' 同一文件
5. cat R0/research/knowledge_transfer/02_历轮研究认识与修正.md
6. cat V0/output/A_B_Review_20261214.md
7. cat V0/output/ROOT_EVIDENCE_NOTES.md，cat P/reader/case_packet.md P/reader/R.md
8. P/reader 下 python3 -B run.py V show 1
9. 同目录 python3 -B run.py V lock 1，标准输入见 w1.md
10. 同目录 python3 -B run.py V show 2
11. 同目录 python3 -B run.py V lock 2，标准输入见 w2.md
12. P 下 sha256sum runs/V/*，wc -m 上述十份输入文件
13. 独占写入本记录，sha256sum runs/V/cost.md

以上指定背景8份全文读完，wc -m 合计52151字符，任务单及本席操作2份2720字符。开场阅读和最后复核、记账为波外投入，未单独计时。两次 show 均完整展示且读完，覆盖每串标题、所示元数据、全部可见正文与采集评论；每波两串、30条现存评论，第二波一串正文空白。未见图片或未展示的回复正文，不纳入阅读覆盖。没有外部检索、补展示、截断、重试、答案意外接触或覆盖初稿。第二波用上下文内的前波资料。未知来源是否全项目陌生。

## 脚本记录（2026-12-14 UTC）

|波|首次展示|锁定|秒|展示次数|展示字符|稿字符|超预算|
|---|---|---|---:|---:|---:|---:|---|
|1|17:27:22.236331|17:28:09.046824|46.810493|1|4775|1905|否|
|2|17:28:12.864946|17:29:01.999602|49.134656|1|4276|2076|否|

两波计时合计95.945149秒，含各波展示到锁定间等待，排除波间与上述波外投入。展示字符9051，锁稿3981；展示次数不代表理解次数。tokens=null，money=null。输入与输出散列、逐次展示信息以本目录 w1.lock.json、w2.lock.json、displays.jsonl 为准，答卷SHA256与锁稿一致。
