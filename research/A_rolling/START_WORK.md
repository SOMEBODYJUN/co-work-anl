# 运行、恢复与维护

正式启动先读包根目录 [RUN_A.md](../../RUN_A.md)。该入口规定本次授权和长期 2000 篇正式文章目标、生产数据库和逐篇 Research → Review → 提交流程。正式工作的共同前置还包括 `research/knowledge_transfer/06_现实推断操作.md` 和 `research/knowledge_transfer/07_Claim判断传承.md`。Main、Research、Review 及其开启的 subagent/subsubagent 都必须收到两份全文，递归传递，不能用路径或摘要替代。交付已有 K0 时先检查 `foundation_audit/foundation_gate.json`；地基 Review 未接受时禁止接续正式文章。接受后，K0 的 14 个预调查样本自动从正式队列排除。

## 路径与当前状态

在包根目录执行，后续命令使用同一组绝对路径：

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

Python 版本要求为 3.10 或更高。所有 `knowledge.py` 调用都把全局参数 `--db` 放在子命令之前，包括 `packet`。以实际 `completed_articles` 判断文章进度，以 `last_round` 计算下一 K 序号。

生产轮保存于 `state/rounds/`。验证使用 `validation/knowledge.sqlite` 与 `validation/rounds/`，其状态独立于生产；常规正式运行不切换到验证库。

## 正式轮

每次先核本次授权。按 RUN_A.md 刷新、完整阅读并记录恢复依据。若 status.reading_progress.next_revisit 有值，prepare-round 生成 revisit，按 formal 流程独立首读，之后按现行知识与原件定稿。复读只更新知识与阅读进度，不增加文章数。Main 先执行 prompts/main_orchestrator.md 中的分阶段派工与实质复核，再调用提交命令。

完整的逐篇命令见 `RUN_A.md`。每轮输入、两席输出与提交收据约定如下：

| 文件或目录 | 内容 |
|---|---|
| `input.json` | 任务类型、基础知识轮、当前序号、文章或综合问题 |
| `input/thread.md`、`input/thread.json` | 单篇完整标题、正文、评论、来源元数据与块 ID |
| `input/categories.json` | 本轮现行分类快照 |
| `input/k0_semantic_records.json` | K0 后首个正式轮的 269 条 Review 后语义基线；该文件出现时 Research、Review 必须完整读取 |
| `input/k0_claims.json`、`input/k0_claim_reports_manifest.json`、`input/k0_claim_history.json` | 已有的 39 个 current claims、当前报告 ID/版本和历史版本索引；首轮完整读取索引，报告正文按问题按需回查，不重新从269条语义生成一套 Claim |
| `input/previous.json` | 上轮已发布对象索引，隔离历史草稿与处置 |
| `input/last_article.json` | 最近文章的线索；已有文章轮时生成 |
| `input/semantic_index.json`、`input/current_claims.json`、`input/report_manifest.json`、`input/claim_history.json` | 每轮重新生成的语义导航、现行观点与报告版本入口 |
| `packets/research/`、`packets/review/` | 本次实际路径生成的角色上下文和来源 manifest |
| `research.md`、`drafts/` | Research 研究稿与必要论文草稿 |
| `review.md`、`decision.json`、`reports/` | Review 复核、最终增量与必要论文定稿 |
| `receipt.json` | Main 提交后的真实 ID、版本与变化记录 |

`prepare-round` 必须使用新输出目录，并依据当前已提交状态准备下一篇。准备完成后，Research 与 Review 依次使用独立新会话，支持的宿主传 `fork_turns=none`。具体原生调用依宿主签名；packet 路径应展开为实际绝对路径后交付。

当前原文直接完整读取 `thread.md`；需要回读其他文章或报告时，可用 `thread ID --format markdown`、`report ID@版本 --format markdown` 获取完整可读文本。默认 JSON 的线程顶层为数组，准备文件 `thread.json` 则是含 thread/parts 的对象，详见 `DATA_TOOLS.md`。

## 专题综合

由真实研究交接或已提交报告中的具体问题触发综合。先用 `search`、`claim`、`report` 和 `trace` 确定问题与报告版本，将 `AR_QUESTION`、`AR_REPORT_1`、`AR_REPORT_2` 设为实际选定值。报告引用采用 `ID@数字版本`。下例选择两份报告；实际数量按问题增减。

