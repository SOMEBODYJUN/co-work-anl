# 用现成 LLM 学习《窥市寻真》

Work 主控按批调用现成模型。genagents 提供记忆、重要性评分、反思、检索、答复模板和原生存取。文章适配保留全部 Markdown，按可回查的段落送入原生函数，另外记录精确的段落指针和发表时间。模型权重保持原样。ThinkPersona 和 Second Me 留作方法对照。TwinBench 用于按观点、推理和语气比较回答。

学习吸收作者怎样看问题、怎样解释人的行动、怎样推到判断、怎样取舍和表述。作者自己的验证方法随论证保存。模型的工作是忠实重建作者，无需对原文观点另行查证。文字不足以说明图表时，依据已有文字记录其覆盖范围。

## 从一个入口推进

在仓库根目录准备固定源码和本地编码器。BGE 是已训练好的编码器，仅执行向量推理。用它时，运行人物流程的 Python 进程限制联网。

```sh
git submodule update --init tools/author_clone/upstream/genagents tools/author_clone/upstream/TwinBench
python -m pip install --target .runtime/author-clone -r tools/author_clone/requirements.txt
python tools/author_clone/download_bge.py .runtime/bge-small-zh
python work.py author --run private/author-formal init --archive /path/articles.zip --mode formal
python work.py author --run private/author-formal next
```

Work 主代理重复读取 `next`，直到得到 `answer_or_evaluate`。命令会给出实际工作目录、文章编号、模型配置、工作者命令和将要交付的文件。

| `next` 返回 | Work 主代理执行 |
|---|---|
| `spawn_worker` | 按返回的模型配置创建新的工作者。保存工具返回的真实 JSON，再调用 `bind <job> --agent-id <真实身份> --model <实际模型> --reasoning-effort <实际级别> --host-result <刚保存的JSON>`。把 `bind` 返回的命令和工作者说明交给该代理。 |
| `resume_worker` | 同一工作者仍可接续时，让它继续。该工作者已停止时再创建新的，重复绑定命令并加 `--replace`。已接受的真实请求和快照保留，接续者只处理未完成的部分。 |
| `seal` | 运行 `seal <job>`。程序重新核对全部原文片段、两项反思、指定模型身份、快照及响应记录。 |
| `deliver` | 将返回的 ZIP 持久交付，再运行 `accept <job> --received <持久副本绝对路径>`，或提交服务的实际回执 `--provider-receipt <回执JSON>`。后者从同一次真实上传取 `library_file_id`，附上传的 ZIP 的 `package_sha256`，有真实文件名时也写入 `filename`。主代理写回执，工作者不替代上传服务。 |
| `recover_delivered_package` | 取得这批已交付的精确版本。运行 `recover <job> --package <收到的ZIP> --received <持久副本>` 或使用原服务回执。从原始 `run.json` 重建目录时，`init --restore-plan <保存的run.json>` 需要同一原文 ZIP 和原批次配置。 |
| `answer_or_evaluate` | 已获得累计人物状态。使用下面的恢复和回答入口。 |

各子命令共用前缀 `python work.py author --run private/author-formal`。第一次派工前持久保存 `run.json`。保留每个实际交付引用，便于换工作目录恢复。原始文章包是共同输入，无需逐批重复交付。人物状态、模型回复和原文都放在私有目录。

正式工作者使用 `gpt-6-astra` / `max`，流程检查使用独立运行目录和 `gpt-6-sol`。无需另外训练模型。字符预算是本地执行配置，`next` 会把该配置传入展开后的实际请求检查。超限时原文与有效快照保留，主控按错误确认预算后接续。

## 批内学习与跨批综合

批内沿用上游重要性和反思生成。工作者先从完整文章学习判断，再从同一材料学习表达。每条认识指向实际支持它的片段。判断任务合计覆盖每篇被分派的文章，文本材料很少的文章也可据实归并记录。两个步骤有各自的可恢复状态。

中间快照用于断点恢复。只有两项任务齐全且全部原文可逐字节还原的版本才可封存。合并从每批交付的 ZIP 读取，验收完整计划、模式和编码器。原有反思与原文全部保留。综合把逐批认识按时间组合，每层用有限数量的输入调用原生反思，把重复方法和不同条件放在一起，再生成会进入每次回答的累计认识。已接受的模型响应可重放，累计原生状态只在合并和综合完成时写入。

## 换目录后回答

```sh
python work.py author --run private/author-formal restore-profile --package /path/profile.zip --output private/restored-author

PYTHONPATH=.runtime/author-clone python tools/author_clone/persona_product.py ask \
  --profile private/restored-author --output private/new-answer \
  --model gpt-6-astra --agent-receipt /path/answer-worker.json \
  --bge-model-dir .runtime/bge-small-zh \
  --question '给定一个新的市场情景，作者会先看什么，再怎样作判断？'
```

`ask` 把累计认识与本题原文送入上游答复模板，由实际 Work 代理生成答复。指定 `--as-of YYYY-MM-DD` 时，程序在检索前排除较晚发表的材料，以及使用过这些材料的反思。回答附带本次引用的段落编号和精确字节位置，用 `source --profile <恢复目录> --answer <answer.json> --id <段落编号>` 可直接展开对应原文。要查看组装给 GPT 的消息，将 `ask` 改为 `render-injection`。原来的 `--state` 和 `export-personality` 仍能读取早期整篇记忆的小样。

新答复应选择不同于学习批次的情况，先准备相关作者原文段落作为评价依据。给同一型号的两个独立工作者同一个问题，一个用人物档案，另一个通过 `author_evaluation.py baseline` 直接回答。用第三位工作者处理 `author_evaluation.py judge` 发出的匿名对照请求。输入的案例 JSON 包含 `question` 与 `references`，每条引用含恢复目录中的相对 `file`、`article_sha256`、`byte_start`、`byte_end`。评测使用固定版本的 TwinBench 评分准则，比较作者的立场、推理和语言。答复留存与评测得分是独立记录。
