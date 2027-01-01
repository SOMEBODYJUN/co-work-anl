# 菠萝之王 · 七个开源项目里，哪些规则值得带回这座城

**设计 3.0 · 阶段 1 文字研究。** 考察 5 款游戏、1 个格斗引擎、1 个世界创作平台。下面把**上游实际做法**和**本作的取舍**分开写。比赛的正式提案见[竞技规则](competitive-systems.md)，地理采用[百景通路](world-100-links.md)，格斗时间窗以[格斗专册](combat-bible.md)为准。本篇的额外情境是供评审的推演。

## 先走一趟盐仓

从 W050 顺旧道进 W051，你看到对方两人都盯着球。传给队友后仍操纵主人，绕过后卫去接回传。球撞门柱弹出来，边线上的人只看见一团影子。**这球进了吗？** 判定要能指到整球越过门线的那一拍。下一局你想练的也许是传完球的第二步，场边就该让你从相同站位再来一次。

散场，门架收到墙边，地面换成光点。只要菠萝在外地，你就不能把它叫进这局。可以去 W052 看船坞，也可以回 W045 用街机练。带它到场、解扣、应邀后才把方向交给它。它抢到双缺片，原以为刚腾出的路却被自己的长光迹封住。**为什么又撞上了？** 这次要指给你看那段旧线何时退去。换项目后，上一局的球门、队员与按住的射门键全都失去作用，海边那条公共绕路始终能走。

这趟路给设计定了三道题。规则能否解释刚才的得失，能否让玩家马上有另一种打法，能否把控制和日常原样交回。把整款外部游戏放进独立窗口，反而会产生两套时钟、输入、画风与存档。下面只选能回答这些题的实现细节。

## 1　SuperTuxKart · 门线、最后触球者与无球队员

