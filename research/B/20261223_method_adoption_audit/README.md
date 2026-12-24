# 三个项目的完整采用与 Work/Codex 接入核对

日期：2026-12-23。项目基准：`college-analyses@b67c511b24f47c444f1aa015085b675959fd4774`。

结论：撤回此前把 SGHA、HypoRefine、VeraDM 顺次拼成既定 B 方案的建议。三者分别面向文献研究问题、带标签任务的预测假设、结构化数据上的受限关系验证。它们不是三个同类的完整 B 系统。此前没有验证它们的数据契约、完整模型后端和迁移效果，不能称已完整借用。

本轮完成固定源码、原论文与公开结果核对、原版可执行部分重跑和独立源码复核。没有启动 A 新知识轮、B 新人物测量、生产写回或外部模型调用。下面的接入设计尚未实现，不能把本目录当生产启动入口。

## 原数据、结果和实际用途

| 项目 | 原研究数据与输出 | 已核到的结果及边界 | 对本项目的采用判断 |
| --- | --- | --- | --- |
| SGHA | 五个机器学习领域，各选250篇文献；1250篇中1049篇解析、1044篇有效提取，生成8634条证据元组；输出缺口、研究问题族与形式化问题 | 39个通过内部验证的缺口形成15个问题族。公开结果表中表述质量总分5.99，同Qwen的AI-Scientist-v2为4.55。这是模型评审的研究问题表述质量，不是已完成实验的发现正确率或招生关系效果 | 可作为独立的全库候选问题发现实验。A 的来源、说话人、人物、申请阶段、版本与反证不能被论文领域模板抹掉；不能原样当 B 观测表 |
| HypoRefine | 四类分类任务、五个数据集：酒店评论真假、两种模型生成内容、说服性、Reddit压力；输入有标签训练/验证/测试文本和任务相关文献 | 论文Table 1中GPT-4o-mini在评论任务从HypoGeniC的75.22升至77.78；在LlamaGC却从81.67降至55.33。摘要3.37的平均提升对应论文选择的最佳文献+数据方法，不能全归给HypoRefine | 暂不作为整个 B 主线。仅当某子任务能定义真实标签、预测信息时点和错例时，才独立复现、比较。A 的 Claim 数、作者解释和文章主题不能充当录取标签 |
| VeraDM | 人工合成/半合成，以及Adult、German Credit、Bank Marketing、Bike Sharing、医院再入院；输入特征矩阵、二值目标、数据分区和受限假设 | 论文真实案例报告Bank 39/14、Bike 36/22、Healthcare 38/24（候选/接受）。固定候选、缓存模型输出、实调模型和模拟提案的实验分别存在，不能混称全为实时模型发现 | 三者中最适合先独立接入B的关系检验环节。无法单独承担语义测量、变量/因子发现、招生因果识别或学生推荐 |

论文和原始仓库：

