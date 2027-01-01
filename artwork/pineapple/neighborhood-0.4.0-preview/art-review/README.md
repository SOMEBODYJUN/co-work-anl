# 0.4.0 五景静态构图审查

每张图均从独立的临时测试存档进入实际前端，用来核对角色与物件比例、遮挡、边界及地面接缝。常规取景保留完整的 1100 × 760 浏览器视口。开合动作的三张接触图通过界面操作触发，在游戏判定接触时保存 1536 × 1026 的原始游戏画布。所有图均未裁切或重绘，不记录连续行走、解锁或收集过程，也未使用真实玩家存档。呼吸、转向和对局走位可能随取景时刻略有变化。

## 取景版本

入口门槛与握把站位调整后，复拍了四个能看见入口的视角，另取三张手部接触图。其余视角保留较早的候选构建记录。

| 前端入口及 SHA-256 | 取景范围 |
| --- | --- |
| `App-97HTpe8t.js` · `e26ecbc2a9a75e09563fe7540a31b21bc368b37c81aef59d62764318e6091322` | 终版复拍的 entrance、backgate、post、arcade 以及接触图 doorhandle、cabinet、outside |
| `App-NBxJb8qV.js` · `84b0399b179e0c940f3063af140d9da125f7d839b921ed290b706c1258ab0e6e` | 首轮候选构建的另外 20 个常规视角 |

## 取景点

| 地点 | composition-*.png 的取景点 |
| --- | --- |
| 小屋 | home 初始布置、open 门柜与挂架、furnished 进食区与陈列柜、night 窗下夜色、seated 沙发坐姿和犬窝睡姿、umbrella 握伞 |
| 门厅 | entrance 入口、post 邮箱、passage 慢门与邻人 |
| 后廊 | backgate 侧门、arcade 柱廊与砖鱼、seat 长椅、garden 花园 |
| 银杏小径 | lane 街口、ginkgo 近树遮挡、promenade 长椅、green 草场、contest 对局 |
| 球院 | gateway 硬场入口、mesh 围网接合、hard 铁门与拱门、corner 角墙、airlock 双门、soft 软场 |
| 开合动作 | doorhandle 小屋正门、cabinet 雨具墙柜、outside 门厅外把手 |

取景坐标和测试状态见 [review.cjs](../../neighborhood-0.4.0/environments/review.cjs)。[环境素材说明](../../neighborhood-0.4.0/environments/README.md) 包含复拍命令。
