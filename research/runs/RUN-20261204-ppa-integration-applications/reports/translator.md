# 迁移者报告：PPA 超边与既有工作室的接入兼容性

## 结论状态

- **PPA 原生超边读取：`derived-checked`**
- **PPA 超边语义与既有工作室概念兼容：`derived-checked`**
- **PPA 图直接接入通用 Co-Worker runtime：`open`**
- **经适配层接入通用超边查询：`candidate`**

## 已核对象

PPA 的 `research/graph.json` 使用 `ppa-hypergraph/1`。每条边至少包含 `id`、`topic`、`inputs`、`output`、`relation`、`scope` 和 `status`。当前图有 1,026 个节点和 788 条边。

`meaning` 明确规定 `inputs` 为合取前提，边只在自身 `scope` 和 `status` 下适用。`refutes` 和 `limits` 不能反向读取成蕴含。

## 可以直接复用的部分

1. **超边的数学阅读方式**。读取一条边时必须同时读取全部 `inputs`、输出、关系、scope、status 以及节点指向的正文锚点。这和既有工作室强调的联合前提、量词和范围核对相容。
2. **PPA 自己的生成入口**。`python3 research/build_graph.py` 从 `research/graph.json` 读取节点和边，检查输入、输出、关系、scope、status，然后生成 `research/HYPERGRAPH.md` 和 `research/map.html`。
3. **PPA 自己的投影一致性检查**。`research/validate_assets.py` 检查 `research/map.html`、`visualization/cosmos/index.html` 和 `visualization/xianxia/index.html` 中嵌入的图是否与 `research/graph.json` 完全一致，也检查节点锚点、边 ID 和合取输入。
4. **研究工作室的公屏接合**。BOSS 可以在 RUN 的 `BOARD.md` 发布选中的边 ID、联合前提、当前 scope 和剩余义务，再让子代理按边读取正文。正式写入仍回到 `CLAIMS.md`、`RESEARCH_STATE.md`、`FAILED_ROUTES.md` 和 `research/graph.json`。

## 需要适配的部分

既有 `rebuild/research-v2` 的通用 runtime 使用另一套对象层。其 `research/registry.json` 是 schema 2，关系记录位于 `map/edges/`，并支持对象版本 pin、ALL/OR 支持、条件付款、artifact、freeze、review、promote 和 register。PPA 图中没有这些字段，也没有 `registry.json`、`map/edges` 记录或通用 `work.py` 运行器。

因此可以建立只读适配层，把 PPA 的一条边转换成通用查询所需的最小对象：

```text
PPA node.id       -> object_id
node.file#anchor  -> body_ref
edge.inputs       -> ALL sources
edge.output       -> target
edge.relation     -> relation
edge.scope        -> conditions/scope
edge.status       -> evidence note
```

这个映射只能支持导航和条件核对。它不能自动生成 `registration_pin`、证明 SHA、联合 closing proof 或 `review` 回执。若需要通用 runtime 的 `adopt`、`freeze`、`promote` 和 `register`，必须另写 PPA 到 registry/edge-record 的完整适配合同，并逐字段填入缺失条件。

## 不能直接复用的部分

- 不能把 `research/graph.json` 直接当作通用 `research/registry.json`。
- 不能把 PPA 的 `status` 直接当作通用 runtime 的 `truth_status` 或 review verdict。
- 不能把 `scope` 文本自动当作完整的 conditions/payment 记录。
- 不能从 PPA 的一条 `implies` 边自动产生通用 runtime 所要求的证明快照、应用依赖和未付义务债。
- 不能因为 PPA 已生成 `HYPERGRAPH.md` 就声称通用 BOSS runtime 已经接入。

## 最小可执行接合方案

当前最稳妥的接合方式是保留 PPA 原生图作为唯一数学关系来源。BOSS 在 RUN 公屏中引用 `graph.json` 的边 ID，三个子代理按 PPA 的节点文件和 scope 独立读取，结果写回 RUN 报告。确认有新数学关系后，先完成正文和 Claim，再运行 `build_graph.py` 及 `validate_assets.py` 更新投影。

只有当用户明确需要通用 runtime 的 artifact→freeze→review→promote 流程时，才另开适配任务。该任务应先定义 PPA 节点版本、边记录、证明快照和条件债字段，再做一条边的端到端试迁，不应把两套图直接合并。

## 可复现检查

```sh
python3 research/build_graph.py
python3 research/validate_assets.py
```

本报告的判断依据是上述脚本和 `research/graph.json`、`research/HYPERGRAPH.md` 的当前字节，以及 `origin/rebuild/research-v2:research/agent-design/HYPEREDGE_WORKFLOW.md`、`research/registry.json` 的结构对照。未执行通用 runtime 迁移，因此“适配层可行”保持 `candidate`。

## 下一动作

用一条现有 PPA 边做只读适配原型，输出 `object_id`、全部 `inputs`、scope、正文链接和未闭义务，随后由 BOSS 复核它是否足以支持一次广义应用报告。
