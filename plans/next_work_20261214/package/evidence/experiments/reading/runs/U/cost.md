# U 席实际投入

执行者 `/root/design_b2_reader_u`。依调度及共享说明记为 gpt-6.3-astra / ultra，独立上下文，fork_turns=none，未在运行时另行验证服务端型号。任务期间无主审答案、补篇、质疑或救援。收到了指定背景、阅读顺序、允许路径、席号和预算。研究背景知情，未给当前题答案。未开子席，未检索网络、语料库或其他实验结果。

## 读取范围与命令

令 N=/workspace/scratch/bb2fd09e0337/next_phase_design_20261214，V=/workspace/scratch/bb2fd09e0337/review_workspace，R=$V/input/repository。共15次 functions.exec，各封装1次 exec_command，按下列调用计，含本文件写入与校验。未计 shell 内部 cd、变量赋值等为额外调用。

1. 在 N 下 cat SHARED_CONTEXT_v1.md BATCH1_SYNTHESIS.md。
2. wc -lc 核查下列6个共同文件长度。
3. cat R/AGENTS.md 与 R/prompts/CURRENT_DECISIONS.md。
4. sed -n '1,160p' R/research/knowledge_transfer/01_研究认知传承.md。
5. 同文件 sed -n '161,332p'。
6. cat R/research/knowledge_transfer/02_历轮研究认识与修正.md。
7. sed -n '1,136p' V/output/A_B_Review_20261214.md。
8. 同文件 sed -n '137,272p' 并 cat V/output/ROOT_EVIDENCE_NOTES.md。
9. 在 N/batch1_probe 下 cat reader/case_packet.md reader/S.md。公共单有“七个文件”一语，依调度读取六个具名共同原件和两份共享说明，上述背景与任务文件全部通读。
10. 在 N/batch1_probe/reader 下 python3 -B run.py U show 1。
11. 同处 python3 -B run.py U lock 1，here-document END_1 原样写稿。
12. 同处 python3 -B run.py U show 2。
13. 同处 python3 -B run.py U lock 2，here-document END_2 原样写稿。
14. 在 N/batch1_probe 下 sha256sum runs/U/* 与 date -u，核实两份稿与锁稿哈希一致。
15. 同处 set -C 保护写入，cat here-document 写 runs/U/cost.md，追加 date -u 生成的记录截止时间，并执行 sha256sum runs/U/cost.md。

## 展示与锁定

|波|完整阅读|展示次数|脚本展示字符|答卷字符|首次展示至锁定 UTC（2026-12-14）|秒|
|---|---|---:|---:|---:|---|---:|
|1|XH-46433E12F2、XH-FD3D463485，含标题、正文、所示元数据，后者评论0001至0030|1|4775|1946|17:27:17.780071 至 17:28:05.033795|47.253724|
|2|XH-C6B2C3E162（仅标题、所示元数据、评论0001至0030，无正文内容）、ZH-4EAE62905F（标题、元数据、正文及更新）|1|4276|2154|17:28:08.458975 至 17:29:03.318319|54.859344|

全程未截断、未超额，无意外接触，未二次展示或补读。第二波使用上下文中的首波材料与首稿。未展示的图片和回复未读。展示次数不代表理解次数。实测两波合计102.113068秒，含等待，波间3.425180秒另计。入场背景阅读有独立的前9次调用，未单独定时。末次锁定后核验和记录时间另计，自17:29:03.318319 UTC 起至下行。tokens=null，money=null。
成本记录截止 2026-12-14T17:29:30.101043554Z
