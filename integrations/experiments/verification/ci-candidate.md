# GitHub Actions 对冻结候选的验收

GitHub 在分支 `college-analyses` 的推送事件上对提交 `3f71152b2afcc1d2e2aaed6b2d3c3f9990b9c814` 执行了 `College analyses native research pilot` 工作流。第 1 次运行的最终状态为 `completed`，结论为 `success`。job `native-pilot` 运行于 `ubuntu-latest`，从 2026-12-06T16:10:46Z 到 2026-12-06T16:13:12Z（UTC）。[工作流运行](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/47671422632) · [job 步骤](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/47671422632/job/146151194603)

| 序号 | 步骤 | GitHub 状态 | 结论 |
|---:|---|---|---|
| 1 | Set up job | completed | success |
| 2 | Run actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 | completed | success |
| 3 | Run actions/setup-python@ece7cb06caefa5fff74198d8649806c4678c61a1 | completed | success |
| 4 | Install the isolated pinned runtime | completed | success |
| 5 | Verify the actual archived sources and evidence | completed | success |
| 6 | Replay all six native projects with network disabled | completed | success |
| 7 | Verify no credential-like source content | completed | success |
| 13 | Post Run actions/setup-python@ece7cb06caefa5fff74198d8649806c4678c61a1 | completed | success |
| 14 | Post Run actions/checkout@d23441a48e516b6c34aea4fa41551a30e30af803 | completed | success |
| 15 | Complete job | completed | success |

这些结果来自 GitHub REST 的运行与 job 状态元数据。安装固定依赖、校验既有证据以及在 CI 的 Python 离网入口执行原生重放均成功。此记录只覆盖上述提交，后来新增的展示报告和修订需按各自提交的工作流状态另行核对。
