# 窥市寻真 · 执行包

包内提供原始 Markdown ZIP（1,508 篇）、固定版 genagents、中文编码器、参考 token 数据和 CPython 3.12 Linux x86_64 的离线依赖。启动需要 Linux、Python、pip 和 libseccomp。用于正式学习的宿主须能用指定配置创建独立工作者、共享运行目录、上传文件，并在继续工作前发出用户可见的进度消息。Python 负责记录流程和文件，Pro 主控负责实际派工、上传和发消息。

```sh
python BOOTSTRAP.py
```

已有运行用 `python BOOTSTRAP.py --run /原运行目录`。若换了路径且只有原 `run.json` 和已交付的 ZIP，用 `python BOOTSTRAP.py --run /新目录 --restore-plan /原run.json`。新运行首次启动会核对本地依赖，建立 1,508 篇的 264 批计划，再显示当前工作。保留运行目录和 `run.json`。每个新版批次 ZIP 也带原计划 `RUN_PLAN.json`，可用它重建。仅重新读取当前状态时可直接用下面的 `next`。

## 主控循环

以下命令都从包根运行，把 `RUN` 换成当前运行的绝对路径。

```sh
python tools/author_clone/author_work.py --run RUN next
```

| 当前状态 | 执行 |
| --- | --- |
| `spawn_worker` | 按 `spawn_config` 新建代理。宿主支持时使用 `fork_turns: none`，保持工作者独立。从宿主真实派工结果取得 `agent_id` 或实际路径，原样保存 JSON。在公共命令前缀后执行 `bind JOB --agent-id ID --model gpt-6-astra --reasoning-effort max --host-result SPAWN.json`。把输出的 `command` 与 `worker_instruction` 一起发给这个代理。 |
| `resume_worker` | 现任仍在运行就等它保存完成。现任已经停止时，派真正的新代理，用 `bind JOB … --replace` 后把命令发给接续者。 |
| `resume_legacy_worker` | 用该批旧版工作者命令接续。需要替换时先执行 `bind JOB … --replace`，再给新工作者发原包内命令，运行目录与 `worker.json` 仍指向原运行。 |
| `seal` | 执行 `seal JOB`，核对原文、学习记录和有效响应，随后重新取 `next`。 |
| `deliver` | 用宿主上传输出中的 `package`，按下一节登记上传，随后取 `next`。 |
| `announce` | 逐字发出 `notice` 作为本对话的可见进度消息，再执行 `accept JOB --posted-link '实际链接' --notice '已经发出的完整消息'`。立即继续 `next`。 |
| `recover_delivered_package` | 通过返回的交付信息取回相同字节的 ZIP，再执行 `recover JOB --package /取回的文件.zip`，然后取 `next`。 |
| `ready_to_answer` | 所有批次及累计档已交付。可以按下节恢复并回答新问题。 |

表中公共命令前缀为 `python tools/author_clone/author_work.py --run RUN`。每份新批次 ZIP 的 `BATCH_NOTES.md` 是工作者实际保存的认识正文，附篇号和段号。已有旧 ZIP 可用 `inspect JOB` 读同一份正文。工作者处理长请求时要从完整 JSON 分段读取 `native_prompt` 和 `user_fidelity_instruction`。用宿主自己的模型生成响应，按工作者说明写回。遇到截断或时间限制，用已接受的响应和快照接续，读完当前请求再提交完整响应。

### 上传后立即发回用户

1. 真实上传调度结果中的确切 ZIP。保存同一次上传返回的原始结果。
2. 在本机新建回执 JSON，字段为 `library_file_id`（真实上传返回的 ID）、`filename`（本地 ZIP 文件名）、`package_sha256`（来自 `next`）、`upload_result`（未改写的成功返回对象）。上传宿主给出可打开的 ChatGPT 文件链接时，加 `download_url`。执行 `upload JOB --provider-receipt RECEIPT.json`。
3. `next` 现在给出一次 `announce`。在本对话实际发出返回的 `notice`，再执行表中的 `accept`。宿主消息如被拒绝，保留 `upload.json`，稍后重发同一个链接。主控负责确保消息确实发出。程序能核对 ZIP、上传记录和消息内容，消息是否显示由宿主管理。
4. `next` 会从原计划继续。不要一口气领几批以后再集中发。

### 已经在跑的旧版本

将新包解压到旁边，用 `--run` 指向现有运行。先逐批补交已有 ZIP。只拿到 ZIP 时用 `recover JOB --package ZIP` 安装原文件。旧版在本机登记的记录仍可查，但正式补交走上面的上传和发消息步骤。旧程序已写出 `execution.json` 的批次可用新主控封存。正在处理中、尚未完成的旧批次要用当时的工作者命令和代码完成，沿用原请求与快照。一次只让一个主控调度。补完该批后，新主控继续派下一批。

## 取出作者档案并提问

在新目录中直接恢复既有作者档时，先执行 `python BOOTSTRAP.py --preflight-only` 准备本地依赖。下载并保留交付的 `profile.zip`。其中 `AUTHOR_CONTEXT.md` 以 300,000 个 `o200k_base` 参考 token 为上限，实际长度记在 `AUTHOR_CONTEXT.json`。原文和全部已保存认识留在原生状态。宿主输入空间允许时，可直接使用这份 Markdown。下列问答入口会从完整档案按题选取认识和原文。

```sh
python tools/author_clone/author_work.py --run RUN restore-profile --package PROFILE.zip --output AUTHOR
```

主控按当前会话新建真实回答工作者，保存真实派工结果。用相同的 `--profile`、`--output`、`--question`、`--model` 和可选时间参数先绑定，再把问答命令发给该工作者。给不同问题用不同输出目录，接续同一问题沿用该目录。

```sh
PYTHONPATH=.runtime/author-clone python tools/author_clone/persona_product.py bind-answer \
  --profile AUTHOR --output ANSWER --question '在这个情景下，作者会先看什么？' \
  --model gpt-6-astra --reasoning-effort max --agent-id ID --host-result SPAWN.json

PYTHONPATH=.runtime/author-clone python tools/author_clone/persona_product.py ask \
  --profile AUTHOR --output ANSWER --question '在这个情景下，作者会先看什么？' \
  --model gpt-6-astra
```

把第二条命令和 `worker_instruction` 给已绑定的工作者。回答完成后读取 `answer.md`。追问时在两条命令同时加入 `--prior-answer 旧目录/answer.json`。站在历史日期提问时，两条命令都用 `--as-of YYYY-MM-DD`。按出处回查时执行：

```sh
python tools/author_clone/persona_product.py source --profile AUTHOR --answer ANSWER/answer.json --id A0001-1
```

查看作者上下文中的段落时省去 `--answer`，用上下文标出的实际段落编号。
