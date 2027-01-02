# 首轮执行与真实断点

2027-01-02，本会话的根负责人和 GPT-6.3 Astra ultra 团队直接读取本次原件，完成三种格式的局部创作，再实际领取任务、回传、组合、改版，并让另一名代理续读下一窗口。下面保存原创结果与可恢复状态。回放脚本只验证这些已写好的结果，不会重新读书、理解原件或自行启动模型。

## 这一趟做了什么

| 任务 | 实际输入 | 回存与下一步 |
| --- | --- | --- |
| `pilot-a-market` | 《北派》`u2:p1-10`，原行73–82 | [a-market.json](a-market.json)：摊位资格和三种交易入口。 |
| `pilot-a-watch` | 《密道》`u5:p1-3` | [a-watch.json](a-watch.json)：守夜岗位、照明和目击范围。 |
| `pilot-a-water` | 《墓葬下》物理72、76页，整页目视，印刷666/670 | [a-water.json](a-water.json)：图3-5与后文关联，三水位、侧廊、回访和出口。 |
| `pilot-b-return` | 上述三卡由依赖收据自动进入上下文 | [b-return.json](b-return.json)：组合成原创“回水簿”，同时真正派生一单C。 |
| `pilot-c-return` | B 的规则与三处空间 | [c-return.json](c-return.json)：保留v1，新增v2，补无狗、缺电池、离线、物品移交和多人规则；明确提出布局缺口。 |
| `read-closing` | 《北派》`u2:p11-22` | [接续结果](../continuation/read-closing.json)：闭市窗口，引用前一位的市场卡。 |
| `read-watch` | 《密道》`u5:p4-11` | [接续结果](../continuation/read-watch.json)：灯照范围与错位阴影，引用前一位的夜班卡。 |
| `read-wind` | 《墓葬下》物理73页，整页目视，印刷667 | [接续结果](../continuation/read-wind.json)：变风判断，引用水院卡。 |

三份书完整扫描了结构，以上是局部阅读范围，未称通读。小说情节和人物没有照搬，设计都是本包原创。PDF72、73、76以外的页仍未在本批阅读；从页图提取的关系也不冒充已经建好的关卡。

当前快照包含 **3来源、6条Knowledge、8个Design版本（7个当前版本）、31任务**。8已完成、9可领取、14等前置，0在办租约。下一张优先任务是 `instance`，先把实际结构实例与地图锚点、派单条件定清，再接 `clue`、`trade`、`cast` 和布局。首个建设前包取回水簿三处；F1供饭廊只保留为独立净空校准，见 [任务树](../tasks.json)。

## 新会话恢复

先读根 `AGENTS.md`、[共同上下文](../CONTEXT.md)、[主流程](../README.md)和 [SPEC](../SPEC.md)。**从下面的快照恢复，不要把新建初始队列当成现有断点。**

```bash
python minecraft/tools/studio.py --db .state/studio-v1/resumed.sqlite3 restore minecraft/design/studio-v1/pilot/checkpoint.json
python minecraft/tools/studio.py --db .state/studio-v1/resumed.sqlite3 status
python minecraft/tools/studio.py --db .state/studio-v1/resumed.sqlite3 context instance
python minecraft/tools/studio.py --db .state/studio-v1/resumed.sqlite3 progress src-beipai
```

`restore` 只接受空库，已有恢复库直接用 `status`。一次交班只让一个数据库继续派单。阅读下一段前按 [原件接入](../SOURCES.md) 匹配本次上传文件摘要。原件不随Git复制；即使下次缺原件，现有原创设计、收据和不依赖原件的任务仍可继续。

《北派》本单元下一未读 `u2:p23`，《密道》下一未读 `u5:p12`，高延本轮已看72、73、76页，74/75仍可读；不要把这几页算成连续76页已读。阅读任务按实际可用段数确定终点。

## 验证了什么

[run.json](run.json) 是本次操作的脱敏收据与状态摘要；[checkpoint.json](checkpoint.json) 是可恢复全量设计状态。已检查：依赖产物进入后续上下文、重复回传幂等、阅读窗口相交拒绝且整单回滚、明确缺口只入队一次、旧新版本保留、快照恢复后卡片/队列/收据一致、无活租约泄出。再恢复一个新库导出，应得到相同快照摘要。

如需验证已保存包的协议回放，在**不存在的新目录**执行：

```bash
python minecraft/tools/replay_studio_pilot.py --output .state/studio-v1/replay-check --continuation
python -B -m unittest discover -s minecraft/tests -v
```

本次完整回归42项通过；其中工作台10项，原件读取6项。回放文件不生成游戏内容，不调用付费接口。当前 MC 代码、模型与存档未改，本批也没有新启动游戏；下一阶段的真实建筑、战斗、犬寻路和Windows整合包另按施工与实机测试推进。
