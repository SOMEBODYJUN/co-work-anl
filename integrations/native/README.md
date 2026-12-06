# 六仓试点中的 Map、原文定位、定性编码与跨工具归纳

从仓库根目录初始化固定的子模块，在 Linux x86_64 的 CPython 3.12 下建立独立环境。

```bash
git submodule update --init --recursive
python -m integrations.native.bootstrap --venv .venv-pilot
.venv-pilot/bin/python -m integrations.workbench.runner run --help
```

依赖锁固定本次 Python 3.12 Linux 试点使用的144个第三方发行版本，包含 DocETL 的运行及构建依赖、定性方法工具导入需要的包和上游回归测试依赖。LangExtract、LLMCode、AICoE、SocialSciKit 与内容分析插件直接从固定源码加载；DocETL 额外安装本地 editable 发行元数据以注册操作入口。安装可能联网下载软件包。研究运行通过文件交换读取已作答请求。

统一入口选择各工具试点单元，保留全文、标题和评论母文。原生调用缺少回答时留下完整请求并返回退出码 75。在当前 Work 会话实际回答请求后，以同样参数重跑。已保存回答可用来复算同一版本的原生结果。单阶段可这样启动，重复指定 `--unit` 可选多个原始单元。传入评论时同一输入应含母文，或由导出器附上 `parent_context.text`。

```bash
.venv-pilot/bin/python -m integrations.native.runner langextract \
  --input integrations/corpus/pilot/units.jsonl \
  --unit XH-9552E700E0 --unit XH-9552E700E0:comment-0008 \
  --exchange /tmp/pilot-review/exchange --output /tmp/pilot-review/langextract --run-id pilot-review
```

| 原生入口 | 上游在本试点中执行的工作 | Work 与适配器承担的工作 |
|---|---|---|
| DocETL `DSLRunner.load_run_save`、`MapOperation` | 检查运行图、扫描数据、渲染 Jinja、分发 Map、检验原生类型、写回数据集 | Work 阅读完整原文与母文，标记主题、陈述性质和逐字引文。适配器收发真实请求，把回复交回原生 Map，并检查输出覆盖。 |
| LangExtract `extract`、`UnicodeTokenizer`、`WordAligner` | 生成示例和段落提示、分块、解析结构化输出、定位原文字符区间 | Work 区分主体、言语性质与含义，返回原语短句。仅原生精确匹配且 Python 切片逐字相同时进入已定位证据。 |
| LLMCode `coding.code_texts` | 构造含真实示例的逐单元提示、解析多码续写，`string_to_codes` 分离代码 | Work 为这批评论归纳“代码｜引文”。代码中的调用参数只替换推理入口和示例排序，原生函数负责构造提示与解析。 |
| DocETL `ReduceOperation` | 按 `question_id` 实际分组、处理整组材料、输出归约结果 | Work 阅读各工具的原引、解释和来源，提出发现、局限、不一致、待核事项。每项所引证据由该组的精确 ID 枚举约束。 |

`native-scope.json` 载明了试点具体分工。七篇正文和十三条评论接受 LangExtract 原文定位，十三条评论另交给 LLMCode 编码。LLMCode 的两个教学样本 `TI-0CAE94499E` 与 `TI-CA3046B62E` 来自试点外真实正文，分别示范“询问课程绩点门槛”和“引用残缺”。同一会话在两套工具中的分析可以相互核对，不能据此计算独立编码者一致性。

LLMCode 的两份小补丁逐次应用于临时源码副本。第一份将旧模型词表推迟至实际计数时加载，第二份为 `code_texts` 提供可选 `query_fn` 和 `shuffle`，保持默认调用行为。原生结果按字面编码，不调用向量、聚类或外部模型。原始包和补丁的摘要、补丁生效后的模块摘要见本次运行的 `receipt.json`。DocETL 的 Map、Reduce 接收本地返回的字典，所需工具格式通过原生类型检查和给工作会话的 JSON Schema 双重校验。LangExtract 直接使用原生 `BaseLanguageModel` 的扩展接口。

普通证据行存有来源 ID、字符起止、所跨段落和已验证回复 ID。DocETL 和 LLMCode 输出的引文若在单元里出现多次或无法逐字找到，会保留为待审记录。跨工具综合保留输入 ID，完整证据记录在统一证据目录。同一篇正文的多种编码来自同一个来源。

可直接运行三个专项核查。前两项调用上游自带的真实解析、分词和图计划测试。最后一项复核 24,786 字长文的每个原生分块能回到原文，以及块间是否遗漏非空白字符；它检验输入覆盖，全文内容研判另见 DocETL 的逐条记录。

```bash
PYTHONPATH=integrations/upstream/langextract .venv-pilot/bin/python -m pytest -q \
  integrations/upstream/langextract/tests/tokenizer_test.py integrations/upstream/langextract/tests/resolver_test.py
LITELLM_LOCAL_MODEL_COST_MAP=True DOCETL_HOME_DIR=/tmp/docetl-qa .venv-pilot/bin/python -m pytest -q \
  integrations/upstream/docetl/tests/test_plan_roundtrip.py integrations/upstream/docetl/tests/test_plan_schema.py
.venv-pilot/bin/python -m integrations.native.chunk_audit --input integrations/corpus/pilot/units.jsonl \
  --unit ZH-960C1AA1E9 --output /tmp/pilot-review/chunks.json
```
