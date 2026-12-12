# Super-Cage Codex sandbox

This branch contains the Super-Cage integration work for the official ChatGPT desktop application and Codex on the isolated guest desktop.

The source tree is under [`super-cage/`](super-cage/). Its upstream license and notices are preserved there.

中文说明：[安装、升级和登录](super-cage/docs/guide/chatgpt-codex.md)。Firefox 文本复制粘贴修复的代码提交为 [`156f27e`](https://github.com/SOMEBODYJUN/co-work-anl/commit/156f27e083bdae40d7287fd93670e628adbb054b)，对应的 [CI 与 Windows 安装包构建](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/48958331721) 会先完成 Linux 集成测试，再构建及验收安装器。下载时核对构建提交号，避免混用同名旧安装包。

升级已有客机时先更新环境组件，再按提示关闭并修复或安装 Firefox。真实 Google、OpenAI 登录和 Codex 任务，以及目标 Windows 机器上的网络故障抓包，仍需实机验收。

## Build and test

Read [`super-cage/README.md`](super-cage/README.md) for the upstream project instructions. The Codex integration and its tests are in `super-cage/internal/cage`, `super-cage/internal/workbench`, and `super-cage/ui`.

The Windows workflow builds the unsigned preview installer and runs the available Linux and Windows contract tests. Real guest boot, official application login, proxy switching, packet capture, and OpenAI desktop telemetry still require a target Windows machine with virtualization enabled.
