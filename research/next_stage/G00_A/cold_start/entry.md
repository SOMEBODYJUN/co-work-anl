# A 独立接手试用

任务是从一条未给答案的材料中恢复处境，自主查一个会改变判断的问题，然后将结果写成另一位申请者可使用的说明。实质增量可以是查到新条件，也可以是排除一个貌似相同的情形或有据维持原判断。先依 [共同说明](../../../../plans/next_work_20261214/package/prompts/00_COMMON.md)、[独立接手](../../../../plans/next_work_20261214/package/prompts/10_COLD_START.md)、[教学例](../../../../plans/next_work_20261214/package/teaching/CASEBOOK.md) 与 [A 的工具说明](../../../A/20261212_language_study/README_TOOLS.md) 操作。现有观点可查 [A01](../../A01/README.md)。不要打开本题的其他稿件。

从 Git 仓库根运行。原文为 `data/sources/articles.jsonl` 与 `data/sources/comments.jsonl`。本次首个种子是 `ZH-DCD3A8A8A4`，原件 SHA `2151f1b16013681fbe2c023eb249f064c58a6a0c9be9c56921e6f4c501a12154`。选材只核元数据和文本模式，未核答案。

```sh
mkdir -p ../a-g00-cache
A_TOOLS=research/A/20261212_language_study/tools
A_CACHE=../a-g00-cache/corpus.sqlite
python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" build
python3 -B "$A_TOOLS/corpus.py" --db "$A_CACHE" thread ZH-DCD3A8A8A4 --mask none
```

先通读完整种子串，保存原文位置、理解、一个自主问题及拟追查的证据，再核 SHA 锁首稿。之后才搜索。候选回读最多三串，最多10,000个标题、正文及采集评论字符。分别记查询、原位次、实际阅读和版本变化，最后产出一份能做具体准备、辨别机会或核查条件的说明。后续回读改变了什么，由执行者依据原文决定。

首次结果放 `research/next_stage/G00_A/first_outputs/`，同时保留输出文件散列、运行命令、疑问、失败和是否需要主控救援。遇到入口问题先记实际尝试；如需改入口，主控在另一个种子上复测。
