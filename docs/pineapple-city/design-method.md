# 本项目怎样使用游戏设计方法

> 现行深度与阶段见[8.0总纲](master-design-8.md)、[统一口径](production-contract-8.md)和[原就绪评估](production-readiness-7.md)。全部355既有场景按纸面规格展开，选值仍需制作验证。用户保持文字→美工准备→代码构造→测试循环，本轮只细化文字，不因下文旧方法提到短样就自动启动程序。

本轮采用“研究真实作品与源码 → 写玩家循环 → 定动作和状态 → 做短可玩样 → 独立试玩 → 再扩内容”的工作方式。专业方法不替代实际设计与操作验证。

## 原版方法与适用范围

已取得 [vudovn/ag-kit](https://github.com/vudovn/ag-kit) 的完整 `game-development` 方法目录及MIT许可，固定提交 `549ba3dc2eb1d40fccb5b6d792eba4101c80cd69`。12个原文件共37,204字节，逐文件摘要见 [source.json](../../integrations/pineapple-city-methods/ag-kit/source.json)。它们保留原文和目录，无安装脚本执行。此副本供本项目阅读引用，**不是已经安装到ChatGPT个人Skills或Windows宿主的声明**。

| 实际方法 | 本轮怎样使用 |
| --- | --- |
| [game-development](../../integrations/pineapple-city-methods/ag-kit/.agents/skills/game-development/SKILL.md) | 区分模拟、渲染、输入、AI和性能；按实际缺口选择模式，不先搭通用引擎 |
| [game-design](../../integrations/pineapple-city-methods/ag-kit/.agents/skills/game-development/game-design/SKILL.md) | 给每个地点写玩家选择、反馈、后果与回访理由，用短游验证是否有趣 |
| [game-art](../../integrations/pineapple-city-methods/ag-kit/.agents/skills/game-development/game-art/SKILL.md) | 定风格、素材管线与动作可读性，再生产图集；不用泛化帧数表代替本作质检 |
| [2d-games](../../integrations/pineapple-city-methods/ag-kit/.agents/skills/game-development/2d-games/SKILL.md) | 图块、接地、碰撞、分层与镜头分开设计；缩放不改变玩法距离 |
| [pc-games](../../integrations/pineapple-city-methods/ag-kit/.agents/skills/game-development/pc-games/SKILL.md) / [web-games](../../integrations/pineapple-city-methods/ag-kit/.agents/skills/game-development/web-games/SKILL.md) | 结合Windows窗口和WebView实际生命周期评估内存、暂停和按需加载，而非只看静态截图 |

目录搜索没有找到一个可替代上述完整工作的专门游戏策划连接器，因此没有为了名称额外安装Figma、建站工具或不相关插件。这里的社区方法是框架，作品开发者原文和官方技术文档用于核实具体机制，结论与项目提案分别记在三份专项设计的来源表中。

## 每一个新玩法必须交代什么

1. 玩家在什么情境下想做它，做完有什么可见变化，下次为什么重访。
2. 谁接收输入，如何找到目标，何时可取消，哪些阶段不能重复生效。
3. 人、狗、道具、碰撞和声音在哪个真实接触点同步；正常速度是否看得懂。
4. 把动作按键简化与视觉细节分开。默认动作仍顺手，不用繁琐QTE掩盖动画缺失。
5. 暂停、失焦、跨区、关窗、存读档和失败之后，各个对象到底在哪里、属于谁。
6. 用一条短路线和几个故障场景验证。先由未参与制作的人实际玩，再决定是否批量扩展。

## 三道投入门槛

**先证明手感。** 单场景先做扣绳与清理两段标杆：不看字幕也能看见卡舌闭合、地物上铲、袋口接物和收手。左右站位、取消、漏画帧、存读档都不产生重复物件。不能只截图端点或以渲染60Hz宣称动作已流畅。

**再证明系统相遇。** 让主人跨区、狗自由活动、猫跑向不同出口、夜间作息和召回共存。逐一检查同一只狗、同一份道具、同一个追逐/遭遇结果，没有传送、重掷或强抢镜头。

**最后扩大地图。** 新地点必须贡献一个新选择或改变旧路线的用途；没有可玩差异的大片背景不算内容。入口、日夜、互动、猫习惯、回程路径和存档全部成立，才把该地点加入可交付包。

## 学习参照作品的边界

研究《星露谷》的生活节奏与物件反馈、《泰拉瑞亚》的动作可读性与环境反应、《街头霸王》的距离、起手和反击。具体采用的代码、角色、帧图、地图、技能和声音独立制作，不把商业游戏资产当素材库。当前只做设计；若后续需要艺术样片，先出少量可比较关键画面或可交互样，不以视频或整城批量制图替代试玩。

用户已决定竞技时临时直接控制菠萝，并将当前工作限定为大量文字设计。先用玩家循环、场景卡、人物与物件状态和纸面推演充分展开，再依次进入美工、代码与测试循环。任务的真实状态和阶段门槛见[决定记录](decisions.md)、[文字总策划](master-design.md)与[四阶段路线](roadmap.md)。

## 3.0新增依据

用户要求100连续实际场景与竞技/探索/养成优先。原社区游戏设计方法继续使用，另已实际研读[成熟开源项目](open-source-game-study.md)，固定提交与文件见[索引](game-source-index.json)。源码研究、文字提案、资产制作、代码集成和实机验证分别记载，不混为完成。

## 7.0补充：从说明意图到具体制作

新增[就绪评估](production-readiness-7.md)、[对象规则](interaction-rules-7.md)、[全地点交互编目](scene-interactions-7.md)与[详细场景](production-scenes-7.md)。以可解析对象和规则、真实身体接触、取消与保存、分层素材任务和可观察验收判断细节；共用模块可继承，未定布局与待测参数单列。文本深度不等于已证明手感，不能用无限补写推迟所有真实验证。

公开一手依据及可读边界由就绪评估记录；本轮核对Godot官方场景组织与Resources、GDC的playtesting讲演概述、微软XAG103等。GDC概述不冒充观看完整讲演，微软旧Learn页已迁到docs.xbox.com，不把存档页当最新认证要求。规则和制作层级是本项目方案，不宣称行业对所有游戏采用一张强制表。