**源码证据**　[edc2278e2a](https://github.com/supertuxkart/stk-code/tree/edc2278e2a02d5de7706a350239f95182783fce0)，C++。同一套赛车工程中，圈赛和足球各有不同的判定依据。

- [src/tracks/check_goal.cpp](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/src/tracks/check_goal.cpp#L52-L99) 的 `CheckGoal::update` 保留上一球位，`isTriggered` 检查前后位置的连线与有限门线是否相交。[src/tracks/check_lap.cpp](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/src/tracks/check_lap.cpp#L61-L96) 的 `CheckLap::isTriggered` 却在圈赛场景下看沿赛道的距离和是否仍在路上，越圈线还依赖已激活的检查线。两者不能互换。
- [src/modes/soccer_world.cpp](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/src/modes/soccer_world.cpp#L487-L563) 的 `SoccerWorld::onCheckGoalTriggered` 排除开赛前、已结束及回位期间的重复触发，重置并暂停球，按最后触球者记录入球及乌龙。[setBallHitter](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/src/modes/soccer_world.cpp#L747-L771) 记录触球人，同段 `isRaceOver` 在限时与目标进球数间分支。[isCorrectGoal](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/src/modes/soccer_world.cpp#L871-L947) 用门的身份与触球人队伍分辨乌龙，随后 `updateAIData` 分队按距球远近排序，`getAttacker` 从首位之后找可用电脑车手。
- [src/karts/controller/soccer_ai.cpp](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/src/karts/controller/soccer_ai.cpp#L182-L294) 的 `SoccerAI::findTarget` 把追球、取道具和干扰对面追球者分开。追球者在 `determineBallAimingPosition` 里看球、目标与车头的相对位置，角度不好时尝试绕球，必要时先刹车。

**C02 的改法**　W017 可独练，W051 由主人踢三人制，W093 的友谊条件另记。把“最该上前的人”和“谁能来接应”分开算。队友看主人跑出的通道，门将看球到门柱之间的射门角度，防守搭档补空处。两人离球差不多时先维持原分工，等失位或传球再交接。玩家可以通过回做把一个防守者带走。卡丁车的转向半径、道具与冲撞均不适合人的支撑脚和犯规规则。

**判定推演**　上游检查球位轨迹，本作要求**整球过线**。仅作几何示例。若球半径为 0.2 格，球心从场内 0.4 格到门内 0.1 格便反弹，仍有球体压线，零分。下一脚到门内 0.3 格且整球在两柱间，哪怕同一拍弹回也记一球。需要检查实际运动的各段，在首次符合时锁住这次得分，不能只看回弹后的终点。半场对调球门归属，最后一脚碰本方队员仍按进了哪道门计队分。练习摆球可以反复重来，正式局留存最后触球者、已得分标记和死球阶段。

## 2　GNOME Nibbles · 吃下一颗之前，先算自己还剩几条退路

**源码证据**　[1ddea760c0](https://github.com/GNOME/gnome-nibbles/tree/1ddea760c090593a7505280a9f58e31be3f4482b)，C++，[GNOME 主仓](https://gitlab.gnome.org/GNOME/gnome-nibbles)的只读镜像。

- [src/game.cpp](https://github.com/GNOME/gnome-nibbles/blob/1ddea760c090593a7505280a9f58e31be3f4482b/src/game.cpp#L191-L228) 的 `Game::add_bonus` 枚举足以放下奖励的 2×2 空区，剔除墙、虫身、现有奖励和传送入口。普通奖励无处可放会记下待补数量。[move_worms](https://github.com/GNOME/gnome-nibbles/blob/1ddea760c090593a7505280a9f58e31be3f4482b/src/game.cpp#L299-L490) 先处理待补及过期奖励，再汇合各虫的移动准备，执行移动与传送，检查实体头部同格碰撞，最后处理补充、重置和分数通知。
- [src/worm.cpp](https://github.com/GNOME/gnome-nibbles/blob/1ddea760c090593a7505280a9f58e31be3f4482b/src/worm.cpp#L412-L555) 的 `Worm::ai_move` 先在前、左、右看奖励，必要时再向前推算一步。候选方向还要估算阻挡、邻近对手与死巷余量，有些奖励具有例外。抢最近的食物有时恰好会堵死自己。
- [src/tests.cpp](https://github.com/GNOME/gnome-nibbles/blob/1ddea760c090593a7505280a9f58e31be3f4482b/src/tests.cpp#L213-L281) 的 `test_board` 用指定棋盘、种子和初始位置推到终局，对照剩余命、分数、目标长度、已吃奖励数。`test_heads` 给出相遇小局。这里读的是上游测试设计，未执行测试。

**C03 的改法**　W045 主人练街机，W051 直接控制跑动中的菠萝，两地成绩分开。实地只增加光迹长度，犬保持真实步态。实地赛不使用上游的离散棋盘、传送、逐虫线程、掉命和随机刷物。每拍以相同的旧线和可见位置预测双方弧线，退掉旧端后再核实交叉先后。电脑犬可偏好抢灯、逼边或等缺口，但同样受转弯半径、反应时间和光迹长度限制。灯位按公示顺序找双方可达的空位，暂时无位置就等。

**判定推演**　把争夺同一片灯的局面存成三份纸面例题。先让两犬从相反方向同拍进入拾取范围，两犬仍隔开，路线没有接触，各得 1 分，灯灭一次。再让两条路线同拍抵达交点，双方触线，均不得分。最后让先到的一方画线离开，另一方随后压上仍在的线，后者触线。解释得分时标出足点、触线段与先后，灯光粒子和犬尾都不参与判定。把双方更新顺序对调，三题的结果应完全不变。

## 3　Ikemen GO · 按出来、打得到、接得上，是三件事

**源码证据**　[4e073d38ca](https://github.com/ikemen-engine/Ikemen-GO/tree/4e073d38ca42522a61ffab386b0f5bf40d701277)，Go 格斗引擎。这里只看输入和接触处理。

- [src/input.go](https://github.com/ikemen-engine/Ikemen-GO/blob/4e073d38ca42522a61ffab386b0f5bf40d701277/src/input.go#L2554-L2721) 的 `Command.Step` 分别维护已完成步骤的时限、整串指令耗时与完成后可用的缓冲期。命中停顿等状态有单独的缓冲开关。[BufReset](https://github.com/ikemen-engine/Ikemen-GO/blob/4e073d38ca42522a61ffab386b0f5bf40d701277/src/input.go#L3031-L3040) 同时清空输入历史与逐招识别进度。
- [src/char.go](https://github.com/ikemen-engine/Ikemen-GO/blob/4e073d38ca42522a61ffab386b0f5bf40d701277/src/char.go#L11389-L11452) 的 `Char.clsnCheckSingle` 检查角色状态、所需判定框及受击资格，再用位置与朝向判断重叠。[clsnTradeCheck](https://github.com/ikemen-engine/Ikemen-GO/blob/4e073d38ca42522a61ffab386b0f5bf40d701277/src/char.go#L11781-L11820) 还会反查对方的有效攻击及能否打回，满足条件才做交锋裁决，并复用本拍记录的胜方组合。双方精灵贴到一起并不能直接决定谁占优。

**C01 的改法**　W006 街头与 W048 后院共用同一只菠萝、同一张出招表。把方向辨认、允许起手、接触结果、取消资格各亮一格，只在练习时展开。普通玩家仍只看见守、点扑、反击。对手迈进来，先守，再点 J。看见真的碰到以后才接 I。耳尖掠过或点空，重招不能靠之前乱按自动接上。借用问题的拆法，方向串、招式、体力、猫的前摇和退让规则全部按本作定义。无需加载外部角色包或兼容另一套招式脚本。

**判定推演**　同一段“下、下前、前加 J”分别在末段前换边、正常完成、完成后失焦。练习记录应能区分方向串已断、专项已识别、恢复时待执行输入已清空。出招已生效的接触不能因失焦重发。猫狗同拍都够得着时先收集两边触点，再应用格斗专册的同拍规则。收场清掉格挡、方向和预约指令，按着空格回街上不会顺手开门。

## 4　DDNet · 比上次慢在哪一段

**源码证据**　[7414536dcf](https://github.com/ddnet/ddnet/tree/7414536dcfc6e7ef187f609f52e032f2a920c0d7)，C++。把角色运动、计时成绩与旧路线显示拆开读，能看清它们各自需要什么数据。

- [src/game/gamecore.cpp](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/gamecore.cpp#L195-L251) 的 `CCharacterCore::Tick` 按是否接地选择速度、加速度、摩擦和起跳条件。[Move](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/gamecore.cpp#L538-L557) 再解移动与碰撞，接地后更新跳跃状态。
- [src/game/server/entities/character.cpp](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/server/entities/character.cpp#L1638-L1667) 的 `CCharacter::SetTimeCheckpoint` 只在计时已开始、该点尚无本次记录且耗时有效时登记，能与个人最佳那一场的同一点比较。[src/game/server/teams.cpp](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/server/teams.cpp#L203-L227) 的 `CGameTeams::OnCharacterFinish` 区分个人和整队完赛。[OnFinish](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/server/teams.cpp#L827-L910) 用步数和频率算时间，首次或更好才更换个人最佳和配套的分段记录。
- [src/game/client/components/ghost.cpp](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/client/components/ghost.cpp#L294-L311) 的 `CGhost::OnNewSnapshot` 在录制条件满足时采集本地角色快照。[OnRender](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/client/components/ghost.cpp#L327-L372) 根据起点和回放时刻找相邻轨迹点，[StopRecord](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/src/game/client/components/ghost.cpp#L426-L465) 用有效成绩、旧成绩和保存选项判断保留与替换。这里记录的是轨迹点，分段成绩另由计时逻辑维护。

**C05 的改法**　W018 有六道门，菠萝最后一只后爪压过跷板白带才算通过。借用接地判定的思路，保留四爪触点、板角、地面与空中不同的转向能力。原作平台跳跃的武器、钩索、网络预测及客户端显示协议不适用于这里。记录以同一赛道版本、条件和门序为组，雨天干垫另页。场边只显示旧线路简线或时间差，可关闭，绝不产生实体。

**判定推演**　上次无罚时用 58 秒，这次过第三门时快 1 秒，实跑 57 秒却碰落一杆，加 3 秒后成绩 60 秒。仍达标，个人最佳保留 58 秒，不能把这一跑较快的前三门与上次较快的后段拼成一条虚构的纪录。退回补门能重试漏项，不能刷新已认门的时刻。关窗时保存有效步、门序和处罚来源，重开没有离线罚时。下一次练习只摆第三门与那根杆，让玩家看清自己在抢哪一秒。

## 5　Shattered Pixel Dungeon · 记得回程，又能在下一趟碰到新事

**源码证据**　[f04c9b092c](https://github.com/00-Evan/shattered-pixel-dungeon/tree/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200)，Java。下列路径均在 `core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/` 下。

- [Dungeon.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/Dungeon.java#L414-L431) 的 `seedForDepth` 从整局种子、深度与分支得到局部随机序列。[saveLevel](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/Dungeon.java#L699-L717) 另外按存档位、深度、分支保存楼层，[loadLevel](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/Dungeon.java#L826-L840) 从已有数据恢复。种子产生首次布局，实际经历还要另外记住。
- [levels/RegularLevel.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/levels/RegularLevel.java#L106-L166) 的 `initRooms` 先放入口、出口，再配普通、商店、特殊和隐藏房间。`build` 清理旧连接后让构造器试排，再绘制地形。[levels/Level.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/levels/Level.java#L219-L325) 的 `create` 在该层随机序列内建地形、计算标志，之后才放敌人与物件。
- [actors/hero/Hero.java](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/core/src/main/java/com/shatteredpixel/shatteredpixeldungeon/actors/hero/Hero.java#L381-L408) 的 `talentPointsAvailable` 按层级、资格、额外来源和已消费点数计算可用量，`upgradeTalent` 更新选项并通知相应效果。可用资格、已选项、效果生效是可分开检查的三件事。

**遗址的改法**　W069 营地到 W070 矿道是固定地理，W071 低水通向 W074，涨水可以经 W072、W073 绕回。绝不把整个遗址重新洗牌。若给回访者加一轮勘察练习，只在标注过的支路上轮换观察题。比如这次一处给水痕，一处给光源，还有一处能从反坡验证方向。先确保至少有一条可走路线能取得必要信息并返回，再落定题材和可选线索。排不出可解组合就用已审过的固定题。随机流独立于街猫和球赛。

**成长与恢复推演**　第一次看漏水痕，退到矿道仍记得已见的光源。重开沿原路核对，旧题、已看的刻痕与已借的馆灯都在。选择再开一轮才换题。把“见过、会用、带着”拆开。懂得读反光可以在手册里留一张找角度的提示，带着馆灯才有实物照明，归还后依然保留经验。公共路线可直接通行，探索成长不改变标准赛速度与攻击时间窗。舍弃原作逐层随机建图、等级门槛和死亡代价，保留地方熟悉感与新线索。

## 6　Endless Sky · 自己回来了，托运的东西在哪里

**源码证据**　[cb222c4c13](https://github.com/endless-sky/endless-sky/tree/cb222c4c13dbecd0e5cd2130b04457277d2b4358)，C++。研究的是任务和货物处理。以下撤离情境是本作提案，并未把上游描述成一款撤离游戏。

- [source/Mission.cpp](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/Mission.cpp#L1004-L1075) 的 `Mission::CanOffer` 先查地点、出现条件、失败条件和次数，`CanAccept` 再查接受条件和容量。[CanComplete](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/Mission.cpp#L1098-L1154) 先核对完成地点，`IsSatisfied` 另查途中站、目标、非可选计时项、同行对象与异地任务货物。[Do](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/Mission.cpp#L1263-L1310) 处理途经、放弃等触发。
- [source/ConditionSet.cpp](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/ConditionSet.cpp#L377-L411) 的 `ConditionSet::Test` 通过表达式求值，组合条件可以因某项不成立提前返回。[source/MissionAction.cpp](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/MissionAction.cpp#L223-L269) 的 `MissionAction::CanBeDone` 先检查费用、装备等前提，[Do](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/MissionAction.cpp#L316-L360) 才调用对话和实际动作。该版本在特定无对话情形下可以自动接受，本作保留主动选取。
- [source/CargoHold.cpp](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/CargoHold.cpp#L457-L479) 的任务货物 `Transfer` 同时看原有量和接收容量。[AddMissionCargo](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/source/CargoHold.cpp#L591-L609) 即使任务货物不占重量，也能保留归属条目。判断是否携带时，不能把重量为零当作从未取得。

**船上的改法**　保持 W095 前闸、W096 居住舱、W097 货井、W098 样本库和 W100 测绘台可自由参观。试拟一件可选的核对工作。玩家在观察廊亲手取下一张薄薄的校准签，选当场交还，或带到测绘台查时间差。它可以不占负重，但有唯一编号和持有人。异响出现时能立刻放弃调查。撤离通道、犬的安全舱位和返程手续都与接不接这件事无关。原作的舰队库存合并、交易和任务弹窗不会直接进入本作。

**撤离推演**　把签留在样本库托盘，主人先到测绘台。此时只能查看已见线索，不能隔舱交签。若要回去取签，从 W100 沿样本管外的白灯客道就能到 W098。若害怕，从 W100 经 W096 接回留在休息位的菠萝，再回 W095 前闸。换样时 W096 与 W098 之间的近路关闭，留在样本库的人仍可经 W097 回前闸。若签仍由主人保管，撤离时允许在前闸交还，保留调查记录，不补算完成。重新登船，托盘、交还记录和主人背包不能同时出现同一件实物。玩家下次愿意回来，是因为还想知道两处记录差了多少。

## 7　Luanti · 一百处地方如何共享同一扇门

**源码证据**　[94e22d857e](https://github.com/luanti-org/luanti/tree/94e22d857e14b69528fa14e865d935353abc5cd8)，C++ 世界创作平台。这里看内容装配，不把它算成一款额外的成品游戏。

- [src/content/mods.cpp](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/src/content/mods.cpp#L64-L139) 的 `parseModContents` 分开读取必需和可选依赖。[src/content/mod_configuration.cpp](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/src/content/mod_configuration.cpp#L197-L321) 的 `ModConfiguration::checkConflictsAndDeps` 先报告未解的名称冲突，`resolveDependencies` 把已存在的可选包纳入排序，逐次消去已满足项，未满足部分单留。
- [src/nodedef.cpp](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/src/nodedef.cpp#L738-L753) 的 `NodeDefManager::getId` 查含别名的映射。[set](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/src/nodedef.cpp#L963-L1004) 按名称复用或分配内部编号，更新定义与分组。[updateAliases](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/src/nodedef.cpp#L1032-L1044) 将能解析的别名指向目标编号。这个注册表处理定义，不等同于每个场内物件的身份。

**世界的改法**　W051 的地面、公共绕路、出入口与会合位归同一场所定义。C02 需要门架、触球与裁判规则，C03 需要光迹、收灯与犬的转弯规则。两者都依赖场地，却不互相依赖。旧 V48 和新 W048 指向同一院门，存档里的门闩、猫和预约各只有一份。内容只装载经核验的数据，不运行下载的模组脚本。标识改名需要明确迁移，重复标识拒绝覆盖。场景实例、规则版本和图集替换分开管理。

**缺件推演**　一次更新遗漏盐仓灯序表。核验时明确指出 C03 所缺的表，拒绝将坏组合当作完整发行包。已安装版本应能保留原规则，不能用另一个灯序继续计成绩。仅缺可选赛后装饰时，去掉装饰仍能踢球。旧赛局必需的定义确实无法恢复时，按中性退场处理。人犬回合法出口，实物和已确认的旧成绩保留。关门或换包都不封 W050 到 W052 之间的公共通道。

## 8　进同一个世界，怎样验证取舍

沿用[程序架构](architecture.md)中唯一活动会话、固定步、输入代次与事务保存的提案。下表列出后续做小样时最值得故意打断的时刻。**这是验收问题，尚无试玩结果。**

| 打断的瞬间 | 只存已发生的事 | 恢复后怎样识别错误 |
| --- | --- | --- |
| W051 球弹回，刚记分便关窗 | 此局、半场、攻守门、最后触球者、越线记录、球与比分同次提交 | 如果补播庆祝又加分，说明显示层在写得分 |
| W051 换成光迹，主人仍按着射门键 | 先释放旧场地占用，收门后只在有效邀请和主动交接时切输入 | 菠萝若一上场便冲刺，或远处的犬忽然出现在场内，交接失败 |
| W048 点扑接触后失焦 | 参战实体、动作阶段、本招已触目标和斗志一起保存，清掉尚未执行的按键 | 恢复后重复扣斗志或自动接重招，都能定位到触点或缓冲 |
| W018 路线图卸载或旧轨迹缺失 | 正式成绩与过门时间独立保存，旧路线只供显示 | 无旧线仍应能完赛。旧线挡人、影响计时或占据第二个犬位均不合格 |
| W071 水位变动或 W098 的签刚交出去 | 出入口状态、支线进度、唯一物件保管者与人犬所在位置分别保存 | 关窗不重抽线索，封路仍有回程，重复确认不重复交付 |

后续做对照试玩时，建议先看盐仓同一块地能否先后承载两项比赛，再用后院和矮坡检查方向切换、角色触点和计时能否复用。最后把同一张校准签带过两个舱段，途中折返。每次试玩都请玩家说出刚才哪里失手、下一次会换哪一步。若只能说“我再刷高一点数值”，就回到站位、动作提示和结果反馈重新设计。

## 9　来源与发行边界

[固定提交与文件索引](game-source-index.json)登记 7 个项目共 34 个文件，含 23 个实现文件、1 个上游测试源文件、9 个许可或版权文件、1 篇官方改版指南。本文链接定位到该提交的实际路径和相关行段。研究时按 GitHub 提交树核对原始文件的 Git blob 标识，另记字节数和 SHA-256 方便复查。读的是相关函数、声明与例子，没有构建、运行或全面审计任何上游项目。

| 项目 | 本次所读代码的证据 | 发行前要另查的内容 |
| --- | --- | --- |
| SuperTuxKart | 4 个所读 C++ 文件头与 [COPYING](https://github.com/supertuxkart/stk-code/blob/edc2278e2a02d5de7706a350239f95182783fce0/COPYING) 均为 GPL-3.0-or-later | 数据目录混合许可，上游要求按各目录的许可表逐件看 |
| GNOME Nibbles | 2 个实现文件和 1 个测试文件头均写 GPL 第 3 版或后续版本，仓内有 [gpl-3.0.txt](https://github.com/GNOME/gnome-nibbles/blob/1ddea760c090593a7505280a9f58e31be3f4482b/gpl-3.0.txt) | 本次只核对这些代码，不推及其棋盘、美术、图标或其他资源 |
| Ikemen GO | [LICENCE.txt](https://github.com/ikemen-engine/Ikemen-GO/blob/4e073d38ca42522a61ffab386b0f5bf40d701277/LICENCE.txt) 明列引擎与仓内脚本为 MIT | 指定字体和图标另列 CC BY 3.0，发行版额外素材要看 `ScreenpackLicence.txt`。兼容的第三方角色包不在本次核验内 |
| DDNet | [license.txt](https://github.com/ddnet/ddnet/blob/7414536dcfc6e7ef187f609f52e032f2a920c0d7/license.txt) 的软件部分列 zlib 式条款，涉及来源、改版标注与源码分发时保留声明 | 所读文件有旧许可文件名或只列署名，若要复用先核对沿革。数据、皮肤、字体和外部库另列 |
| Shattered Pixel Dungeon | 4 个 Java 文件头均为 GPL-3.0-or-later，见 [LICENSE.txt](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/LICENSE.txt) | [docs/recommended-changes.md](https://github.com/00-Evan/shattered-pixel-dungeon/blob/f04c9b092c9ebd8f7b2bb1e23fc67c30a39c3200/docs/recommended-changes.md) 另谈应用名、包名、图标、署名和商店辨识。没有逐项核验其美术或第三方资源 |
| Endless Sky | 4 个 C++ 文件头均为 GPL-3.0-or-later，见 [license.txt](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/license.txt) | [copyright](https://github.com/endless-sky/endless-sky/blob/cb222c4c13dbecd0e5cd2130b04457277d2b4358/copyright) 按文件和路径列图像等例外，不能据根许可一概处理 |
| Luanti | 3 个文件头均标 LGPL-2.1-or-later，见 [COPYING.LESSER](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/COPYING.LESSER) | [LICENSE.txt](https://github.com/luanti-org/luanti/blob/94e22d857e14b69528fa14e865d935353abc5cd8/LICENSE.txt) 区分引擎、第三方库及不同来源的纹理和声音。外部游戏、模组也要单查 |

这里登记的是可复查的研究来源。未将任何上游实现、图像、角色、关卡、文字包、字体、音频或商标放入游戏。未来若决定引入代码或资产，先按实际版本、文件、依赖、改动和拟发行方式逐项核对声明、署名、源码提供等适用条件，保留审查依据后再决定。公开可读本身不足以证明能直接并入闭源发行。商业作品只作体验参照，不取泄漏源码或现成素材。
