# B 当前数据小包｜先读这里

版本日期：2026年12月11日。先用 `application_analysis_wide.csv` 看一条具体申请，再用 `current_fusion.sqlite` 回查状态、依据和原文。数据库是本包的主入口；CSV是同一版本的派生宽表。

这份小包用于查人、查项目、查阶段、查证据及选择分析入口。当前库的扩充没有把旧模型验证自动推广到全库，也没有形成已经成熟的录取概率工具。

## 五个文件，从哪里看

|文件|用途|
|---|---|
|`README_先读这里.md`|本说明、三个可运行查询与使用边界。|
|`current_fusion.sqlite`|当前数据、证据、原文、复核记录及冻结数据层；只读打开即可。|
|`application_analysis_wide.csv`|每个当前申请、活动或意向对象一行，适合筛选和查看。复杂证据列保留JSON文本，空白不能填成0。|
|`queries.sql`|原样保留的7条现成查询，含哈工威、山大/厦大、人大、跨文补充、零结果、来源质量和正文/评论者区分。|
|`SHA256SUMS.txt`|前四个文件的SHA256校验值；清单不包含它自身。|

本包数据库SHA256：`0b3ead20613cc42e033e792a9e94895492c8c1429d7352b86af691fd9b1c3f50`。

## 先认清数据单位和筛选口径

当前有 **1,229个申请、活动或意向事件对象**、**486个来源人物/主体组标签**、3,462条事实、4,318条证据、6,921条状态声称和101条历史处置。486包含申请者、评论者、咨询者、相关人物及纵向职业人物，不能当成486名独立建模申请人；1,229也不能直接作为已提交申请分母。同一事实连到多条证据时，联表行数可能多于事实数。

|可直接使用的入口|本版本行数 / 主体组数|实际含义|
|---|---:|---|
|`application_analysis_wide WHERE include=1`|861 / 119|含历史编码的招生入口；综合主体、具名学校、提交、活动进入端点、招生效力、来源与待核合并等条件。|
|`admission_entry_current_supported`|140 / 32|该入口的提交与活动进入端点由当前直接证据或有依据推断支持。|
|`admission_entry_observed_only`|13 / 4|该入口的提交与活动进入端点只取当前直接观察层。|

这些筛选不是所有字段均已核实的标签。即使一行进入较窄的入口，其offer等其他端点也可能未知、冲突或仅有继承编码。`current_source_quality_filtered_applications` **只做来源质量过滤**，不能代替上述条件，不能当作全合格样本。`include_activity_entry`的口径更宽，还包括活动性质，不等于招生入口。

使用时先确定具体端点和研究问题，再查看 `endpoint_reason`、`evidence_level`、`submission_evidence_level`、`endpoint_evidence`。入口筛选不保证背景在当次申请前已经可得，也不保证独立抽样；背景须另查 `temporal_provenance` 的 `exact_asof_verdict`、`source_basis` 和 `needed_check`。

## 三个已验证可运行的查询

在终端进入解压后的目录，复制下面整段运行。只需Python 3标准库，无需安装第三方包。脚本以只读方式打开数据库，依次输出三个查询的JSON结果。

```bash
python - <<'PY'
from pathlib import Path
import json
import sqlite3

db = Path('current_fusion.sqlite').resolve()
with sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1', uri=True) as conn:
    conn.row_factory = sqlite3.Row
    queries = [
        ('1_招生入口口径', '''
            SELECT '含历史编码' AS scope, COUNT(*) AS rows,
                   COUNT(DISTINCT person_id) AS source_person_groups
            FROM application_analysis_wide WHERE include=1
            UNION ALL
            SELECT '当前直接或支持推断', COUNT(*), COUNT(DISTINCT person_id)
            FROM admission_entry_current_supported
            UNION ALL
            SELECT '仅当前直接观察', COUNT(*), COUNT(DISTINCT person_id)
            FROM admission_entry_observed_only;
        '''),
        ('2_山大厦大项目与阶段', '''
            SELECT application_id, person_id, school, campus, department,
                   program, degree, phase, detail_basis, source_docs
            FROM current_application_detail
            WHERE school IN ('山东大学', '厦门大学')
            ORDER BY person_id, phase, school, program, application_id;
        '''),
        ('3_哈工威案例事实与原文证据', '''
            SELECT fact_id, person_id, application_id, feature, value,
                   phase, source_id, quote, span_valid
            FROM current_fact_evidence
            WHERE application_id='M01-B-v0.1:A00063'
            ORDER BY fact_id, evidence_id;
        '''),
    ]
    for name, sql in queries:
        rows = [dict(row) for row in conn.execute(sql)]
        print('\n' + name + '：' + str(len(rows)) + '行')
        print(json.dumps(rows, ensure_ascii=False, indent=2))
PY
```

