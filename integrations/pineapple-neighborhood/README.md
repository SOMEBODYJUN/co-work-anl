# 菠萝之王 · 家门口五景运行模块

本目录承接已确认的[像素美术方向](../../docs/pineapple-city/art-phase-2-9/README.md)，实际交付边界见[0.3.0范围](../../docs/pineapple-0.3.0-scope.md)。本轮制作小屋、信箱门厅、楼后连廊、银杏小径、转角皮球院五个地点。远期世界目录用于扩展规划，不代表对应地图已经制作。

## 装配和职责

沿仓库原有桌宠配方装配，顺序是固定上游 `4ce34b1`、`maodie.patch`、`neighborhood.patch`，随后复制校验过的桌宠、经典世界及本目录资源。不要用上游原版替代，也不要把临时构建目录作为源码提交。

```sh
python integrations/prepare.py maodie --dest .state/neighborhood-release --build frontend
```

生成的源码位于 `.state/neighborhood-release/maodie`。原生安装包使用同一配方的 `--build native`；Windows 工具链、升级验证和产物由[工作流](../../.github/workflows/pineapple-windows.yml)执行。Windows 安装说明见[此处](../../docs/pineapple-windows.md)。

| 文件 | 负责的契约 |
| --- | --- |
| `src/neighborhood/catalog.ts` | 原设计的目标、能力与动作 ID 对应关系 |
| `src/neighborhood/state.ts` | 五景数据、时钟、身份和存档验证 |
| `src/neighborhood/map.ts` | 地点、障碍、操作站位、连接和接近判断 |
| `src/neighborhood/actions.ts` | 动作菜单及原子状态提交；失败不消耗物品或留下半次操作 |
| `src/neighborhood/court.ts` | 硬软球、器材、门、底销及球院限制 |
| `src/neighborhood/contest.ts` | 近场竞技、临时犬控制与收场交还 |
| `src/neighborhood/simulation.ts` | 固定步进、输入、主人与犬移动、动作接触时刻 |
| `src/neighborhood/render.ts` | 图集播放、物态外观、层次与接触显示 |
| `src/neighborhood/session.ts` | 画布生命周期、暂停、窗口、保存和恢复 |
| `assets/atlas.json` | 运行纹理、矩形、脚锚/接触锚、动作序列和逐帧时长 |
| `scripts/neighborhood-smoke.cjs` | 浏览器与原生界面的普通输入验收 |

`prepare.py` 对运行目录使用显式源码清单和图集校验；增加模块时同步更新收集边界。源图、编译工具与裁切记录放在 [`artwork/pineapple/neighborhood-0.3.0`](../../artwork/pineapple/neighborhood-0.3.0)，不能把评审大图直接当作可交互场景。

## 运行约束

- 默认世界入口进入五景，暂停菜单保留经典 0.2 世界回访。经典地图自己的位置、生活状态与待清理物保留；五景数据放在原存档的 `neighborhood` 字段内。不要把未知新版本静默重置后覆盖原文件。
- 主人是常规控制对象；菠萝自主活动、跟随或在约定处等待。近场竞技才临时控制犬，收场后恢复主人。接触、交接和数量变化经动作时刻提交，不能只播放成功提示。
- 游戏一天对应 14,400 有效运行秒。暂停、失焦、聊天和关闭不推进模拟；恢复时不补算离线时间，也不继续残留按键。
- 菠萝两侧耳斑分别制作，不能用水平翻转生成相反方向。牵绳使用手锚与颈环锚；动作切换保持角色尺寸和脚底基准。
- 场景连接需要实际走到入口并满足门或同行条件。物品保持唯一归属；水、粮、器材和试借账要能保存，拒绝操作不应改变原状态。

## 验收与接续

维护[验收记录](../../docs/pineapple-0.3.0-acceptance.md)，分别写明局部机制、普通输入、临时 Windows 安装和用户本人电脑的结果。目录完整、单元测试通过或有截图，均不能单独替代完整安装与操作验收。

每次交付核对上游、两层补丁、运行源码、图集和构建输入摘要。程序或资源变更后重新构建；仅修改测试脚本时，也要说明复验是否使用同一份安装器字节。进度和下一步写入[工作记录](../../docs/pineapple-world-work-log.md)，并及时提交推送。
