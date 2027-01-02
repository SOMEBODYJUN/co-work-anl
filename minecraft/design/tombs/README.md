# 菠萝与我 · 北门有一户人家

从河滩回来，菠萝嘴里多了一块门牌。背面压着半枚爪印。沿着湿脚印走到镇口，能看见一片屋顶从退潮后的泥里露出来。门朝下开。

这是拟议的主世界探索线。先让玩家和菠萝在小型砖室中学会辨认彼此的反应，再走到会涨水的岛墓，最后遇见一座分三层埋住的城。其余墓群可在路上偶遇、跳过、从后门进入或留待以后。家只承担整理线索、陈列收藏和照顾菠萝的用途，开局不要求先修完房子。

**已交付的是设计和抽象图验证。** [营地手册](catalog.md)收录 16 套结构、64 个原创墓例。[机器目录](catalog.json)记录房间、相对标高、干路、绳路、危机、狗的任务及每项任务的人手备选。[生成规格](generation-spec.md)给出建造和测试顺序。[查阅台账](research-ledger.md)记录实际查过的小说公开内容、形制和模组授权边界。尚未制作 64 座建筑模板，游戏里也还没有这些墓、机关和探索用具。

## 第一轮下墓

| 先建 | 让玩家自己发现的事 | 需要亲手做的决定 |
|---|---|---|
| F1 灶旁第三碗 | 两套碗筷旁有三份热气，狗对空碗打喷嚏。回头看，第三份蒸汽里有侧脸 | 跟着菠萝去侧廊查灶图，或直接到后室。补上多的一碗会得到陶灶图 |
| N1 井上归潮 | 水库刻度不同。菠萝站到高堤上回望，低岸却露出一段可走的桥 | 趁低潮拿近路藏品，或沿高处先看潮头。没带狗也能观察浮标 |
| P4 北门最后一户 | 一道牵狗的影子走向旧街，菠萝却在另一侧停了下来。回到屋顶才看懂入口的门牌 | 沿北门离开，或回去帮三个住户的门牌找到旧屋。最后一扇小门只影响额外结局 |

三例分别测试视线、环境变化与超大空间的回访。任务物可以补领，完成支线给原创陈设、用品或外观，不把下一个墓的入口锁在战利品里。第一轮回到营地后，陈列品可点开对应地形草图、狗的发现和仍未走过的路。新线索只推荐已有落点的相邻区域。

## 工具约定

下面全是游戏道具。获取方式是营地试用、保险箱补领或探索配方；缺少装备时仍能沿干路返回。洛阳铲的读数只针对生成器埋入虚构结构的标签，不模拟现实土层判读，也不提供现实位置或操作步骤。

| 道具 | 玩家操作与反馈 | 代价与替代 |
|---|---|---|
| 洛阳铲 | 在游戏标有螺纹的小台上使用，随机显出“空响、湿响、重叠”之一及浅、中、深三档之一。结果由同一候选墓的标签和种子固定。叠层可给两个相冲突的回声 | 每座初始有三格墨条，营地免费补充。无标记只回“无记录”，不消耗。只缩小下一座地标的范围，不能透视宝箱和生物。可看入口刻纹或菠萝的停步反应 |
| 绳组 | 在专用游戏锚间展开捷径或留下发亮的方向结。平台、干坡和出口始终保留 | 收回再用，断绳先保人。无绳走坡，狗默认走坡，不用犬绳承重 |
| 遮光灯 | 开、半遮、全遮三档，比较投影和反光；亮光会惊动某些影子 | 遮光减少视距，固定地灯与刻纹仍可辨认方向 |
| 拓印册 | 登记门牌、纹样、相对楼层与亲见路线，页边单独记狗的发现 | 幻象只影响可擦的铅笔层，实体绳结和已确认页不被替换。可回原处重看 |
| 浮标 | 放在指定的水盘，看波纹、刻线和涨落方向 | 每次只显示一个水盘，离开自动收回；实台也有永久水位刻度 |
| 风带 | 挂在带扣立柱上，对照风口、假门、井口与暖区 | 一次一处，移走旧带可复用；观察尘粒、霜纹也能判断 |
| 楔块 | 暂时固定侧门、转台或可移动配重，腾手操作 | 重复使用。离开后机关复位，主路与救援不依赖它 |

## 机器目录读法

