# C00 本地接手试验专用

试验日期为 2026-12-14。本目录只演示第三批接手，不代表外部 Work 已认领或完成任何工单。试验执行者为 /root/design_b3_cold，试验只读预览及自带原件。这里的 P 指向首次阅读时的 College_Analysis_Next_Work_20261214，R 指向本席解包副本。路径和哈希见 input_manifest.json，原预览关键文件留在 ../first/view/，脚本输出及核查见 ../log/ 和 ../checks.json。

## 版本与权限

压缩包 inputs/01-College_Analysis_AB_20261214.zip 的 SHA256 为 26c73fe757130bfc078174fa1ca51706ea669ded69afeaeab51a791aa1d66d46。../run/input/SNAPSHOT.json 记载分支 college-analyses、归档提交 2c8b71d7191aad318ff9a8003a55bee749741953。按 FILES.csv 核过 2,844 份文件，无大小或指纹差异，无额外仓库文件。解出的 R 没有 .git。现有工作树 HEAD、远端状态、晚于归档的文件差异和当前在办席位均未取得，不得从外层工作区或历史日志填入。未操作远端。

本次目标只限核真实入口并模拟交接。后续正式执行应以 P 的 START_WORK、ROADMAP、ACCEPTANCE 和共同说明为本轮任务，接最新真实工作树，经核对继承已完成项。R 的 AGENTS、CURRENT_DECISIONS 和两边历史段落用于还原来源。旧称“最新”的配置、授权及任务次序不直接生效。历史“F000漏六”“八长例被删”已撤回。F000的五对已在后续结构排除，B8404另两对按新HEAD逐处核实。

## 已核断点、输入与工具

- A 根是 R/research/A/20261212_language_study/。已读 RESUME 与 README_TOOLS。48篇开发和24篇留出已交，23篇全路线成组。旧题不再作新题。tools/corpus.py 已建缓存并用 guided 查询及 thread。实际搜索第二项的 ZH-01FABC8710 见 ../first/guided.md。旧 mask 不保护新来源族。独立试验必须另设边界。
- B 根是 R/research/B/20261213_quant_study/。已读 RESUME、TECHNICAL_STATUS、MEASUREMENTS。归档最新节称本轮已交待审，下面旧段提到“仍在进行”，不能据此判断今天有人在线。已读 entry/initial/matrix.csv 表头及前两行，实际读入 joint_followup/structure/transfer/results/ledger.csv 的861行，另对第97行抽核，A056 专业“数学”、方向码“AI”，旧权重结果会随对象裁决和可比群体改变。18人23人季231项只用于知情回顾。命令重放了原诊断，尚未复核全体报考专业。
- R/data/sources 下 articles.jsonl 有2234篇，SHA256 a7f7aa3dbdb5cea42fb825e6316002e785de5fc9739849f15092662e849346e5。comments.jsonl 有6254条，SHA256 362c43f6805b85f2e98fa268c1cdd2ce06fdf695f2ec1e341bf054eb6158e3ae。本次扫描整串含标题3061413字符，并未深读全库。
- 当前试验使用 Python 3.12.16、SQLite 3.55.0、numpy 2.3.5、scipy 1.17.0 与 scikit-learn 1.8.0。公开七条命令可执行。当前解释器未直接发现 recordlinkage、qlib 模块，本次未试安装，也没有运行结构 union 或新的 Qlib 试验。历史独立验算保留原归属。指定席配置 gpt-6.3-astra / ultra 以主控实际派工记录为准，取得共同文件，未自动继承全部历史。

## 认领模拟和下一检查点

仅在 TASK_CLAIMS.csv 副本将 C00 记录为本席模拟，并在缺真实 HEAD 和两边互读的节点保留 blocked。其他12行未认领。本地重放和模拟交接已完成。正式接手时第一位主控核现有 HEAD、真实在办目录与冲突、两边互读确认后再解除该项。若 C00 已有人做，另一边先提交自己情况，等同一份 CURRENT 发布再读。不从头做第二份。

正式版只派当下可启动的单。A00 锁定两小批试验与问题来源，A02 并行恢复工具，A01先做已有能力范围内的人工核验小批。B00只修仍存在的断点，B01按具体问题生成对象，B02等该问题的对象及其依赖值，其他部分可并行。B03、B04各按证据就绪程度启动，B05绑定具体内容。A03要有A00与A01小批，G00按A/B分别独立新题，G01只扩有相应证据的范围。后续各自输出到新目录，不会覆盖冻结路径。本模拟不占用这些任务。
