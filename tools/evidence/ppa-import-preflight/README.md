# PPA 接入研究仓库：清点与方案

## 结论与本次边界

建议在 Co-Worker 的临时接入分支完成转换，再合回 `rebuild/research-v2`。正式数学按 `archives/ppa/` 分区，共用当前 registry、超边和研究入口。题目不同、原格式不同，都不构成必须永久分叉的理由。

PPA 已有规范正文、Claim 版本、真实合取超边和证据工具，宜做增量适配；不必把所有正文退回原始材料重新清洗。直接 clone 可立即按 PPA 自己的入口阅读、复现和接续，但 clone 本身没有完成 Co-Worker 的格式统一。

本次完成：拉取 PPA 主线与其余三条远端分支，补齐源提交历史以判断包含关系，运行来源完整性检查，清点主线文件及 SHA-256，对照目标合同，保存未合并分支差异。本分支只有接入评估与证据，没有安装 PPA 的正式对象或超边，也没有完成数学逐项验收。

## 固定基线

| 用途 | 仓库 / 分支 | 固定提交 |
| --- | --- | --- |
| 来源 | `SOMEBODYJUN/ppa` / `main` | `bc5d3669f87100abaa205bcc2d343649de3e9c6f` |
| 接入基线 | `SOMEBODYJUN/co-work-anl` / `rebuild/research-v2` | `51de0211b08a5a707ecbf1ec9c6a7bd9ab08829a` |
| 当前交付 | `SOMEBODYJUN/co-work-anl` / `import/ppa-preflight` | 见承载本文件的 Git 提交 |

`source-manifest.json` 记录 1,348 个主线文件的原路径、Git blob、模式、字节数和 SHA-256，以及另外三条分支的提交和包含关系。清点取自 Git 提交字节，不取工作区草稿。它是版本清单，不是完整源码备份；完整主线已检出在本次工作区的独立 PPA clone。

| 主线资产 | 清点结果 |
| --- | ---: |
| 文件 / 总字节 | 1,348 / 60,627,945 |
| `research/` / `history/` | 796 / 252 文件 |
| `research/canonical/` / `research/topics/` / `research/code/` | 111 / 148 / 222 文件 |
| `发表成果整理/` / `visualization/` | 148 / 80 文件 |
| Claim 版本 | 497 |
| 图节点 / 超边 | 1,026 / 788 |
| 多前提边 / 单边最多前提 | 328 / 7 |

Claim 的来源状态为：472 `derived-checked`、17 `candidate`、6 `refuted`、1 `source-report`、1 `open`。这些是源仓库登记，不能因搬运自动变成目标 `proved`。图中另有 406 个节点没有 `evidence_status`，边 `status` 有 254 种自由文本，均需与准确正文对照。

目标基线 registry schema 为 2，已有 4,007 个对象、5,918 项材料、2,822 个 edge 文件。源图采用 `ppa-hypergraph/1`，两者不是可直接合并的同一 JSON 合同。当前未加前缀的源节点 ID 与目标对象 ID 没有碰撞；仍建议使用 `ppa/<原节点ID>` 及 `ppa-<原边ID>`，保留原 Claim 版本与节点的显式映射，避免未来混号。497 个 Claim 版本与 1,026 个图节点不是一一对应关系。

## 分支不能只看 main

| PPA 分支 | 固定提交 | 与 main 的关系及处理 |
| --- | --- | --- |
| `agent-geometry-surface` | `3ed90423ca6d3144fd19a91afcfdde126acd46bf` | main 的祖先；无分支独有提交，无需重复导入 |
| `work/paper-skill-rleb-2026-10-11` | `b73b0f194f27d93578c7703b69591454705d4f4c` | main 的祖先；无分支独有提交，无需重复导入 |
| `agent-gap-bridge` | `4c65cc31324330d68971b3ee5a84d6fca636ec03` | 有 2 个 main 未包含的提交；须逐单元比较 |

`agent-gap-bridge` 的两个提交是 `cb0e827c0caa2052c74a862d72cee2c879923d0f` 和 `4c65cc31324330d68971b3ee5a84d6fca636ec03`。从共同祖先 `9fc8d3d46eadac5c9b9a305d6bb682e2b1e18f10` 到该分支的差异只新增 `research/topics/common_structure/observed_fitzpatrick_bridge.md`，485 行，完整保存在 `agent-gap-bridge.patch`。补丁 SHA-256：`09b8b2cbe3415217ada969dd89b0ca99c18528a633021f13e68355eadf71aeb0`。这是保全源分支增量的补丁，尚未应用于目标。

主线通过另一提交 `cb137c0` 接入同题初稿，后由 `f250466` 重写为 `research/topics/common_structure/mother_fitzpatrick_bridge.md`。因此两笔未合并提交不等于全部内容未被主线吸收。

| 源分支章节 | 本次文本对照结果 |
| --- | --- |
| §1–§6：观察复合图、残差/零集传递、方向功与锚输运 | 主线母结构文已重写接续，部分扩展 |
| §7：切向输运显式模型 | 主线保留一般边界；该显式模型待比较 |
| §8：C314 四周期嵌入 | 主线已接续 |
| §9：固定 SPD 度量母间隙与收敛传递修正 | 未在主线相关专题找到完整对应段落，保留为待审增量 |

§9 的最终修正区分 P 范数几何衰减、欧氏收敛及有限长度；若要沿用同一欧氏收缩因子，还需相应范数等价预算。本次只对照文本、公式和历史沿革，没有独立认证这项数学扩展。不能整篇覆盖主线，也不能因主线有同题文章而丢弃它。

## 拟定路径与语义映射

以下是后续实施方案，不是已安装路径。

