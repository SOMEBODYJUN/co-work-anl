# 保留集的独立阅读与原生验收

新上下文评审者 `/root/heldout_review` 先读研究问题和保留集全文，逐条对照母文，写下 [13项初读判断](../experiments/heldout-v1/prereading.md)，随后才运行原生分析和查阅开发研究方法。该清单 SHA-256 为 `bef88405428a18eca1b9277270cd10d010b65f84d647978a81a51707640bf561`。读者按本轮 Work 指定的 gpt-6.2-astra / ultra 配置回答原生请求。开发样本与本批按母文互斥；同一读者写清单和答案，不能据此计算准确率或模型间一致性。

| 验收项 | 实际范围与结果 |
|---|---|
| 原生 DocETL Map | 知乎、微博、小红书3篇文章及10条评论全部进入。DSLRunner 首轮发出13条请求。答复后得到44条有本单元逐字跨度的陈述（含观点、反问和未答问题），另有3条零陈述处置。 |
| 原生 LangExtract | 在安徽师大个案、知乎工作量政策说法、北大交流追问这1篇2评另行作答。3个请求、15条抽取均经原生 resolver 返回 match_exact，逐条核对代码点窗口。两工具处理重合单元，共同读者与来源不能相互充当独立证人。 |
| 新进程重跑 | 在临时空输出目录只复制 responses，按同一保留集和所选3单元重新运行两项目。16个请求由原生流程重新生成，请求、两组 native.jsonl、results.jsonl 和 receipt.json 均与提交产物逐字节相同。由 Work 产生新判断的是首轮，重放只检验原生执行和材料绑定。 |
| 边界检查 | 3条空单元均保留不同ID和单独答复，无 quote、起止位置或本地事实。两条进入 LangExtract 的知乎评论中，所有逐字跨度指向评论自身。在本批全部44+15个跨度中逐条回查字符位置，均在所属原文界内。 |

### 原文与解释的对照

- 南科大在读者提出“相关方向有人、前沿课仍难开”的解释，原生映射保留基础课覆盖、研究生基础课学分、公共课占用和北大交流观察。评论0001、0002的“已很全”使用另一组校际参照；0003提出学生人数和工作量折算作为另一解释。两说有可共存的部分。课程表、授课工作量和选课制度都需要另调正式材料。
- 同一知乎串还出现食堂褒贬、对名师挂名的反问、毕业生上下限和交流名额竞争的追问。四条各自保留说话动作。母文谈个人交流，不提供名额数据；“就是太累了”没有点明原因。对未给定的研究术语，开放标签记录了“选课人数与教学工作量”和“校园氛围”。这只检查映射是否容纳这些话题，没有在本批测试冻结码本的召回率。
- 微博正文将安徽师大数学与应用数学、均分88、综测约12/309、六级536及安徽大学数学学硕串在一名被述者身上。作者用第三人称并附高顿话题。保留其综测口径，没有把数值换算为专业成绩排名，也未把励志叙事解释成录取原因。资格、入营、考试、导师和年份均缺。
- 微博两条空评有不同原生ID；小红书文章的失败线索仅在标题。三者的输出保留正文不可抽取的状态。正文缺失不能证明材料被删除、只含图片或未发生任何事件。

### 可复现的验证器问题

在临时副本中，将知乎评论0004整句“就是太累了”的真实区间 `[0,5)` 改为 `[0,100000)`，旧的 `validate_results` 接受了该结果。Python 切片会把越界终点截到原文末尾，单查切片相等无法发现错误。公共验证器增加了显式边界和整数类型检查。复测同一条记录时，原区间通过，越界终点和布尔终点均报错；两组真实产物重新验证通过。两项保留集回归测试另行覆盖空正文身份保留和问句归属。

### 重放本批

从仓库根目录执行以下命令。临时目录中只预置答复；请求会重新产生。两阶段共用16条答复。

```bash
export LITELLM_LOCAL_MODEL_COST_MAP=True
source_run=integrations/experiments/heldout-v1
replay_dir=$(mktemp -d)
mkdir -p "$replay_dir/exchange"
cp -r "$source_run/exchange/responses" "$replay_dir/exchange/"
for stage in docetl langextract; do
  selectors=()
  if [ "$stage" = langextract ]; then
    selectors=(--unit WE-A4683E8400 --unit ZH-DEDF9B5F91:comment-0003 --unit ZH-DEDF9B5F91:comment-0008)
  fi
  .venv/bin/python -m integrations.native.runner "$stage" --run-id heldout-v1 \
    --input integrations/corpus/heldout/units.jsonl \
    --exchange "$replay_dir/exchange" --output "$replay_dir/$stage" "${selectors[@]}" || exit 1
  diff -r "$source_run/$stage" "$replay_dir/$stage" || exit 1
done
diff -r "$source_run/exchange/requests" "$replay_dir/exchange/requests"
.venv/bin/python -m pytest -q integrations/tests/test_heldout_review.py
```

该批次的可复现结果不解决真实政策、最终录取真实性或四平台总体分布问题。本次只在保留集运行了上述两套工具；其余四项目仍以开发试点为证。
