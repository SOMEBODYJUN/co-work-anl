# 本队滚雪球运行与接续

先读本队TASK.json，按分配的来源顺序接续。每队保有完整原件与当前知识；研究方法和两席流程沿用现有运行。

## 目标与实际断点

生产库固定为 `research/A_rolling/state/knowledge.sqlite`，验证库不是起点。先查实时status，不初始化、不重建K0、不重复历史晋升。正式完成、预调查、待复读和剩余新文章是不同计数，以实时status为准。预调查已覆盖原文且排除在正式新篇队列之外，不重复计篇。

本队完成以 `status.coverage.done == true` 为准，即本队剩余新文章和待复读都为0。`status.corpus_coverage`另列全库进度。评论随所属串完整阅读。若来源变动，按真实ID去重的coverage更新。综合不增加文章计数。只读查过的关联篇不自动计为正式完成。

## 首次、恢复和定期重读

在仓库根目录执行，每次换shell先恢复实际路径：

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
python3 "$AR_DIR/refresh_context.py" --db "$AR_DB" --reason startup
```

首次启动、会话压缩、重启、换人或研究方法发生修改时，完整加载现行研究方法与知识状态。同一主控持续工作期间，每3个已提交文章或复读工作单元刷新当前知识状态、分类索引、近期研究变化和共同知识增量入口，继承已经理解的研究方法。正常周期刷新使用 --reason periodic；其他情况填写实际reason。按实时status和已有提交记录管理研究进度。

Main使用宿主真实可用的模型和独立会话能力，本地豆包无需伪装成某个OpenAI模型。Research和Review可使用同一模型，但必须是互相隔离的新上下文。按实际宿主签名调用或启动独立本地会话，记录模型、会话标识、输入版本、开始/结束及交付状态。没有独立会话能力时不能由同一上下文换角色冒称独立复核。Python只处理数据，不会自动调模型或运行graph.json。

## 接续已有未完成轮

根据实时status与state/rounds/中的实际工作目录确定未完成节点。完整保留已经完成的首读、检索和未完成稿，不能重写成已完成，也不能把旧会话ID当作仍在线。

本地Main先核对DB和目录。已完成并提交的轮按DB进入下一项；只有Research完成且文件符合当前协议才派Review。恢复未完节点时读取其真实检查点。搬迁或更新方法后，先将旧packet完整留存到未占用的版本目录，再生成将要派发的包；不得用示例--out覆盖旧包。Research的新包也可输出到新的版本路径。Review包必须放回标准packets/review/，因为提交程序从此处读取Research稿的校验清单；如已有旧Review包，先整体归档再生成。dispatch记录新旧路径和实际使用版本。恢复研究时，新会话应理解此前已经完成的研究及当前未完成的任务；需要重新开展独立首读时，不使用此前研究者的判断作为输入。

若旧未完成稿不宜按新方法直接续接，保留原目录，另选同轮未占用的尝试目录，用相同生产base与队列对象重新prepare-round。旧稿不作为新首读输入，只有一个尝试可成为该K的正式提交。不要覆盖原输入、稿件或原packet。AR_RUN始终指实际接续尝试目录，不凭K编号猜路径。旧首读仅代表当时的旧方法，续接后重新核新方法，不能倒算旧首读读过新版。已提交轮不重复研究；现有复读队列按程序顺序处理。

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

prepare-round优先取待复读，之后按原件顺序取下一未完成新篇，不能跳过。若返回done=true，不再生成packet，转到最终保存。复读不重复增加正式篇数。

## 两席实际研究

Research入口：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role research --stage formal \
  --out "$AR_RUN/packets/research"
```

新Research先分段读first_read.md，完整读原串和全部评论，只查原件形成独立判断，写research.first.md后返回。Main保留独立首读成果，续派同一席阅读context.md，在已完成研究的基础上对照本队及共同知识、补充调查、发展认识，形成research.md与必要草稿。真实支持什么就写什么，不强造Claim、阈值或行动。research.md保留Main创建的检查点前缀，完成时移除in-progress并只在末行保留一个complete标记。packet目录只读。

Research完整交付、退出写入后，Main生成Review入口：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet \
  --repo "$AR_REPO" --run "$AR_RUN" --role review --stage formal \
  --out "$AR_RUN/packets/review"
```

新Review先读first_read.md，独立原读和搜原件，写review.first.md返回。续派后读context.md，先形成自己的知识对照，再看Research稿。Review双向检查遗漏和越界，亲读关键原文及报告，写review.md、decision.json和最终论文。所有新增语义的处置必须对应真实结构化产物，格式见DATA_TOOLS.md。不能将“降级错误”变成“必须晋升”，也不能以0 Claim作为默认结果。

Main认真理解本轮研究及其知识价值，阅读原始材料、两席研究成果和关键依据，判断研究是否充分、论证是否成立、知识更新是否合理。发现重要遗漏、不充分的解释或其他实质问题，安排相应研究者继续研究。Review负责最终研究判断与定稿。复核完成且无未决分歧时自行提交，不等待外层审批：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
cat "$AR_RUN/receipt.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

按收据读取实际Claim/报告版本、observation_ids或observation_refs、语义与类别查询，确认研究内容真实可检索。只有本轮完成，下一项才能读取新知识。结构校验不证明推断正确，必须有两席实质判断。

## 专题与覆盖检查

有明确跨篇问题时可以用 `prepare-round --question ... --reports ID@版本 ...` 插入综合，使用synthesis packet及同样的两席流程。选定报告是入口，继续检索未引用原文、未分类语义、相反和未知结果，不只拼接旧摘要。综合不增加文章数，不为产量定期强凑综合。涉及多队的专题可以把具体问题和版本入口交研究蜂群，本队专题仍按原流程。各队及研究台的已发表成果通过共同目录自动发现，本队提交后正常推进。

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
