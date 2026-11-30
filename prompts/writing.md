# 写提示词和交接稿

先看这段话是给谁用的，再写对方收到后要做的第一件事。任务提示词写清目标、授权和交付物。仓库已经写过的规则直接引用。选目录、拆步骤、派工这些事交给执行者按现场判断。

沿用用户的叫法和口气。把「开展进一步核验」改成「对照原文检查这两条条件」这种能动手的句子。核准人名、路径、数字和确定程度，保留对结果有影响的条件。要给用户复制粘贴时，正文可以单独发给接手的人。

比如要继续研究，可以直接说：

> Boss2，接着研究锥猜想。先看你原来工作区的最后一条日志，挑一个关键缺口往下做。可以改这个仓库并推送。有实质进展就提交，没做完也把断点留在日志里。

交接稿写清原任务、上次做到哪、已经核过什么、还差什么和下一步。能用一处准确的文件路径、章节或提交定位，就直接给那个位置。记录中的已证、待验证、未完成和已推送都按实际情况写。

写常用提示词时，可以拿「恢复已有 Boss」「直接入库」「处理笔记」各走一遍，看新会话能不能只凭这段话找到第一步。对于反复出现的问题，再查 [Sentry Prompt Optimizer](vendor/sentry-prompt-optimizer/SKILL.md)。中文草稿需要去掉套话或校准语气时，查 [Humanizer-zh-next](vendor/humanizer-zh-next/SKILL.md)。模型行为参考 [OpenAI GPT-6.2 指南](https://developers.openai.com/api/docs/guides/latest-model)。

## 上游版本

| 来源 | 仓库内副本 |
| --- | --- |
| [getsentry/skills @ a582c51](https://github.com/getsentry/skills/tree/a582c51ee29d0f35e6ac321340796f77d43da733/skills/prompt-optimizer) | [完整 prompt-optimizer 目录](vendor/sentry-prompt-optimizer/SKILL.md)及 [Apache-2.0 许可证](vendor/sentry-prompt-optimizer/LICENSE) |
| [Hyacehila/humanizer-zh-next @ 0c3ee9c](https://github.com/Hyacehila/humanizer-zh-next/tree/0c3ee9cbba7a54b8ae180554c95a0ff906a7b8fd) | [中文项目 2.1.0](vendor/humanizer-zh-next/README.md)、[MIT 许可证](vendor/humanizer-zh-next/LICENSE)及[第三方声明](vendor/humanizer-zh-next/THIRD_PARTY_NOTICES.md) |

日常使用时读 Markdown 就够了。上游脚本和验证样例供维护副本时使用。
