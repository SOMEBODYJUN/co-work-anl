# 第一次独立试玩

你收到的交接应只有本页、一个中性工作号 `JOB` 和交接摘要 `HANDOFF_HEAD`，以及本机工作站和隔离世界的必要操作条件。首次观察前不用 `start`、`context`、普通 `claim` 或 `inspect`，不要打开题名列表、实现、剧透截图、设计稿或作者报告。独立性来自真正的新执行者。窄输出不会抹去你已经知道的内容。若先前已接触解法、操作过同一关卡或参与制作，如实标注，不把熟练路线算作首次体验。

## 核对并领取

已有授权检出的执行者直接在项目根按本机模式选择下方函数。独立 Chat 首次进入时按根规则使用本次附带的仓库外文件，先取得普通检出。`WORK_PY`、`TOKEN_FILE` 与 `CHECKOUT` 只在本机设置。

```bash
CA=/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem
if test -f "$CA"; then export GIT_SSL_CAINFO="$CA"; fi
export AGENT_WORK_PY="$(realpath "$WORK_PY")"
python "$AGENT_WORK_PY" --repo "$CHECKOUT" open --token-file "$TOKEN_FILE" \
  --remote https://github.com/SOMEBODYJUN/co-work-anl.git --branch work/ai-workstation \
  --path minecraft --path experiments/cloud-game-route/deliverables/pineapple-cloud-probe.mrpack
cd "$CHECKOUT"
cat AGENTS.md
git status -sb --untracked-files=no
agent_run() { python agent_work.py "$@"; }
```

同一检出由根代理统一提交时，不另开仓库，改用 `agent_run() { python agent_work.py --local --worker "$WORKER" "$@"; }`。`WORKER` 是本人稳定且与他人不同的本机代号。独立 Chat 之间不可用本机模式抢单。

```bash
agent_run player-context "$JOB" --expect "$HANDOFF_HEAD" --claim
```

不带 `--claim` 只核对。确认 `player.claimed` 为真，独立检出首次认领还要确认 `mode=pushed`。保存返回的 `player.head` 为 `PLAY_HEAD`，`player.attempt` 为 `ATTEMPT`。准备开机前用 `agent_run player-context "$JOB" --expect "$PLAY_HEAD"` 复核。版本、归属、依赖或网络异常时，请协调者检查并给出新的有效交接。不要通过普通领取查询原因，避免泄漏作者信息。

**如有玩家页，先读返回的 `player.guide.markdown`。** 包内就是本次核对过的全文，`guide.path` 和 `guide.sha256` 标明仓库路径和原始文件摘要。只按对应阶段的公开准备说明操作，不需要向作者另问地图准备命令，也不要打开普通任务入口。如果只有 `entry`，它应足以直接进入可玩内容。看到空白开发世界且缺少必要准备说明时，先保存失败现场，退回交接。别自行猜命令、换地图或查源码。

## 启动和记录

- 核对 `player.build` 中的平台版本、依赖收据和工作树摘要。这些是应构建的输入。现场仍须真正完成构建并确认客户端加载正确。
- 先确认没人占用同一个客户端、构建、状态目录或存档。`MC_STATE` 仅指本机授权的隔离目录。按 `player.launch.prepare` 顺序准备环境，核对 `world` 后执行 `play`。新单人世界在启动后创建。备份用本机 `MC_BACKUP` 和未占用的新名字 `MC_WORLD`，仅在尚无隔离副本且获准恢复时还原一次。协调者已备空副本时直接打开该副本。
- `launch.setup=once` 表示这次需要准备新图。只在确认尚未安放的隔离副本中按玩家页做一次管理员准备，确认生效再从指定入口开始。`launch.setup=ready` 表示直接选择已准备好的同一副本，跳过还原、初始化和首次安放。重进前执行 `agent_run player-context "$JOB" --expect "$PLAY_HEAD" --rejoin` 再核对。它只返回重进说明，不检查存档内部。若现场情况与说明不符，先停下核实。
- 每次启动都沿用返回的 `launch.play`。其中 `--effects` 只启用已锁定的非音乐基础效果，别另加全量音频或自行补音乐。参数是否生效仍要实测。
- 有混音要求时为每次启动取不同的 `MC_MIX`，实际操作前后按 `mix.mark` 打点，正常退出后用 `mix.report` 核对。混音、原始日志、本机路径和私有世界不入库。未试听的部分要标明。
- 一个调用保持游戏运行，另一个调用用 `launch.focus` 和截图检查真实界面。操作入口是 `python workstation.py --state-dir "$MC_STATE" ui '<JSON>'`。菜单点击用 `{"action":"click","x":640,"y":264}`，坐标依现场调整。世界内右键用 `{"action":"button","button":3}`，短走和转头用 `{"action":"gesture","keys":["w"],"seconds":0.4,"dx":30,"dy":0}`，截图用 `{"action":"capture","name":"first.png"}`。`entry` 是出生点、入口坐标或一条公开的起始命令。命令在游戏里使用，别把它交给 shell。坐标用于定位，调试跳过的部分另记。
- 先按玩家可见信息独立游玩。第一次犹豫时，记录原先的判断、促成行动的线索和实际结果。观察反馈、反例与回程。按 Esc 正常保存退出，再打开同一副本核对持续状态。结束后释放客户端与状态目录。

把首次观察和可分享截图放进 `.state/production/work/$JOB/$ATTEMPT/`，先固定初见记录再看作者意图。`agent_run checkpoint "$JOB" '初见记录已保存，准备进行对照' --report first.md --evidence first.png` 可封存这份记录并续租。此时普通输出会显示任务信息，之后按[运行手册](../OPERATING.md)交单与独立复核。不要提交含路径、账号、私人材料或声轨的原始证据。