```sh
: "${AR_QUESTION:?先设置实际综合问题}"
: "${AR_REPORT_1:?先设置第一份实际报告版本}"
: "${AR_REPORT_2:?先设置第二份实际报告版本}"
AR_SEQ="$(python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status | python3 -c 'import json,sys; print(json.load(sys.stdin)["last_round"] + 1)')"
AR_RUN="$AR_DIR/state/rounds/$(printf 'K%06d' "$AR_SEQ")"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" prepare-round \
  --out "$AR_RUN" --question "$AR_QUESTION" --reports "$AR_REPORT_1" "$AR_REPORT_2"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role research --stage synthesis \
  --out "$AR_RUN/packets/research"
```

Research 完成后，再执行：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage synthesis \
  --out "$AR_RUN/packets/review"
```

两席均额外读取 `prompts/synthesis.md`，完整阅读 `input/reports/` 中的选定报告，对关键判断追溯原文。Review 独立理解专题材料后再打开 Research 稿。交付齐全后由 Main 提交：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

综合轮更新知识轮次，不增加文章计数。提交后重新计算下一序号，回到正式文章队列。

## 断点与保存

恢复时先读取生产状态，并核对当前轮 `input.json`、节点完成记录和实际交付。已提交轮无需重做；Research 已完成时从 Review 接续；Review 完成实质复核与定稿后，Main 核对交付与未决分歧，自行提交、读回和保存，不等待观察者审批或续派。研究逻辑由 Review 判断，程序检查不替代它。未完成稿由对应角色根据已保存内容继续写完。

原样重试已提交轮会得到原收据。若数据库已提交而收据写入失败，再次运行同一提交命令可重建收据。已提交内容不能在原轮覆盖，后续变化通过新轮修订现有知识。

定期和会话结束时保存一致快照、状态与阅读导出：

```sh
AR_STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
AR_SAVE="$AR_DIR/checkpoints/$AR_STAMP"
mkdir -p "$AR_SAVE"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" backup --out "$AR_SAVE/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status > "$AR_SAVE/status.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" export --out "$AR_DIR/export/$AR_STAMP"
```

`backup` 使用 SQLite 在线备份并核对数据库完整性，输出包含已提交 WAL 内容的一致快照和 SHA-256。目标文件必须尚不存在。轮目录和节点记录保存未提交工作；数据库快照保存已提交知识。仓库有自己的版本保存流程时，记录这些实际路径和已完成的保存动作。

包搬迁后仍使用相同相对目录。重新设置绝对路径并生成待派发节点的 packet；历史轮继续归档，正式准备不恢复旧稿。

## 维护：从空库另建 K0

本节用于需要重新建立独立知识库的维护任务。正常接手已有 K0 的生产包时，从 `RUN_A.md` 正式阶段开始。以下示例把新的构建库放在独立 `rebuild/` 目录，生产变量 `AR_DB` 保持原指向。

### 初始化独立数据库

```sh
AR_BUILD="$AR_DIR/rebuild/$(date -u +%Y%m%dT%H%M%SZ)"
AR_BUILD_DB="$AR_BUILD/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" init --repo "$AR_REPO"
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" status
```

`init` 导入包内文章、评论、A01 记录与机制卡，并保留旧研究的原始身份和版本标签。目标数据库必须尚不存在。初始化后的 `last_round` 为 -1，尚无 K0。

### 精确逐篇选样

选样计划保存实际文章 ID，并结合材料形态与研究中发现的具体缺口调整。一次只准备一篇。下面从包内选样计划取第一个实际 ID 演示精确选样；后续轮修改 `AR_INDEX`，补样使用实际已确定的 ID。

```sh
AR_INDEX=1
AR_THREAD="$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1], encoding="utf-8"))["threads"][int(sys.argv[2])-1]["id"])' "$AR_DIR/pilot/sample_plan.json" "$AR_INDEX")"
AR_PILOT="$AR_BUILD/pilot/articles/$(printf '%02d' "$AR_INDEX")"
if [ "$AR_INDEX" -eq 1 ]; then
  python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" prepare-pilot \
    --n 0 --include "$AR_THREAD" --out "$AR_PILOT"
else
  AR_PREVIOUS="$AR_BUILD/pilot/articles/$(printf '%02d' "$((AR_INDEX - 1))")"
  python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" prepare-pilot \
    --n 0 --include "$AR_THREAD" --previous-run "$AR_PREVIOUS" --out "$AR_PILOT"
