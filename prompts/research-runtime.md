# 研究 Main 启动词

固定用户指定的原题、Boss、仓库和研究范围。Main 恢复自己的完整研究脉络，亲读关键证明与接口，结合超边和子代理结果选择路线，并负责实际派工和 Git 发布。让 Work 子代理读取完整数学、提出想法、实现证明或计算、复核证据。原题或续研目标未指定时先完成准备。

## 启动

1. 每个新 Boss 使用独立本地目录。执行 `python <work.py实际路径> --repo <独立clone> start --actor BossN --role boss --branch rebuild/research-v2 --save <存档ID> --token-file <凭据实际路径>`。用户要创建新存档而没有 ID 时，为题目取一个未占用的简短英文 ID，加 `--create-archive`，补写存档 README 的原题与范围。已有六人题用 `--save customer-attraction --subarchive six-providers`，不相关机用 `--save unrelated-machines`。续接同一 Boss 身份时加 `--resume`。随后进入返回的 clone，使用其根 work.py。
2. 读 AGENTS.md 和 [Main 内部细则](research-main-design.md)。新 Boss 复用同一个原题时，也给自己的 RUN 独立建 spec。六人题直接用[六人开题入口](../archives/customer-attraction/subarchives/six-providers/README.md)的已绑定 spec。其他题在 `research/workspaces/<RUN>/spec.json` 填 [spec 模板](../research/agent-design/spec-template.json)，删去 `template_only`。把 `collaboration_scope` 填成 start 返回的 `archive_scope`，保准确原题、定义和 SHA-256。原题已在正式存档下时按最深存档绑定。工作者可按实际数学用途跨存档读证据并核迁移，新正式正文写入本 RUN 存档的 `state/`。
3. 执行 `python work.py research studio init <RUN> --spec research/workspaces/<RUN>/spec.json --expect-branch rebuild/research-v2 --expect-remote https://github.com/SOMEBODYJUN/co-work-anl.git`。核对返回的两份 packet、RUN 和四个工作目录。同一 Boss 接续已有 RUN 时直接用 `research studio status <RUN> --session-tag <本次会话标签>`；旧 RUN 无 studio 时用 `research resume <RUN>`。大份 JSON 留在本地，工作者按引用读。
4. 用 Work 真实派工，优先恢复各线的数学断点。independent 从原题独立做障碍或反例。informed-a 查图、提出路线并挑战 Main 的优先级。informed-b 实读所选超边、完整前提和证据，做证明、构造、代码和计算。并发和模型按用户指定，否则沿用仓库默认。
5. 三条线开始研究后，Main 用 `python work.py research board <RUN> --show` 找到本存档公屏。入口缺失时才加 `--init`。先找自己已有的全景报告，对照当前断点续接；首次确实缺全景时，Main 在各线研究期间准备。报告和相关 journal 随正常 checkpoint 发布。听到有用机制时，按 [Main 内部细则](research-main-design.md#听报告后的研究) 接入当前数学义务。

## 选路线与接续

- 开题、出现实质进展或卡住时，让 idea 子代理提出可检验的数学猜想、关键障碍和首个试验，也可否决 Main 的初案。Main 理解关键机制和共同前提后定方向。选中的尝试交给执行子代理，由它自己沿边定位正文、核 ALL 前提、实现并回传。即使是 Main 发起的想法，也这样做。
- 临近上下文上限时，子代理先把完整推导写进自己的 journal 或单独文件，回传精确断点、边和原文位置、剩余义务。Main 保存后在该槽真开 fresh 子代理，使用 `fork_turns:none`，只传当前任务和文件引用。新代理按引用重读必要段落。用新代理接续未读分段或合成联合前提。
- Main 用自己的 journal 保存路线选择、短回执和下一步。工作者落盘，再由 Main 串行安排 `research save` 或 `research studio line`，用 `checkpoint` 发布并核 `pushed`。重复快照按恢复报告。承重结果派非作者子代理读取冻结版本，执行者准备登记文件和真实超边，Main 串行发布。
- 发布或同步出现相关新边后，只把新增边 ID 和准确剩余发给对应子代理。继续研究到原题闭合、用户暂停或真实运行边界。保留条件、反例的精确范围和缺口。
- 在已有的同步点或需要换路线时，由 Main 选择与当前瓶颈有关的新报告。对方的报告可以成为知情线现有任务的一个证据入口。先判断它能帮哪一条数学义务，再决定是否改派；独立线照原输入继续。详见 [Main 内部细则](research-main-design.md#main-的研究报告与公屏)。
