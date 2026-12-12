# 逐篇运行手册
本包运行器只负责源文、队列、历史候选、引用定位、版本与数据投影，不替代模型语义阅读。默认数据库是本次V3独立试验覆盖层；旧V12数据不被修改。需要Python 3标准库，不需联网。
## 新Chat如何执行一篇
1. 给新Chat START_HERE.md、PACKET_CONTRACT.md、OPERATION_CARDS.md 和场景适配器。给它当前完整原文/评论（`next`导出的JSON）；不必给全部历史。按难点执行卡片、实际产生JSON包，不是只写阅读计划。
2. 如果新Chat有本地运行权限，可按需调用查询工具。没有权限时外部执行者把查询结果和对应原文回传；没有实际查询结果不能声明检索。Agent负责语义判断。
3. 输出一个UTF-8 JSON。运行器自动定位精确引文并核对对象ID和阅读区间。若重复短语不唯一，改用较长的精确引文或指定occurrence。不需要模型手数偏移。修复错误后提交，再进入下一篇。
## 使用已交付状态
从解压目录执行：
```bash
python runtime/runner.py --db state/knowledge.sqlite status
python runtime/runner.py --db state/knowledge.sqlite next --no-history --out current_input.json
python runtime/runner.py --db state/knowledge.sqlite lookup ZH-1339832528
python runtime/runner.py --db state/knowledge.sqlite find '{"groups":[["华师","华东师范"],["机试","machine"]],"limit":5}'
python runtime/runner.py --db state/knowledge.sqlite search '{"groups":[["华师","华东师范"],["机试","机考"],["预推"]],"window":350,"limit":3}'
python runtime/runner.py --db state/knowledge.sqlite ground current_packet.json --out grounded_packet.json
python runtime/runner.py --db state/knowledge.sqlite commit grounded_packet.json
python runtime/runner.py --db state/knowledge.sqlite export analysis
```
`next`默认按原语料顺序取pending，也可`--source ID`明确处理指定材料。`--no-history`避免首次阅读被历史答案锚定；完成初读后按需lookup/find/search。`find`查当前结构化记录及旧V12候选，`search`查原始正文局部共同出现词组；`year`、`exclude`、`limit`可调，`kinds`可包括comment。匹配是候选，不是身份或规则证明。
重读已提交来源时，保留稳定ID，交完整新版本：
```bash
python runtime/runner.py --db state/knowledge.sqlite commit revised_packet.json --expected-revision 1
```
相同包重复提交幂等；旧版本保留。更新前后应实际重算受影响变量/结果。仅在完整语义研究后提交；队列只代表本次V3已生产的材料，不等过去已研究范围。
## 从空库开始或独立测试
```bash
python runtime/runner.py --db clean.sqlite init --materials test_inputs
python runtime/runner.py --db clean.sqlite next --no-history --out current_input.json
```
若要全语料及旧知识，使用已有原始ZIP及V12库：
```bash
python runtime/runner.py --db clean.sqlite init --corpus college-research-data-20261208.zip --legacy-db Semantic_V12_current_knowledge.sqlite
```
独立方法评测必须用不含历史答案的空库；不要提供本包的试验输出、分数、案例金标或V12同源记录。使用INDEPENDENT_TEST.md。
## 数据输出
analysis中的entities/records是当前知识的原子层；applications为按AP聚合的研究投影，background_observations、behaviors、assessments、claims、inferences、links和open_questions为不同视图。重复值保留列表。derived_metrics为本轮实际风险集等计算，非全市场估计。旧历史是候选层，不与本轮记录自动合计。