本版本结果分别是3行口径汇总、66行项目阶段记录、9行事实与证据。第二项展示山大和厦大具体项目，不能单凭这66行推出校级难度排名；第三项保留“考核名次第三”和“最终未接收”的不同观察，没有识别出唯一原因。需要同一人的比较时，按 `person_id` 加条件，并保留 `phase`、学院、项目及活动性质。

如果已有SQLite命令行，可运行本包全部7条原查询：

```bash
sqlite3 -readonly -header -csv current_fusion.sqlite < queries.sql
```

## 怎样处理依据、推断、继承和未知

|字段或表|读取规则|
|---|---|
|`*_observed`|当前材料直接支持的状态，仍可能来自自述；不代表招生机构独立核验。|
|`*_inferred`|保留推理依据的支持推断，例如参加正式考核意味着存在活动进入机会。|
|`*_inherited`|旧B9编码，保留历史来源，不自动升级为当前直接证据。|
|`*_contextual`|宽口径上下文解释，单列保存，不并入严格端点。|
|`*_value`、`*_current_inherited_conflict`|合成值须连同分层值一起看。新旧冲突时保留冲突和相应 `*_basis`，不取最新非空值覆盖。|
|`application_state_claims`|按 `application_id` 回查 `field/value/basis/origin/record_id/is_inference`。`basis`记录依据，不是置信度分数；不要仅凭字符串前缀判断是否推断。|
|`detail_basis`、`program_detail_claims`|查项目字段从哪里来；未知学院、方向、学位不要凭学校名补齐。|
|`facts → evidence → source_documents`|由 `fact_id=owner_id` 且 `owner_type='fact'` 找证据，再用 `source_id` 查原文。`span_valid`验证定位，不等于语义正确或经历真实。|

状态列中的SQL `NULL`、CSV空白以及文字 `unknown` 均按其字段定义保留未知，不等于失败。0只表示相应端点、相应证据层的否定，仍需读依据。“未报告offer”不等于机构明确拒绝；邀请、参加、优营、导师愿接收、正式录取与最终选择不可互换。空学校或只有总量的失败记录在 `counts`、`reading_portfolio_counts` 中保留，不能拆成虚构学校申请。

## 冻结实验与当前库的边界

数据库内 `frozen_b9_events` 保存旧全方向1,026条事件，`frozen_model_rows` 保存核心314条，`frozen_known_model_302` 才是已知邀请结果的302条冻结记录。原评价涉及72个人物标签、71个验证组；同人同阶段排序可比的只有18人、382对。两套划分复用这些记录，不把样本数翻倍。

当前纠错、扩充与来源标记没有重写旧冻结实验。当前1,229对象不等于新的全库已验证模型样本；本包也不把旧302条上的指标当作当前全库预测能力。完整研究解释和独立数值复核在完整交付包中的 `work/research_run/FINAL_REPORT.md`、`work/agents/verify04/report.md`，本小包不重复附带。

## 已知尚未解决的事项

- 15条候选合并仍待核，见 `unresolved_review`；36条投影复核记录保留在 `projection_review`。未知身份、项目和院系不凭空补全。
- 逐申请时点的背景可用性尚未全部证实。阶段先后不等于某条结果在下一次提交前已知，回忆中的信息不能倒填早期申请。
- 自报AI生成来源对应9个合并事件对象在当前来源过滤中排除，但同源声称仍保留。冻结预测的评价剔除未消除该来源在旧训练中的影响。
- 数据来自被报告的经历，发帖选择、只列成功、未具名失败与项目稀疏仍限制总体推断。来源人物标签不自动独立，严格入口也不能当作随机样本。
- 本轮登记完整阅读54篇不同正文及298条现有评论；2,234条正文来源是冻结语料索引范围，尚未完成全量统一质量处理。当前库更多记录不等于更多独立、可比较的申请者。

需要继续追查时，用本库的 `history_disposition` 查101条历史处置；本包的现成查询可以直接使用，未解决项应继续保留到具体分析中。
