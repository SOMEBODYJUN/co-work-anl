# 工作台命令 · v1

从仓库根执行。只用 Python 标准库和 SQLite。默认库在 `.state/studio-v1/desk.sqlite3`。指定其他库时把 `--db 路径` 放在子命令前。程序向标准输出写 JSON，失败以非零状态退出。宿主实际启动代理、提供资料、核对设计并提交结果。命令只在调用时运行。

## 开工先看断点

已有快照先按 [首轮执行](pilot/README.md) 恢复。没有既有进度时，按下列顺序排入 [来源索引](source-index.json) 和 [建设前任务](tasks.json)。重复载入内容相同的文件不会重置进度。

```bash
python minecraft/tools/studio.py init
python minecraft/tools/studio.py load minecraft/design/studio-v1/source-index.json
python minecraft/tools/studio.py load minecraft/design/studio-v1/tasks.json
python minecraft/tools/studio.py status
python minecraft/tools/studio.py progress src-beipai
python minecraft/tools/studio.py context read-closing
```

`status` 返回四类记录数、各任务状态数、前 20 件可领任务和正在执行或阻塞的任务。单独载入这两个文件时有三条来源，25 单里 8 单可领、17 单等待。含首轮成果的库另算。`progress` 列每个已排窗口的版本、任务、状态和执行者填写的 `coverage`。窗口只代表已分配的范围。查看每单收据判断读了哪些页和图，别用任务数推算已读字数。

## 一次可复制的演练

下面在隔离的小库里跑一遍派发协议。输入是演练用原创设定，不增加书籍阅读进度。使用 Bash，所有临时文件放在忽略目录。正式设计时，宿主把领取结果里的 `context`、对应的 [角色提示](ROLES.md)、允许改动的路径和本次可读原件交给执行者，等它写完结果文件再运行 `finish`。

```bash
mkdir -p .state
demo=$(mktemp -d .state/studio-demo.XXXXXXXX)
studio_demo() {
    python minecraft/tools/studio.py --db "$demo/desk.sqlite3" "$@"
}
studio_demo load - <<'JSON'
{"tasks":[{"id":"demo-shift","title":"设计错班","lane":"A","tags":["09","河口集"]}]}
JSON
studio_demo claim --worker demo-a --id demo-shift > "$demo/packet.json"
lease=$(python -c 'import json,sys; print(json.load(open(sys.argv[1]))["lease"])' "$demo/packet.json")
studio_demo context demo-shift
cat > "$demo/result.json" <<'JSON'
{
  "summary":"交班时间让一张票有了两种用途。",
  "designs":[{
    "id":"demo-slip","title":"过班签","tags":["09","河口集"],
    "summary":"右键交给末班船工换近路，或留到明天和换班人核对货号。签收后在存档中注销该票。",
    "needs":[{"id":"demo-next-day","title":"再来时，换班人认哪张票","lane":"C"}]
  }],
  "gaps":[{"id":"demo-route","title":"让近路影响返程","lane":"B","refs":["demo-slip"]}]
}
JSON
studio_demo finish demo-shift --worker demo-a --lease "$lease" --result "$demo/result.json"
studio_demo scan-gaps --enqueue
studio_demo archive demo-shift
studio_demo show demo-shift
studio_demo snapshot "$demo/checkpoint.json"
python minecraft/tools/studio.py --db "$demo/resumed.sqlite3" restore "$demo/checkpoint.json"
python minecraft/tools/studio.py --db "$demo/resumed.sqlite3" context demo-route
```

末尾应有 `demo-route` 和 `gap-demo-next-day` 两件可领任务，原单归档。后者在结果的 `designs` 中交回 `demo-next-day` 卡。演练只验证状态流转。下一位工作者可以直接从 `context` 中看到过班签的规则。

## 一单怎样流转

| 命令 | 调度动作 |
| --- | --- |
| `claim --worker NAME [--lane A] [--id ID] [--ttl 1800]` | 只领前置已完成的任务。优先级从大到小，同分按 ID。返回 `task`、`context`、`lease`、`worker`、`deadline`。无匹配返回 `task: null`，明确指定的任务不可领则报错。只有领取者拿到租约。 |
| `context ID` | 随时查看本单、共同文件入口、直接依赖摘要、引用及其后继版本、依赖产物、相同标签的卡和最近三份完成摘要。直接卡片前 20 张给全文，余下列在 `additional_ids`，标签关联最多六张。旧任务仍引用原 ID。根据 `superseded_inputs` 决定是否开改版单。 |
| `renew ID --worker NAME --lease KEY [--ttl 1800]` | 从当前时刻重新计秒。时间戳为 UTC Unix 秒。领取和续期默认 30 分钟。 |
| `release ID --worker NAME --lease KEY --reason TEXT [--block]` | 失败时带原因退回。加 `--block` 立即阻塞。每次成功领取算一次尝试，默认第三次未完就阻塞。下次调用时回收已过期租约。 |
| `retry ID --reason TEXT` | 已解决原因后重排阻塞任务，重新计次，保留过往事件。 |
| `finish ID --worker NAME --lease KEY --result FILE` | 一次事务中写回卡、派生任务和收据。文件也可用 `-` 从标准输入读。校验失败全单回滚，修正后用有效租约重交。 |
| `archive ID` | 只归档完成单。下游仍可领，原卡、窗口和收据都保留。 |
| `show ID` / `search 词 [--limit 20]` | 查一张卡全文或在卡片 JSON 中查字面子串。任务详情另含事件、状态和收据。按动作及后果做语义查重由执行者负责。 |
| `impact ID` | 沿登记的引用、读取、前置、修订反向追踪。库外工程文件由负责人按 ID 另查。 |
| `scan-gaps [--enqueue]` | 从当前设计的 `needs` 汇总缺少的明确目标卡。默认只预览，带开关建单。 |
| `snapshot FILE` / `restore FILE` | 原子写入 JSON 断点或恢复到空库。恢复会核对版本、摘要、任务状态和卡片引用。 |