- `grammars` 给出 16 个平面与剖面原型。房间代码在整份目录中保持统一作用。S 入、D 道、P 前、M 主、C 棺、X 出、E/L 两侧、N 上廊或后廊、T 专属支室。四坡、分箱、院落这种形制用相应的空间承担功能。具体名称读 `rooms`。
- `tombs` 每个对象是一种固定墓例。每个墓例另有种子变体，镜像和换材质不增加目录计数。`area` 是环境标签，`era/evidence/ref` 关联[依据表](research-ledger.md)。即使标签写“形制”，剧情和尺寸也都是本作自定。
- `dryEdges` 中每两个字母为一条人犬双向干路，`route` 和 `retreat` 是建议游玩顺序。`bypass` 从棺台直达独立撤退线，完全避开入口阶段用过的边。`rope` 另加双向捷径，不参与保底连通。即便把所有绳路、低水路和可选门都去掉，仍需满足下方验证。
- `floorY` 是相对入口地板的有符号高度。正负方向遵循 MC。各专属 T 房均有两个接口。两接口对应 `dryEdges` 中含 T 的边。所有 `pool` 仅作将来内装池资源名，`mc` 是建议采用的机制。
- `action/dog/solo` 是主互动、菠萝的参与及独行替代。`sign/threat/counter` 是前兆、危险和应对。`tool/treasure/variant` 对应建议道具、收获和种子变化。

## 复核方法

在仓库根目录运行以下只读校验。使用 Python 3 标准库。检查的是带有房间角色的边表差异，不将其等同于 64 个数学意义的非同构图。另逐例移去任一干路，确认所有节点仍连接至少一个地表出口。门碰撞、缺氧、绳索、动态水位、存档和真实犬 AI 需要按[生成规格](generation-spec.md)另做实机测试。

```bash
python - <<'PY'
import json
from collections import Counter
from pathlib import Path

root = Path("minecraft/design/tombs")
data = json.loads((root / "catalog.json").read_text(encoding="utf-8"))
assert data["schema"] == 1 and data["status"] == "design"
groups, tombs = data["grammars"], data["tombs"]
by_id = {g["id"]: g for g in groups}
assert len(groups) == 16 and set(by_id) == set("ABCDEFGHIJKLMNOP")
assert len(tombs) == 64 and Counter(t["grammar"] for t in tombs) == Counter({k:4 for k in by_id})
assert {t["id"] for t in tombs} == {k+str(n) for k in by_id for n in range(1,5)}
for field in ("name","pool","setting","action","dog","solo","sign","threat","counter","treasure","mc","variant"):
    assert len({t[field] for t in tombs if t[field].strip()}) == 64, field
def steps(path):
    return {frozenset(pair) for pair in zip(path, path[1:])}
graphs = set()
for t in tombs:
    g = by_id[t["grammar"]]
    assert t["id"][0] == g["id"] and t["tool"]
    assert t["evidence"] in {"形制","借形","虚构"}
    assert all(t[k] == g[k] and t[k] for k in ("era","ref","area","evidence"))
    assert (t["ref"] == "F") == (t["evidence"] == "虚构")
    assert 0 < max(t["width"],t["length"]) <= 224
    assert min(t["floorY"].values()) == -t["depth"] and t["floorY"]["S"] == 0
    nodes = set(t["rooms"])
    assert nodes == set(t["floorY"]) == set("SDELNPMCXT")
    assert all(t["rooms"][k] == v for k,v in g["nodes"].items())
    edges = {frozenset(e) for e in t["dryEdges"]}
    assert len(edges)==len(t["dryEdges"]) and all(len(e)==2 and e<=nodes for e in edges)
    assert all(steps(path)<=edges for path in g["side"])
    assert len(t["rope"])==2 and set(t["rope"])<=nodes and t["rope"][0]=="S"
    a,b=t["route"],t["retreat"]
    assert a==g["route"] and b=="C"+g["escape"]
    assert a.startswith("SD") and "P" in a and a.endswith("MC")
    assert b.startswith("CM") and b.endswith("X")
    assert steps(a)|steps(b) <= edges and steps(a)&steps(b) == {frozenset("MC")}
    assert t["bypass"]=="C"+b[2:] and steps(t["bypass"])<=edges and not steps(t["bypass"])&steps(a)
    assert sum("T" in e for e in edges)==2
    frontier = {"S"}
    for _ in nodes:
        for e in edges:
            if e & frontier:
                frontier.update(e)
    assert frontier == nodes, t["id"]
    for lost in edges:
        seen = set("SX")
        for _ in nodes:
            for e in edges-{lost}:
                if e & seen:
                    seen.update(e)
        assert seen == nodes, (t["id"],lost,nodes-seen)
    graphs.add(frozenset(edges))
assert len(graphs)==64, len(graphs)
print("16 groups, 64 named dry graphs OK")
PY
```
