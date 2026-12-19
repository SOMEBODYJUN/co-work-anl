# 研究执行入口

在现场最新仓库根目录完成 `WORKSPACE.md` 的接续。将本包安装到 `research/A_rolling/`，使用 Python 3.10 或更高版本。

## 1. 初始化

```sh
A="$PWD/research/A_rolling"
DB="$A/state/knowledge.sqlite"
mkdir -p "$A/state"
python "$A/tests/test_knowledge.py"
python "$A/knowledge.py" --db "$DB" init --repo "$PWD"
python "$A/knowledge.py" --db "$DB" status
```

数据库已有时从 `status` 接续。初始化导入完整正文与评论、A01 历史主张及机制卡。原始资料保留各自身份和原文；状态输出列出已导入的资源及缺少的旧研究入口。现场其他研究资产按实际路径继续查阅。

## 2. 预调查

```sh
P="$A/state/pilot"
python "$A/knowledge.py" --db "$DB" prepare-pilot --n 24 --out "$P"
```

24 篇是初始调查规模建议，样本覆盖不同平台、正文长度与评论密度。准备目录后，先为两个席位生成上下文 packet：

```sh
python "$A/knowledge.py" packet --repo "$PWD" --run "$P" \
  --role research --stage pilot --out "$P/packets/research"
```

主机原生 Agent 以 `$P/packets/research/context.md` 为上下文入口，完成后再生成 Review packet。Review packet 必须在 `research.md` 已存在时生成：

```sh
python "$A/knowledge.py" packet --repo "$PWD" --run "$P" \
  --role review --stage pilot --out "$P/packets/review"
```

packet builder 只组装和校验文件，不替代 Agent 阅读，也不向 SQLite 写入内容。每个 packet 的认知层次是01、02、05与`WORK_A_DRAFT.md`核心正文，06现实推断补充，03的101项索引路径、04的历史入口，以及V5/第一轮实际运行资产。03/04大原文和索引按当前材料从文件定向回读，不能把06当成完整认知传承，也不要把964KB历史选录硬塞进每个上下文。Main 按 `graph.json` 和 `prompts/main_orchestrator.md` 执行：

1. Research：读取 packet 中的认知传承全文、common 与 pilot_research，读取 `P/input/` 中的完整样本，输出 `P/research.md`。
2. Review：读取新的 Review packet，其中包含同一输入和已完成的 `P/research.md` 路径，先独立读原文再打开研究稿，输出 `P/review.md`、`P/decision.json`。实际运行经验可另存 `P/experience.md`。
3. Main 提交初始词典：

```sh
python "$A/knowledge.py" --db "$DB" pilot-commit --run "$P"
python "$A/knowledge.py" --db "$DB" categories
```

提交后进入正式研究。预调查期间若出现确切的样本题材缺口，可按 `DATA_TOOLS.md` 在新目录补样，接续已有研究与复核，最终使用扩充后目录的完整成果提交 K0。正式阶段继续动态完善分类。

## 3. 正式研究

```sh
R="$A/state/K000001"
python "$A/knowledge.py" --db "$DB" prepare-round --out "$R"
```

为每个正式轮次重复生成两个 packet，分别使用 `--stage formal`。专题综合使用 `--stage synthesis`，该模式额外注入 `prompts/synthesis.md`：

```sh
python "$A/knowledge.py" packet --repo "$PWD" --run "$R" \
  --role research --stage formal --out "$R/packets/research"
# Research 完成后
python "$A/knowledge.py" packet --repo "$PWD" --run "$R" \
  --role review --stage formal --out "$R/packets/review"
```

轮次根目录 `input.json` 记录任务类型、编号与基础知识版本；`input/` 包含完整线程、现行分类、上一轮交接与研究原件。Research 使用 `common.md` + `researcher.md`，写 `research.md` 及必要的 `drafts/`。Review 随后使用 `common.md` + `reviewer.md`，先独立通读原文、形成初步理解，再阅读本轮 Research 并回查历史知识，写 `review.md`、`decision.json` 和需要完善的论文。

```sh
python "$A/knowledge.py" --db "$DB" round-commit --run "$R"
python "$A/knowledge.py" --db "$DB" status
```

下一轮使用 `status.last_round + 1` 对应的目录名继续。准备工具按来源导入顺序取得下一篇未完成文章；每轮提交的知识、研究与复核是下一轮的输入。查询方法见 `DATA_TOOLS.md`。

## 4. 专题综合

根据实际研究问题查询相关论文并确定版本。下面用变量表示实际研究问题及两个报告引用：

```sh
python "$A/knowledge.py" --db "$DB" prepare-round \
  --out "$A/state/K000003" \
  --question "$RESEARCH_QUESTION" --reports "$REPORT_REF_1" "$REPORT_REF_2"
```

将目录序号替换为当前下一轮编号。Research、Review 依次执行，两个角色额外加载 `synthesis.md`，专题任务以该文件的阅读对象与操作顺序为准。综合成果使用 `round-commit` 提交；随后回到下一篇文章。

## 5. 导出及接续

```sh
python "$A/knowledge.py" --db "$DB" export --out "$A/export"
python "$A/knowledge.py" --db "$DB" status
```

使用既有 `work.py checkpoint` 保存数据库、实际研究文件和断点。恢复时按已提交轮次及当前轮已有文件接续：当前轮已提交便继续下一轮；Research 已完成便从 Review 继续，Review 已完成且 `review.md`、`decision.json` 和引用的论文文件齐全便提交。原生调度及研究范围由 Main 按 `GRAPH.md` 管理。
