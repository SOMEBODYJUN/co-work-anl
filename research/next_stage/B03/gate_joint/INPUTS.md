# 复用同作问答计分

从仓库根目录运行 `python3 -B research/next_stage/B03/gate_joint/run.py <新输出目录> --heldout <仓库内新测量目录>`。省略 `--heldout` 时复算本批。新目录须含下列三份 UTF-8 管道分隔表。表头按代码块逐字保留。测量表可为空，但保留表头。简历面没点名、正文只列例题、题主和答主各讲一段等边界可以保留，每行至少找一处原文。

```text
observations.psv
gate|source_id|work|round|program|route|route_known|link|exposure|tasks|task_complete|answer|outcome|notes

profiles.psv
source_id|work|carrier|rank|cet6|paper|action|as_of|notes

evidence.psv
gate|source_id|role|quote
```

- `gate` 用未占用的记录 ID。`source_id` 用正文 ID。一个 `work` 只在一篇正文绑定同一件材料。同场多件作品分别写，记录共用场次和结果。开发和留出目录均可放 `shared_sessions.psv`，表头为 `gate|session|reason`。同一真实场的其他作品用各自行的 `gate` 连接到同一代表行的 `session`，填写原文依据，代表行无需映射自身。覆盖表按场去重，清单分数仍按来源族平均作品行。同来源族不能同时出现在开发和验证数据中。
- `link` 取 `exact`、`context`、`unclear` 或 `different`。前两者要有作品档案，以及同一行的 `work` 和 `task` 证据。后两者保留无法连接或明确另作的理由。
- `route` 取 `assigned`、`mentor`、`panel` 或 `unknown`。`route_known=1` 需 `route` 角色引文说明事先可知。`exposure=1` 需 `exposure` 引文说明在提问前见到或展示作品。明确未见用 `0`，不明用 `?`。前者在考前判断，后者可以发生在面试之中。
- `tasks` 用 `O+C` 等加号分隔编码，含义见 [设计](DESIGN.md)。确实没问用 `-`，只问行政信息或其他范围外要求用 `X`，题型未定用 `?`。`task_complete=1` 只用于原文详述的同作提问段。确认了同作才计分。资格、作答、结局各自取证，`answer` 或 `outcome` 标有信息时需各自角色引文。结果按同关写 `pass`、`fail`、`wait`、`withdraw` 或 `?`。
- `as_of=dated` 表示文章支持具体行动在该关之前。全季回顾用 `retrospective`，不能定用 `unknown`。保留背景原值。证据的 `quote` 是正文或对应串文本内唯一出现的连续片段，保留原字符。脚本检查锚点和键，理解仍须回原文。

先检查 `coverage.csv` 的验证行。两篇都没有能评分的作品时，`comparison.csv` 的验证均值应为空，数目为零。若可评分，再从 `scores.csv` 找同一行的四种清单，按来源族比较。`pairs.csv` 只存已连接为同一作品且来自不同场次的对。

考前只知道时点、语言、携带材料时，不能据此把导师或院系路线设为已知。作答所用英语与考前通知的英语分开测量。对于只报「提升是多少」的问法，先保留原话，必要时比较是否纳入 V。