任务状态依次为 `waiting` 等前置，`ready` 可领取，`running` 有效租约，`done` 已完成，`archived` 已归档。失败可转 `blocked`。同一数据库可由多个本机进程共用，领取与回写在 SQLite 写事务中串行。不同机器上的快照库不会自动合并。交接时只让一个库继续派单。

## 进出库的数据

`load FILE` 使用 UTF-8 JSON。文件可为来源数组或只包含以下一个或多个键的对象。每个键对应数组，`load -` 可读标准输入。卡片允许附加领域字段，核心键如下。

| 键 | 必填与可选 |
| --- | --- |
| `sources` | `id,title,kind,locator,summary` 均为非空字符串。完整原件给出 64 位十六进制 `sha256`。只有书目信息的先写获取状态，别捏造文件摘要。 |
| `knowledge` | `id,title,summary`。整理原件时附 `refs`、`locator`，可带别名、标签、上下文和未解问题。 |
| `designs` | `id,title,summary`。按 [设计规格](SPEC.md) 写动作、反馈、MC 接口与验收。机制同样用设计卡。可直接引用来源。 |
| `tasks` | `id,title,lane`。另给输入、输出、验收。可加任务 ID 数组 `depends_on`、`priority` 整数 0 到 100（默认 50）、`max_attempts` 正整数（默认 3）、`reads` 和 `read_version`。 |

- ID 全库唯一，不含空白。同 ID 同内容重放不新增，异稿拒绝写入。相同文件摘要用同一来源 ID。版本变化用新 ID 和 `supersedes` 指向上一张同类卡。一个旧版只接一个直接后继。任务变更新开单，保留原记录。
- `tags` 和 `refs` 使用字符串数组。`refs` 指向已登记或同一批次的来源、知识或设计。任务前置只写 `depends_on`。设计间可互引，前置与改版链禁止成环。
- 阅读任务例如 `"reads":[{"source":"src-beipai","locator":"u2:p11-22"}]`。段号从 1 开始，两端都计入。图页用 `u73:page`。同源同读取版本的标准段号、整页会做重叠检查。其他自由定位只做统一大小写、空白和字形后的全等查重。默认 `read_version` 为 `v1`，专项重读在任务里另设版本并给出理由。代理仍须检查图版、跨版与异名重复。
- `finish` 必须给 `summary`。可同时交 `sources`、`knowledge`、`designs` 和 `gaps`，后者直接是任务数组。记录实际阅读时另给 `coverage` 和未读位置，随其他扩展字段一起保存在 `receipt.notes`。重复交同一规范化结果且执行者不变会返回原收据。收据里 `outputs` 包括复用对象，`added` 只记本次新增。
- 能明确说出缺哪张设计卡时，在设计里写 `"needs":[{"id":"目标ID","title":"补什么","lane":"B"}]`。扫描按目标 ID 合并需求并保留来源引用。尚未排单的生成 `gap-目标ID`，其 `target_design` 指向要交的设计。已有明确目标单不会重复创建。新发现的同目标来源可在下一次扫描里看汇总。无法规则化的缺口由代理判断，直接写到 `gaps`，两处避免重复派发。

## 停机与恢复

先完成或退回在办单。快照不含租约字段。若仍有在办单，原库租约不变，新库该单为阻塞，先确认旧执行者已停，再用 `retry`。还原后查 `status`、`show` 和 `progress`。同库重放完成结果不重复创建后续任务。

快照逐字保留卡片、备注、原因、工作者名和收据。使用项目内角色代号。仅写可公开的定位、原创摘要和设计。私有原件、提取页、机器路径、凭据与领取包都留在授权工作区，提交快照前核对正文。快照摘要可检测损坏，不能验证谁写了内容。另见 [原件接入](SOURCES.md)。

```bash
python -B -m unittest discover -s minecraft/tests -p test_studio.py -v
```
