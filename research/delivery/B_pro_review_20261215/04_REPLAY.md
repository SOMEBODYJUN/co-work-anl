# 核验与复算入口

先解压。`repository/`是保持原路径的固定快照；包根导读不应复制覆盖仓库规则。以下命令均在解压后的 `repository/` 根运行。先读各脚本说明，输出放到新的临时目录，不覆盖保存结果。

## 不依赖第三方包的入口

```sh
python3 -B scripts/verify_package.py
python3 -B scripts/inspect_source.py ZH-6EE06AADEA --thread
python3 -B research/next_stage/B03/gate_joint/run.py /tmp/b-pro-review-gate
```

临时路径必须尚不存在；若已存在请改名。`verify_package.py`核695条冻结清单、数据库及导出一致性；不是语义/统计验收。评分入口会检查键、证据锚点及指定编码，再产生覆盖、清单比较和同作对；字节一致不能说明编码合理。

个人机会和规则：

```sh
python3 -B research/next_stage/B04/continuation_4bac3962/derive.py /tmp/b-pro-review-options
python3 -B research/next_stage/B04/continuation_4bac3962/check.py /tmp/b-pro-review-options
```

第二窗检索与首稿封签可按该窗 `PROTOCOL.md`、`screen.py` 和 `primary/first.sha256`核对。首稿未裁决，不应直接作为最终研究矩阵。

## 模型和成熟方法

Qlib固定源码选取件、LICENSE、源码SHA、setup脚本、requirements及适配器都在 `research/B/20261213_quant_study/methods/`。按 `adapter/README.md`和`independent_v2/README.md`在新虚拟环境重建。包内没有全部Python wheel、历史已安装venv或测试行情，首次安装/部分上游原例需要网络。

项目重训按 `research/next_stage/B02/project_refit/RESULTS.md`；科研结构按 `research/next_stage/B05/closure_20261215/RESULTS.md`。两者有版本条件。请检查各自 `results/inputs.json`或`input_manifest.json`，不要为方便而把不同版本跑出的浮点值当字节一致复现。历史输出、旧命令及失败日志已在原目录保留。

## 恢复完整提交历史

Git bundle不含本地认证配置。使用新目录，命令示意：

```sh
cd ..
git init /tmp/b-pro-restored-repository
git -C /tmp/b-pro-restored-repository fetch "$PWD/history/repository.bundle" 'refs/review-export/B-pro-review:refs/heads/college-analyses'
git -C /tmp/b-pro-restored-repository checkout college-analyses
git -C /tmp/b-pro-restored-repository log --oneline
```

上述`cd ..`从`repository/`返回解压包根；临时恢复目录须使用新目录。该bundle仅保存固定截点及祖先，不需要连接GitHub。可用 `git show <commit>:<path>`检查后来被改写或删除的旧文件；提交号与路径见 `history/COMMITS.jsonl`和`PATH_CHANGES.jsonl`。

`indexes/FILE_MANIFEST.csv`与`SHA256SUMS.txt`覆盖封包实际内容；`verify_export.py`以标准库核查路径、大小和SHA。清单不自含自身哈希，最终ZIP的SHA另附交付回执。

本轮实际执行了哪些封包验证和有限重放，见 `indexes/PACKAGE_VALIDATION.json`。没有把历史测试日志当本轮重跑，也没有在本轮重新训练全部历史模型。

本轮B03默认开发集重放的7份数值/矩阵输出与保存件逐字节相同，第8份`run.json`仅运行器自身SHA不同：旧保存件为`b796cf…`，当前脚本为`8caffc…`。保留原件及完整差异，不能写成8份全部字节一致。B04这次15份输出全部一致；54候选筛选复跑一致；最新首稿12条封签均通过。
