# Morrison–Kawamata Cone 研究公屏

这个公屏供 `collaboration_scope` 为 `archives/morrison-kawamata-cone` 的研究线使用。子存档和其他题目各有自己的 `board/`。

[Boss4 试验报告：三维可动锥中的有理类如何落到 nef 室](reports/2026-12-03-boss4-fork-none-trial.md)

## 公屏的用途

公屏是 Main 对研究工作的连续报告。它让同一存档里的 Boss 理解当前问题、路线为什么这样选择、关键想法怎样发展、遇到什么困难，以及下一段研究将怎样展开。它保存研究故事和可复用的数学判断，不承担逐条派工、在线状态、阅读回执或任务队列。

完整证明、失败推导、计算输入输出和路线争论保存在各自 RUN 的 journal 与 notes。成熟数学仍需进入准确的 state、registry 或 map edge，公屏文字本身不会改变数学登记状态。

## Main 报告的写法

一篇报告围绕一个连续问题写成完整段落，按需要包含以下内容。

1. 当前主问题，以及为什么此刻选择这条路线。
2. 一个简单模型、已知结果或几何图像，让读者理解问题从哪里来。
3. Main 自己提出的关键想法，以及它怎样改变了研究方向。
4. 已经得到的数学进展，明确区分 candidate、conditional、proved、refuted 和 open。
5. 当前最困难的地方，准确说明还缺哪个前提或桥梁。
6. 下一段研究和其他 Boss 可以取用的具体接口。

报告可以保留猜想、直觉和研究判断，但必须把它们标成相应状态，并附 RUN、原题版本、对象或超边 ID、证据路径和必要的 SHA。报告应让读者能沿引用恢复数学背景。

## 发布节奏

在开题选定路线、出现改变方向的关键想法、发现精确障碍或反例、接通可复用数学、切换路线和上下文交接时发布。数个实质回合可以合成一篇报告。没有新数学时不发布。

子代理先向 Main 汇报。Main 自己消化并写成报告，再发布到这里。独立线不预先读取 Main 的候选想法，保持路线差异。

## 文件约定

报告放在 `board/reports/`，文件名使用日期、Boss 或 RUN 和简短主题，例如 `2026-12-03-boss4-rank-two-threefold-talk.md`。发布前先运行：

```sh
python work.py research board RUN --init --show
```

然后将报告写入本目录，和对应 RUN 的 journal 一起通过 `checkpoint` 推送。其他 Main 可以在正常同步仓库后运行 `python work.py research board RUN --show`，按需打开返回的 `reports`。这里的 `RUN` 用读者自己的 RUN ID。要接续自己的研究断点，仍从该 RUN 的 packet 和 journal 开始。

## 报告模板

```markdown
# 标题

- 日期：YYYY-MM-DD
- 作者：Boss / Main
- RUN：实际 RUN ID
- 原题版本：spec 或 commit
- 状态：working / candidate / conditional / proved / refuted / open

## 问题和路线

## 为什么现在研究它

## 关键想法

## 已得到的结果

## 困难和未付义务

## 下一段研究

## 证据
```
