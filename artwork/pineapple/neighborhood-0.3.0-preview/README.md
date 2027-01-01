# 菠萝之王 0.3.0 · 实际运行与验收画面

Windows 图片与两份原始报告来自[全绿运行53157233392](https://github.com/SOMEBODYJUN/co-work-anl/actions/runs/53157233392)，构建输入为`18ade4bbe1e6e855e5649b98129e65a7afc580f5`。临时Windows实际安装后通过界面操作；不是概念图，也不是用户本人电脑截图。[provenance.json](provenance.json)记录来源及逐文件摘要。完整结论与方法见[验收记录](../../../docs/pineapple-0.3.0-acceptance.md)。

[正式下载0.3.0](https://github.com/SOMEBODYJUN/co-work-anl/releases/tag/pineapple-king-v0.3.0)及[服务器/匿名下载回执](publish-receipt.json)已核验。

## 五景与用品

| 内容 | 实际Windows图片 |
| --- | --- |
| 小屋 | [起始房间](windows/world-W001-home.png)、[饮水](windows/world-W001-drink.png)、[牵绳](windows/world-W001-leash.png)、[缩放](windows/world-W001-zoom.png) |
| 信箱门厅 | [便笺](windows/world-W002-note.png)、[原件进入信箱](windows/world-W002-mail.png) |
| 楼后连廊 | [花箱](windows/world-W004-planter.png)、[斜侧砖鱼](windows/world-W004-fish.png) |
| 银杏小径 | [爪印](windows/world-W005-tracks.png)、[竞技起手](windows/world-W005-match.png)、[清理](windows/world-W005-cleanup.png) |
| 转角皮球院 | [门与底销](windows/world-S6-001-gate.png)、[两墙反弹](windows/world-S6-001-bank.png)、[网兜](windows/world-S6-001-net.png)、[缓滚区](windows/world-S6-001-soft.png) |
| 衣装与家居 | [犬胸背](windows/world-16-harness.png)、[犬雨披](windows/world-17-dog-coat.png)、[重开后衣装和旅行屋](windows/world-20-reload-travel.png)、[擦爪](windows/world-22-paw.png)、[归还后重开](windows/world-24-restored.png) |

![Windows实际安装后的衣装与旅行屋](windows/world-20-reload-travel.png)

`windows`保留完整86张PNG，包含三套桌宠、聊天/设置、经典地图和新五景；[原生报告](windows/world-native-report.json)与[独立衣装报告](windows/world-wardrobe-report.json)记录22个原生窗口、90/63次提交及11次保存重开。`world-sofa.png`、`world-bed.png`等经典地图图片与`world-W001-*`新五景图片区分。

截图是单个时点。Windows倒水图片采在准备姿势，不能单凭这张证明出水关键帧。街猫交谈和清理时有正常前后遮挡，竞技图便于查看街猫造型。连续接触、取消、保存与结算另由操作报告和测试覆盖。

## Linux生产版的夜间与竞技专项

补充图片使用最终`App-CuLVfHEq.js`生产包。夜间或既有邀约仅通过首次进入前的合成存档准备，进入后使用普通键鼠操作，不在运行中改坐标或时间。该项独立于Windows安装验收。

| 内容 | 证据 |
| --- | --- |
| 夜间窝内 | [走近窝边](linux/night4-approach0.png) |
| 伸腿落地 | [伸展过程](linux/night4-wake3.png)、[起步跟随](linux/night4-wake5.png) |
| 坐下和回窝 | [安静坐下](linux/night4-sit1.png)、[再次卧窝](linux/night4-lie0.png) |
| 竞技与认侧 | [防守](linux/rise-fight-guard1.png)、[跳跃换边](linux/rise-fight-jump3.png) |
| 原始观测 | [夜间像素与支点](linux/night4-points.json)、[雨披](linux/rise-fight-points.json)、[胸背](linux/rise-fight-harness-points.json) |

源图、可重复编译工具、方向/动作/服饰/挂点和状态索引见[正式美术交接](../neighborhood-0.3.0/README.md)。
