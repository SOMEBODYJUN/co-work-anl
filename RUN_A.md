# 方向A运行与接续

在包含本文件的包根运行。当前任务给定运行范围、实际模型和实验或生产数据库；工具从数据库与目录恢复进度。研究方法由SKILL指向的认知原文提供，数据与引用格式见`research/A_rolling/DATA_TOOLS.md`。

## 加载主控

```sh
AR_REPO="$(pwd -P)"
AR_DIR="$AR_REPO/research/A_rolling"
AR_DB="$AR_DIR/state/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
python3 "$AR_DIR/refresh_context.py" --db "$AR_DB" --mode startup
```

实验时将AR_DB设为隔离副本。新Main分段阅读返回的read_now文件；同会话周期刷新使用`--mode periodic`，只更新知识与进度。上下文重建或研究方法改变时使用`--mode resume`，重新加载现行方法。

## 当前一项

刷新结果列出与当前数据库base相符的未完成目录。先核对其中的实际交付、宿主会话与状态：已提交轮从数据库接续，未完成节点保存已有研究；需要重新独立阅读时使用新的尝试目录，原成果仍保留。只允许一个尝试成为该轮正式提交。

搬迁后在实际位置重建packet。旧packet作为当时运行记录留存，新Research包可以另选版本路径；本次Review包使用本轮标准`packets/review/`，以便提交程序核对其接收的Research稿。已有旧Review包时先整体归档。

没有待恢复项时，设AR_RUN为未占用的轮目录：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" prepare-round --out "$AR_RUN"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet --repo "$AR_REPO" \
  --run "$AR_RUN" --role research --stage formal --out "$AR_RUN/packets/research"
```

prepare-round按真实队列优先取复读，再取新篇。它返回done时，本任务的文章队列已经耗尽。现有数据库已经包含原文与已提交知识，接续使用现有库。

## 两席与交付

用宿主实际模型和独立会话能力调度Research与Review。Research先读first_read.md完成独立原读并返回，同一席续派读context.md继续知识对照和研究。Review也先完成自己的first_read任务，再续派context；它先留下自己的知识对照，随后看Research稿。新会话恢复读取该席方法与已有工作，会话关系按真实调用记录。

Research完成文件后调用finish-research，程序完成交付状态转换。随后生成Review包：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" packet --repo "$AR_REPO" \
  --run "$AR_RUN" --role review --stage formal --out "$AR_RUN/packets/review"
```

Main按主控研究任务亲读与核实，Review完成定稿后顺序提交并据收据读回：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" round-commit --run "$AR_RUN"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status
```

每次只有一个写库者，本轮正式提交后再准备下一项。提交工具检查引用、版本和事务，Main及两席负责证据含义与推断。遇到实质分歧继续查证；工具错误修复相应节点，保存真实原因和已完成部分。

## 专题、刷新与保存

有明确跨篇问题时，用`prepare-round --question 问题 --reports ID@版本 ...`准备综合，两席使用`--stage synthesis`。综合直接读取context.md中的专题任务与方法，独立研究后再比较，无单篇首读节点。综合不增加文章覆盖计数。量化研究使用其独立SKILL入口与已有语义证据。

按status.reading_progress提示周期刷新，恢复会话时核未完成节点；以下命令用于一致快照与可读导出，输出位置由本次运行选择：

```sh
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" backup --out "$AR_SAVE/knowledge.sqlite"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" status > "$AR_SAVE/status.json"
python3 "$AR_DIR/knowledge.py" --db "$AR_DB" export --out "$AR_EXPORT"
```

备份使用未占用路径。因额度或宿主中断时保存当前节点与剩余量，下一会话接续。全库任务以`status.coverage.done`为完成条件；实验按其运行范围验收，分别报告实际阅读、提交、量化输出和仍未解决的问题。