- SGHA：[论文](https://arxiv.org/pdf/2608.17501)、[源码](https://github.com/SarveshVGharat/structural-gap-hypothesis-agent)。
- HypoRefine：[ACL论文](https://aclanthology.org/2025.acl-long.12.pdf)、[源码](https://github.com/ChicagoHAI/hypothesis-generation)。
- VeraDM：[作者论文](https://lexuanbach.github.io/publication/ICDM2026b.pdf)、[源码](https://github.com/LeoTTTPhat/VeraDM)。

这些是源任务上的结果，不是本项目已取得的效果。任何移植后的标签、领域、模型或统计单位改变，都要重新检验效果。

## 固定代码与本次真实运行

| 项目 | Commit | 许可与运行记录 |
| --- | --- | --- |
| SGHA | `09f92147f07482f8ae8ed4adf4cec258c124e4ba` | Apache-2.0；依赖在独立venv安装。`sgha smoke-test`通过，原版24项测试通过，发布物252个SHA检查通过。smoke是合成模板输出，未执行真实模型研究流程。测试生成的故意违规.env和嵌套.git起初污染发布审计；将生成的测试临时目录移出源码树后，原版audit_release.py返回0项问题 |
| HypoRefine | `bd37a3129a2f98ee586f545a57b10b59496eedad` | MIT；原例`python examples/union_generation.py`在import torch时报ModuleNotFoundError。本轮未安装完整Torch/Transformers等依赖、未准备任务集/模型，也未运行论文假设生成；不能称复现完成 |
| VeraDM | `b7308755b9888cbe9231868575daf10648d2323d` | 此固定版本未见明确LICENSE文件，不将上游代码或数据再打包发布。原版BikeSharing完整统计脚本运行成功；本目录只保存重跑器、生成结果和核对记录 |

VeraDM本轮环境是Python 3.12.16、NumPy 2.3.5、pandas 2.2.3；不是作者记录的Python 3.9.6/NumPy 2.0.2/pandas 2.3.3环境。两份输出逐字节对比结果见[receipt.json](results/receipt.json)。

Bike输入17379个小时记录，按日历分成4250（2011上半年发现）、4395（2011下半年验证）、8734（2012留出）；目标是该小时租车量是否至少200。运行36条作者写在脚本里的固定规则，22张接受卡、14张拒绝卡。没有调用模型，不能称本轮复现了原文的模型提议实验。`x1 AND x4`和序列规则还命中相同的人群，22张卡不是22个独立发现。

复跑本轮的真实数据统计和误编译例子：

```sh
git clone https://github.com/LeoTTTPhat/VeraDM.git /path/to/VeraDM
git -C /path/to/VeraDM checkout b7308755b9888cbe9231868575daf10648d2323d
python research/B/20261223_method_adoption_audit/reproduce_veradm.py \
  --upstream /path/to/VeraDM --output /path/to/new-audit-output
```

依赖为numpy和pandas；重跑器要求缓存数据已存在，不允许缺缓存后自动联网替换数据。它执行原脚本，不重写验证算法。它只能复现这条固定候选案例及编译反例，不是 B 接入器。

## 到底怎样接入 Work/Codex

三个工程都没有原生“调用当前Work对话模型”的后端。能由Agent运行shell命令，不代表Python进程能把当前对话当模型API。仓库内的`work.py`负责打开仓库、身份/存档、研究工具及Git保存，也不是推理服务。

| 项目 | 原工程真实接口 | 使用现成模型端点的路径 | 用Work/Codex自身承担模型步骤需要做什么 |
| --- | --- | --- | --- |
| SGHA | `src/sgha/llm_client.py::LLMClient.complete_json`经`_complete`调用OpenAI兼容Chat Completions。提示、原始回答、解析回答和运行信息落盘。另有检索路径直接调用模型 | 准备本地论文文本manifest，关闭远端检索，配置`llm.base_url/model/api_key`。先`prepare-local-corpus`，再按原CLI跑extract、build-graph、detect-gaps、verify-gaps、finalize；不直接使用会检索论文的run-all | 给模型请求实现请求/响应后端：逐次传递原提示、返回原schema结果，保留阶段调度、所有角色、解析、修复、缓存/恢复与核验。Work处理请求文件；本地CLI可由适配器调用codex exec。不能只拿最终提示词让Agent回答一次就称完整运行SGHA |
| HypoRefine | `hypogenic/LLM_wrapper/base.py::generate/batched_generate`，注册GPT、Claude、HF、vLLM。任务YAML、标签提取器、处理后文献、三份带标签JSON不可缺 | 配置已有API或本地模型；原初始化、逐例预测、错误池、文献/数据交替细化、假设库替换及最终推断完整执行 | 新实现单条和批量Wrapper，保留每次调用的输入输出、对应关系及失败处理。若用Codex，要处理批量进程、重试、调用成本和缓存；换Wrapper后要复跑原例，不能仅重述“用反例细化” |
| VeraDM | `src/verifiable_discovery.py::Dataset(x,y,split,feature_names)`与`verify_hypotheses(data, proposals, ...)`；原提议接口另有OpenAI Responses与Ollama | 原提议器生成受限句子，交原验证器；不需要GPU训练 | Work/Codex可以作为外部提议器写候选文件，由薄CLI读文件、构建Dataset、调用原验证器并输出卡片。主研究循环不需要再调用另一家模型API。这条边界清楚、改造最少，但通用候选文件CLI尚未在本项目实现 |

Codex已核验本地`codex exec --help`支持stdin、`--output-schema`和`--output-last-message`；[官方说明](https://learn.chatgpt.com/docs/non-interactive-mode)也记录这些入口。它可成为后端适配的基础，不等于现有三个项目已经带了该适配。Work可用当前会话的读写文件/命令工具编排；跨环境的本地Codex和托管Work文件不能假定自动共享。

## 先完整接一个的具体边界

优先评估“Work/Codex提议器 + 原VeraDM检验器”这个独立方法。SGHA、HypoRefine不作为其强制上游，避免把不同目标串成未经检验的大流水线。

1. 从A完整知识快照及既有B资产继承。`research/A_rolling/schema.sql`明确保存Claim/报告版本、开放语义、原文块及证据；它不强制人物/事件/条件schema，不能直接作为矩阵。按实际问题恢复人物、申请、阶段、结果与来源；沿用已完成测量，不重做整套A。
2. 同一研究运行冻结研究单位、目标、时点、变量定义、比较、背景条件和候选规则。给提议Agent的输入须与检验设计一致。它可使用发现部分统计与允许的语义背景，输出类型化规则与对应原文依据。B开发新变量仍需要Agent研究，VeraDM不替它完成。
3. 候选编译、数值检查、置换、多重检验、匹配比较、留出效应和区间完整调用原实现；输出所有接受、拒绝及编译失败结果，按唯一规则键关联，不能按排序后的数组位置回填。变量、观测、原文和版本应能追回。
4. 修复/封堵已实证误编译后，才处理自由Agent输出。使用类型化JSON和严格受支持语法，核对生成句子与编译后的全部条件、目标、运算符和方向。当前原版把`!=`和`OR`悄悄改义，甚至后件`y=0`仍按`y=1`计算；反例在receipt中。
5. 统计单位改造不能省。原版置换与bootstrap按行做；按人划分训练/留出仍不能解决同一分区内多申请相关。需按实际问题实现并复核人物/来源分组、聚类重采样或选择真正独立的观察单位。匹配对照不自动给出因果结论。
6. 全库已经参与A和候选发现时，当前材料上的检验先按探索/稳定性表述。新Main看过全库后再随机切分不能重建信息隔离。需要未使用来源，或真的隔离候选生成者、数据与规则；候选看到检验结果后再改，不能重复使用同一留出集宣称独立确认。
7. Review读取统计卡和完整语义、反证、选择性报告、研究设计，决定认识是否改变及如何帮助具体学生。接受卡只是限定设计下的数值结果，不自动发布Claim；被拒或未覆盖的关系仍可以有语义研究价值。

完成采用的验收应当覆盖：原版基准重现、上述CLI/模型后端可调用、A/B真实数据适配、错误规则处理、真实问题上与旧方法的比较、独立Agent按说明调用，以及结果经Review回到知识与实际判断。**当前只完成上游核对、部分原版运行与设计，没有完成这项采用验收。**

## 独立复核及断点

已真实调用`/root/adoption_review`，配置`gpt-6.3-astra/xhigh`，只读固定源码、未调用外部模型或生产研究。独立复核补充了以下问题，已进入上文：SGHA smoke直接写模板而非实际推理；Bike序列规则与合取规则等价；VeraDM后件目标未校验；返回顺序不能用来对齐原候选；firewall提示词审计无法检查Agent已见上下文；人物分区不消除分区内行相关。该讨论不是独立安装/研究能力验收。

下一步应先决定并完成这个有明确输入输出的独立VeraDM适配实验；修编译及统计单位、接真实观测和独立调用之后，再判断能否采用。SGHA若单独试验，须另验完整模型调用与A领域模板；HypoRefine待有合适标签任务再考虑。不将本轮讨论自动扩展成A/B生产运行。
