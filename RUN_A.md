# A本地全量运行与断点接续

更新于2026年12月29日。用户要求先修好A提示词与质量问题，随后由本地豆包执行A全部材料。本次云端维护只改方法、工具和验证，不推进生产知识轮。本地收到启动指令后按本文件执行全库任务，旧“暂停讨论”“只做一轮”“到2000篇停止”均为历史范围，不再作为本地全量运行的停止条件。B不随之启动。

## 目标与实际断点

生产库固定为 `research/A_rolling/state/knowledge.sqlite`，验证库不是起点。先查实时status，不初始化、不重建K0、不重复历史晋升。截至本次修复前，生产是K134，正式完成131篇，预调查14篇，待复读130篇，剩余新文章2089篇。它们是不同计数。预调查已覆盖原文且排除在正式新篇队列之外，不重复计篇。

全量完成以 `status.coverage.done == true` 为准，也就是剩余新文章和待复读都为0。2234是当前文章原件数，6254是已采评论数，评论随所属串完整阅读。若来源变动，按真实ID去重的coverage更新，不硬编码2234或2000。综合不增加文章计数。只读查过的关联篇不自动计为正式完成。

## 首次、恢复和定期重读

在仓库根目录执行，每次换shell先恢复实际路径：

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
python3 "$AR_DIR/refresh_context.py" --db "$AR_DB" --reason startup
```

完整分段阅读返回的read_now文件。它包含现行方法、两席任务、06/07、实际状态和索引。每10个已提交文章/复读工作单元、会话压缩、重启或换人时重新生成并阅读，periodic与resume写实际reason。阅读回执不是研究质量证明。

Main使用宿主真实可用的模型和独立会话能力，本地豆包无需伪装成某个OpenAI模型。Research和Review可使用同一模型，但必须是互相隔离的新上下文。按实际宿主签名调用或启动独立本地会话，记录模型、会话标识、输入版本、开始/结束及交付状态。没有独立会话能力时不能由同一上下文换角色冒称独立复核。Python只处理数据，不会自动调模型或运行graph.json。

## 接续已有未完成轮

K135的实际目录是 `research/A_rolling/state/rounds/K000135/`，已有首读、检索和未完成续派文件，不在interrupted目录。完整保留这些文件，不能重写成已完成，也不能把旧会话ID当作仍在线。

本地Main先核对DB和目录。已完成并提交的轮按DB进入下一项；只有Research完成且文件符合当前协议才派Review。恢复未完节点时读取其真实检查点。搬迁或更新方法后，先将旧packet完整留存到未占用的版本目录，再生成将要派发的包；不得用示例--out覆盖旧包。Research的新包也可输出到新的版本路径。本次Review包必须放回标准packets/review/，因为提交程序从此处读取Research稿的校验清单；如已有旧Review包，先整体归档再生成。dispatch记录新旧路径和实际使用版本。记录新会话与旧首读的关系，不能称同一会话或新的盲测。

若旧未完成稿不宜按新方法直接续接，保留原目录，另选如 `K000135_attempt2` 的新目录，用相同生产base与队列对象重新prepare-round。旧稿不作为新首读输入，只有一个尝试可成为该K的正式提交。不要覆盖原输入、稿件或原packet。AR_RUN始终指实际接续尝试目录，不凭K编号猜路径。旧首读仅代表当时的旧方法，续接后重新核新方法，不能倒算旧首读读过新版。这里不要求重做已提交的131篇；已存在的130篇复读队列按程序顺序处理。

## 准备当前一项

只在coverage未完成、且已处理当前未完成目录之后准备下一项：

```sh
AR_SEQ="$(python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status | python3 -c 'import json,sys; print(json.load(sys.stdin)["last_round"] + 1)')"
AR_RUN="$AR_DIR/state/rounds/$(printf 'K%06d' "$AR_SEQ")"
```

若目录已存在，先按上节恢复，不能覆盖。新目录才执行：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" prepare-round --out "$AR_RUN"
```

prepare-round优先取待复读，之后按原件顺序取下一未完成新篇，不能跳过。若返回done=true，不再生成packet，转到最终保存。现有基线总共还需处理130篇复读和2089篇新篇，复读不重复增加正式篇数。

## 两席实际研究

Research入口：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role research --stage formal \
  --out "$AR_RUN/packets/research"
```

新Research先分段读first_read.md，完整读原串和全部评论，只查原件形成独立判断，写research.first.md后返回。Main保留首读及哈希，再续派同一席读context.md，对照当前知识、搜反证、形成research.md与必要草稿。真实支持什么就写什么，不强造Claim、阈值或行动。research.md保留Main创建的检查点前缀，完成时移除in-progress并只在末行保留一个complete标记。packet目录只读。

Research完整交付、退出写入后，Main生成Review入口：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage formal \
  --out "$AR_RUN/packets/review"
```

新Review先读first_read.md，独立原读和搜原件，写review.first.md返回。续派后读context.md，先形成自己的知识对照，再看Research稿。Review双向检查遗漏和越界，亲读关键原文及报告，写review.md、decision.json和最终论文。所有新增语义的处置必须对应真实结构化产物，格式见DATA_TOOLS.md。不能将“降级错误”变成“必须晋升”，也不能以0 Claim作为默认结果。

Main亲读原串、两份首读、关键支持和反证、最终论文与decision，核对覆盖和落库对应。存在实质分歧就交Review查证裁决，Main不代写其结论。复核完成且无未决分歧时自行提交，不等待外层审批：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
cat "$AR_RUN/receipt.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

按收据读取实际Claim/报告版本、observation_ids或observation_refs、语义与类别查询，确认研究内容真实可检索。只有本轮完成，下一项才能读取新知识。结构校验不证明推断正确，必须有两席实质判断。

## 专题与覆盖检查

有明确跨篇问题时可以用 `prepare-round --question ... --reports ID@版本 ...` 插入综合，使用synthesis packet及同样的两席流程。选定报告是入口，继续检索未引用原文、未分类语义、相反和未知结果，不只拼接旧摘要。综合不增加文章数，不为产量定期强凑综合。

完整过程和未进入主论点的有用事实均须留可回查入口，正文/评论来源不能混合人物。A保留B可重新测量的人物、项目、阶段、先后、原值/单位和证据性质，但不预设全部统计字段，不启动B。

## 保存与完成

每轮提交保存真实进度，定期、会话结束及全量完成时执行：

```sh
AR_STAMP="$(date -u +%Y%m%dT%H%M%SZ)"
AR_SAVE="$AR_DIR/checkpoints/$AR_STAMP"
mkdir -p "$AR_SAVE"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" backup --out "$AR_SAVE/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status > "$AR_SAVE/status.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" export --out "$AR_DIR/export/$AR_STAMP"
```

不覆盖已有快照。同一写库者顺序提交；遇到输入、引用或工具错误修对应节点，不能跳篇或用空增量冲进度。宿主额度或上下文中断就保留当前节点、会话记录、已完成覆盖和剩余数量，下一会话接续，不能把中断称全库完成。

全量结束须报告coverage、最后K、实际提交尝试、快照和导出位置及仍未解决的研究边界。全量阅读完成不等于所有问题已识别因果，也不自动授权启动B。
