# Co-Worker · PPA 独立研究分支

PPA 已完整放入 `SOMEBODYJUN/co-work-anl` 的 `research/ppa`。本分支在仓库根保留 PPA 的目录、Claim、超边、正文、证据、论文和研究协议，直接按原有入口接续研究。此决定取代先前“转换后合回研究主线”的方案；当前无需执行统一 registry 的迁入流程，也不合并到 `rebuild/research-v2`。

## 来源与边界

- 来源为 `SOMEBODYJUN/ppa` 的 `main`，提交 `bc5d3669f87100abaa205bcc2d343649de3e9c6f`。
- 主线快照有 1,348 个文件、60,627,945 字节。数学、代码、证据和稿件均保持原路径、原字节；根 `AGENTS.md` 仅增加目标分支说明，原文另存于 `.co-work/upstream-AGENTS.md`。
- 新提交的父提交是原评估分支的 `1a00471a40d394f19b523e28f55c1f43b970aea6`。Co-Worker 其他分支保持原状；本分支当前目录树使用 PPA 布局。
- PPA 的旧提交历史仍在原仓库，需要追溯时按需取。本次转入的是完整当前文件快照。
- Claim、超边和 DD2 验收清单的状态沿用来源。本次搬运和结构检查不表示数学重新验收完成。

精确版本见 [快照记录](.co-work/snapshot.json)。[原清点记录](.co-work/source-manifest.json) 保存逐文件哈希和旧评估的来源信息；其中的旧目标统计不代表本分支另建了一套 Co-Worker registry。

## 旧分支增量

`agent-geometry-surface` 和 `work/paper-skill-rleb-2026-10-11` 已被来源主线包含，无需再复制一遍。

`agent-gap-bridge` 的两笔独有提交已通过 [完整补丁](.co-work/agent-gap-bridge.patch) 和 [可读原文](.co-work/source-branches/agent-gap-bridge/research/topics/common_structure/observed_fitzpatrick_bridge.md) 保全，具体版本与哈希见快照记录。主线已重写接续部分同题内容；度量扩展等剩余差异仍待逐节比较。这份材料不覆盖主线，也未被登记为新完成结果。

## 后续打开：指定分支，按需取文件

使用用户附带的 `work.py`，将示例中的脚本路径和 Token 文件路径换成当前实际位置：

```sh
python /path/to/work.py --repo ./co-work-ppa open \
  --branch research/ppa --token-file /path/to/githubtoken.txt
```

首次打开默认使用 `--depth=1 --single-branch --filter=blob:none --sparse`，仅取该分支最新一层历史，并检出根入口和默认启动文件。可重复增加需要的目录：

```sh
python /path/to/work.py --repo ./co-work-ppa open \
  --branch research/ppa --path research/topics/dd2 \
  --token-file /path/to/githubtoken.txt
```

已有同一目录需同步远端时增加 `--sync`；网络传输通常只补本地缺少的对象，不重新下载整库。重新创建一个空工作区则需要重新下载所需内容。

确实需要全部 PPA 当前文件时增加 `--full`。指定分支只限制分支和历史范围，不能自动把该分支的完整文件快照变小；按目录取文件才能进一步省流量。服务器是否支持部分克隆也会影响实际流量，不能承诺固定下载量。

原脚本不传 `--branch` 时默认仍是 `rebuild/research-v2`，以后打开 PPA 请明确写 `--branch research/ppa`。这里只使用它的 `open` 功能；数学研究继续使用 PPA 自己的入口和工具。

## 核验与接续

在完整检出的仓库根运行：

```sh
python .co-work/verify_snapshot.py
python research/validate_assets.py
```

第一项核对本次接收快照、文件模式、规则原文与旧分支增量；它固定的是本次接收版本，后续正常研究改动会产生预期差异。第二项执行 PPA 原有来源、图、Claim 和链接完整性检查。核验结果见 [本次检查记录](.co-work/verification.json)。

继续数学研究时先读 `AGENTS.md`、`RESEARCH_STATE.md`、`RESEARCH_PROTOCOL.md` 和相应正文。DD2 清单仍有未完成事项；本次不启动或勾选这些任务。需要比较旧分支度量扩展时，从上述保全原文与主线 `mother_fitzpatrick_bridge.md` 接续。

快照接收时，原 DD2 清单为 84/280，首个未完成项为 `S07.04`。本分支执行新增单项交付时，先同步 `research/ppa`，再运行 `python3 research/code/dd2/verify_acceptance_checklist.py --staged --remote-ref refs/remotes/origin/research/ppa`。

验收历史分为原 PPA 和本分支两段。准备好原 `SOMEBODYJUN/ppa` 的非浅检出及本分支至迁入提交的历史，核对当前全部勾选的来源：

```sh
python3 research/code/dd2/verify_acceptance_checklist.py --history \
  --remote-ref refs/remotes/origin/research/ppa --source-repo ../ppa-source-history
```

检查器要求迁入前后的原协议与清单 Git 对象相同，逐项重放原仓库的 84 项签收，再逐项重放本分支的后续提交。迁入本身不计为验收提交。全部题目关闭后将 `--history` 改为 `--final`。若检出使用部分克隆，运行历史检查前须使相应的版本对象可读。