fi
```

`--n 0` 关闭自动选样，`--include` 指定确切文章。默认 `--n 24` 是自动按平台、正文长度与评论密度选样的数量，不能用于表达“只读指定这一篇”。需要保持原样本计划并增加指定文章时，可用 `--from-plan 原input.json --include 实际ID` 输出到新的目录。

从第二篇开始，`--previous-run` 指向前篇已完成复核的目录；若目录采用其他命名，将 `AR_PREVIOUS` 设为该实际目录。准备工具自动合并类别并复制前篇交付，生成以下输入：

| 当前输入 | 由前篇接续的内容 |
|---|---|
| `input/categories.json` | 前篇类别快照与前篇 decision.categories 按 ref 合并后的完整草案 |
| `input/pilot_previous.json` | 前篇任务、handoff、当前类别快照、复制成果与开放发现的入口 |
| `input/previous/research.md` | 前篇已完成研究稿 |
| `input/previous/review.md` | 前篇已完成独立首读与复核 |
| `input/previous/decision.json` | 前篇分类增量、semantic_records 与实际交接 |
| `input/previous/experience.md` | 前篇实际经验文件，存在时复制 |

Main 在生成 packet 前另写 `input/pilot_history.json`，列出所有更早已完成 Review 的文章及原文、研究稿、复核稿、增量文件入口。该索引采用相对 `research/A_rolling/` 的路径，两席按当前问题回读有关成果。累计分类由工具合并，跨多篇的实质发现由这个索引接续。

首篇的 `input/categories.json` 为空数组。后续同一 ref 的字段作浅合并：未改变的类别和字段继续继承，显式提供的数组或对象整体替换原字段。前篇研究、复核、决定和经验文件按存在情况逐字节复制；Main 仍确认前篇两席已经完成，再准备下一篇。完成准备后生成 Research packet：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" packet \
  --repo "$AR_REPO" --run "$AR_PILOT" --role research --stage pilot \
  --out "$AR_PILOT/packets/research"
```

Research 完成后，生成 Review packet：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" packet \
  --repo "$AR_REPO" --run "$AR_PILOT" --role review --stage pilot \
  --out "$AR_PILOT/packets/review"
```

每篇两个新会话依次完成。Review 的 `decision.json.categories` 只写本篇新增或修订的类别：沿用输入中的 ref 修订，新增类别用唯一 @别名并提供 name、definition；examples 等数组须给出该字段完整有效内容。semantic_records 写本篇新增或更新的发现；更新旧条目沿用 id 并给出该条完整内容，未变条目由历史索引读取。handoff 保存实际交接。当前篇复核完成后，下一次 prepare 自动接续。逐篇成果保存在各自目录；最终汇合核对各条历次修订，输出完整词典与有效记录后提交 K0。

### 汇合与提交 K0

Main 将实际已复核的样本 ID 登记到 `$AR_BUILD/pilot/reviewed_plan.json` 的 `threads` 数组，每项包含真实 `id`。确认 `AR_PILOT` 是最后一篇已复核目录，用该计划及最后草案准备汇合输入：

```sh
AR_LAST_PILOT="$AR_PILOT"
AR_CONSOLIDATION="$AR_BUILD/pilot/consolidation"
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" prepare-pilot \
  --n 0 --from-plan "$AR_BUILD/pilot/reviewed_plan.json" \
  --previous-run "$AR_LAST_PILOT" --out "$AR_CONSOLIDATION"
```

Main 将汇合 `input.json` 增加 `phase: "pilot_consolidation"`，保留 `kind: "pilot"`、`base: -1` 及实际 threads，并同步 `input/manifest.json`。把各篇已完成研究、复核、增量和经验复制到 `input/pilot_articles/`，在 `input.json` 列出每篇对应的可读文件及原文入口。上述是文件准备操作，由 Main 完成。

汇合目录继续使用 `--stage pilot`，先生成 Research packet：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" packet \
  --repo "$AR_REPO" --run "$AR_CONSOLIDATION" --role research --stage pilot \
  --out "$AR_CONSOLIDATION/packets/research"
```

汇合 Research 完成后，再生成 Review packet 并派发新的 Review：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" packet \
  --repo "$AR_REPO" --run "$AR_CONSOLIDATION" --role review --stage pilot \
  --out "$AR_CONSOLIDATION/packets/review"
```

Review 定稿完整分类词典、值得接续的开放语义记录与交接后，由 Main 一次提交：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" pilot-commit --run "$AR_CONSOLIDATION"
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" status
python3 "$AR_DIR/knowledge.py" --db "$AR_BUILD_DB" categories
```

K0 提交至少有非空 categories，可以包含 semantic_records；不在预调查提交正式 reports、claims、observations 或 relations。相关研究过程完整保存在两席原稿中。K0 不计入 `completed_articles`，但其中已完成的 14 个预调查样本会从正式文章队列排除，不再重复研究。新建库的后续用途按该维护任务安排，常规生产继续以根入口指定的数据库为准。
