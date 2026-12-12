# V4运行说明（标准库）
在解压目录：
```bash
python runtime/runner.py status
python runtime/runner.py next --no-history --out current_input.json
python runtime/runner.py find '{"groups":[["具身","实习"],["入职"]],"limit":5}'
python runtime/runner.py search '{"groups":[["东南"],["软件","软专"],["预推免"],["面试"]],"window":500,"year":2026,"limit":5}'
python runtime/discover.py title '[["具身","机器人"],["实习"]]'
python runtime/discover.py neighbours ZH-79D99E2864
python runtime/runner.py ground new_packet.json --out grounded.json
python runtime/runner.py commit grounded.json
python runtime/v4_view.py subject R02P00040
python runtime/v4_view.py export analysis
```
`runner.py`继承V3、验证和提交V3兼容研究包；V4可在record添加normalized、raw_value、event_date等。`discover.py`提供来源候选检索，不做身份确认，不解析匿名作者。`v4_view.py`读当前包+显式关系文件并导出。Agent语义判断仍由实际模型执行，程序不是Agent替代物。
新增可信同人关系：按research/identity_decisions.jsonl示例追加有证据的决定，merge_for_person_view=true仅在同主体充分支持时设置；同一无序端点对最新决定生效。历史映射写history/object_crosswalk.jsonl；项目比较写research/program_groups.jsonl。记录原文证据和具体适用范围。更新旧材料使用`commit revised.json --expected-revision N`，保留旧版本。V4关联侧表是当前决策层，整套历史as-of复现需保存相应侧表快照；原V3归档仍可复现，不声称本版完成全套跨层时态版本管理。
