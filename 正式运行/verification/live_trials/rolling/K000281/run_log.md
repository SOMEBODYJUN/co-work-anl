# K000281 的派工与复核记录

Main 由宿主在 /root/formal_blank_rolling_main 启动，父任务确认配置 gpt-6.3-astra、ultra、fork_turns=none。两次独立派工均不复制对话，模型沿用父配置。宿主提供会话路径，不公开具体部署标识。首读交付后分别续派原席位。下表使用命令时钟 UTC，列的是派发前后或收悉时的观测，不用于比较研究耗时。

|席位|阶段|事件|记录时间|
|---|---|---|---|
|research|first_read|spawn_agent|2027-01-01T08:10:47.292901+00:00|
|research|first_read|delivery_received|2027-01-01T08:13:17.452880+00:00|
|research|context|followup_task_queued|2027-01-01T08:13:17.555690+00:00|
|research|configuration_confirmation|host_parent_confirmation|2027-01-01T08:14:10.993946+00:00|
|research|context|delivery_received|2027-01-01T08:23:37.654798+00:00|
|review|first_read|spawn_agent|2027-01-01T08:23:48.152618+00:00|
|review|first_read|delivery_received|2027-01-01T08:26:11.460731+00:00|
|review|context|followup_task_queued|2027-01-01T08:26:15.463603+00:00|
|review|context|delivery_received|2027-01-01T08:38:22.293537+00:00|

研究和复核分别使用 packets/research-1 及 packets/review，原 packets/research 未派用。输入、续派和交付物摘要见同目录 dispatch.jsonl。两席独立首读均原样嵌入后续正式稿，原稿和论文按交付文件存入轮次。主控的实质核查在 main_review.md，提交后还会追加读回和交接。各席 reads.jsonl 只记录返回过的查询。

以下是提交前留存内容的校验值。正文不包含后续追加部分。

- dispatch.jsonl 7997 字节，SHA-256 为 346c0c7880a3a6f024d1f08de1bd8094704b35f1c60c10e62ef443e31a179b93
- research.reads.jsonl 62753 字节，SHA-256 为 341242b25ca250fce5f399f00473fe8b056325e85f7e7c6b6cfdc0726878e1b7
- review.reads.jsonl 60583 字节，SHA-256 为 ef9dafe5343bdafbff63c814d83d9bf45959c9a6b9fa1a7f77c9d1744e54ca5c
- main.reads.jsonl 46705 字节，SHA-256 为 62e887ccfb3e44fbec96d0abf4ef8b36e87014baa832e7a0f41d12db90cf139a
- main_review.md 21852 字节，SHA-256 为 51201684dd74094ab0e8be3d310bc603e2114fd72efc236511c117d7290cd850