| PPA 来源 | Co-Worker 目标方向 | 转换时必须保留 |
| --- | --- | --- |
| 定义、`research/canonical/`、`research/topics/` 及其他规范数学 | `archives/ppa/state/` | 精确域、量词、假设、版本、稳定锚点；整批更新相对链接 |
| `CLAIMS.md`、图节点 | `research/registry.json` 的 `ppa/` 对象及材料归属 | Claim 版本与节点交叉表、完整 body/evidence、原状态和本次核验范围 |
| `research/graph.json` | `map/edges/ppa/` | 全部 inputs 合取、准确 output、条件、方向、证据与未付义务 |
| `research/code/`、必要输入、输出和证书 | `tools/evidence/canonical/ppa/` | 可复现运行入口、路径适配、环境、输出及 SHA-256 |
| DD、RLEB 稿件 | `archives/ppa/papers/dd/`、`archives/ppa/papers/rleb/` | 两稿独立、中文正文要求、不可变的原始投稿输入 |
| 当前状态、失败路线、未完审计 | `archives/ppa/` 中对应入口和研究记录 | 真正开放义务与原接续点；后续启动实际研究时才绑定 RUN/Boss |
| `history/sources/`、ZIP 成员与初始清单 | 按逐单元去向保留准确来源；仍承重的证据进入 canonical | 原始字节不改，旧哈希保持 provenance；改写后正文另算新哈希 |
| 旧生成地图和可视化 | 保存必要来源，正式导航由目标 build 重建 | 唯一当前登记；不平行维护两套权威图 |

图关系有 `conditional` 457、`implies` 140、`limits` 100、`refutes` 38、`open` 21、`sufficient` 17、`equivalence` 8、`sharpness` 5、`necessary` 2。不能仅按名字替换：

- `conditional`：在完整共同前提和正文已核时，才可写目标逻辑边及 `relation_mode:conditional`；额外假设必须显式保留。
- `equivalence`：目标 `equivalent_to` 必须核正反两个方向；所有反向前提一起保留。
- `necessary/sufficient`：实读正文判断方向，不凭 `inputs/output` 外观强制同向蕴含。
- `limits/refutes/sharpness`：固定受限或被否定的精确版本及见证范围；有限证书不自动成为一般反驳。
- `open`：保留待证目标与义务，不写成已接受的正向证明。
- 每条未完成语义核对的转换保留来源关系和待核状态；先得到可审候选，不能批量填写 `accepted`。

搬迁不必重证所有已核结果，但每个采用的版本必须能在新路径独立读到完整正文和承重证据。源状态保持可追溯，目标真值、边准入和证据绑定分别核对。

## 已识别的适配点

1. 源图节点的 `file` 相对 `research/`，包括 `../CLAIMS.md` 和 `../FAILED_ROUTES.md`。正文、Claim 入口、Markdown/TeX 链接和锚点须共同转换。
2. 若干验证器、论文构建和可视化工具用 `Path(__file__).parents[...]` 推断源布局；把正文与证据拆开后，需要显式路径配置，不能只移动文件。
3. `research/code/dd2/verify_acceptance_checklist.py` 固定 `ROOT=parents[3]` 和 `REMOTE=refs/remotes/origin/main`。目标仓库的 origin/main 不是 PPA 来源，必须显式区分来源版本与目标发布版本。
4. DD2 清单只完成 84/280 项，196 项仍未完成，第一项是 `S07.04`。本次接入评估没有继续这些数学任务，也不能把接入通过写成 DD2 全部验收完成。
5. 源根 `AGENTS.md` 是 PPA 的研究约束。相关数学和稿件约束随对象保留，不能覆盖 Co-Worker 根规则，或把此次接入任务变成自动执行 DD2 清单。
6. Co-Worker 的旧清洗、登记、构图整阶段队列及 `--final` 已退役。`map/README.md` 仍有旧命令；本方案按根规则、`tools/README.md`、`research/IMPLEMENTATION.md` 和现行 `HYPEREDGE_WORKFLOW.md` 执行，不重启旧 123 队列。

## 已做验证与剩余工作

来源 clone 运行 `python research/validate_assets.py` 返回成功：

```text
Verified 240 initial-manifest hashes, 251 audited source files,
178 ZIP members, 4833 source units, 4671 atomic records in declared scopes,
1026 nodes, 788 edges and 526 Markdown files.
```

子代理另核全部图节点的目标文件及显式锚点，未发现错误。清点脚本核节点/边 ID 唯一、没有悬空端点、Claim 版本各有状态字段，并生成逐文件哈希清单。源工作区保持干净；未运行写入型图重建或论文编译。这些结果证明所检结构和来源完整性，不证明全部数学成立或完成外部先行性评价。

本清点可复现（在目标仓库根运行，`../ppa` 是独立来源 clone）：

```sh
python tools/evidence/ppa-import-preflight/preflight.py \
  --source ../ppa --target . \
  --source-ref bc5d3669f87100abaa205bcc2d343649de3e9c6f \
  --target-ref 51de0211b08a5a707ecbf1ec9c6a7bd9ab08829a \
  --out /tmp/ppa-preflight-rerun.json
```

下一步先为规范正文、代码、证据和源单元建立明确路径/ID/状态交叉表，完成 `agent-gap-bridge` 的逐节判重；再在接入分支选一条包含共同定义、联合前提、正文及证据的完整研究链试迁。以试迁验证链接、运行路径、登记字段和 ALL/OR 语义，再逐批扩大。候选与成熟数学发布按当前增量登记/复核合同走。目标 registry、证据绑定、受影响边及投影检查通过后，才合回 `rebuild/research-v2`。本次尚未实施上述迁移或合并。
