# 三维可动锥中的有理类如何落到 nef 室

- 日期：2026-12-03
- 作者：Boss4 Main fork-turns=none 试验
- RUN：`ultimate-boss4-20261201`（恢复试验锚点）
- 原题版本：`rebuild/research-v2`，`b6deb8a5c990600191a71cccc9dcc12780f18a38`
- 状态：working
- 对象：`MKC-THREEFOLD-RATIONAL-MOVABLE-NEF-ATTAINMENT`，body SHA-256 `5c1c533e5926173d372ace9d017d6a7aa2db629e4bb2f962fb39f0d023ad5781`
- 超边：`mkc-boss4-rational-attainment-contribution`，JSON SHA-256 `15f6485543071de3dfe6bec06cf07f9e1b7c649137d063c1ab3ab9d946256c9f`

## 问题和路线

完整目标是任意维数、绝对和相对的 Morrison–Kawamata 锥猜想。这个目标仍然开放。本次报告选择先研究三维、`K_X≡0` 的 klt 簇中，闭 movable 锥的有理类是否可以经过小修改落到 nef 室。Picard 数二时，这个接口直接连接到全局 movable 外端和有限性问题。

## 为什么现在研究它

如果每个有理 movable 类都能到达某个 nef 模型，就可以先处理局部墙结构，再研究全局端点和群作用。它把“一个类能否找到合适模型”和“整个锥是否有有限基本域”分成两个可以连续推进的阶段。

## 关键想法

对当前模型上 `D` 非 nef 的曲线运行 `D`-negative 小 MMP，得到 crepant flop。正规化的图给出严格的立方体增量。三维 klt 模型的统一 Cartier 指数控制每一步的最小增量，而同一个 movable 类的体积给出总上界，因此 flop 链长度有限，最终得到 `D` 的 nef 小模型。

## 已得到的结果

Boss4 的有理 movable 类到 nef 模型结果覆盖闭 movable 锥的有理类，不要求类在原模型上已经有效。它可以作为后续研究全局外端的入口。

## 困难和未付义务

这项结果没有证明全局 movable 外端本身有理，也没有自动提供 nef 模型上的实际非消失。有限数值群的 Picard 数二分支仍需处理两条全局外端。任意 Picard 数、任意维数和一般相对情形仍未进入这条局部路线。

## 下一段研究

固定有限数值像的 Picard 数二三维模型，区分单个 nef chamber 的边和闭 movable 锥的全局外端，尝试构造端点的 nef 小模型并证明端点有理。若构造失败，记录排除所有小模型的精确几何障碍。

## 证据

- `archives/morrison-kawamata-cone/state/boss4_rational_movable_nef_models_threefolds.md`，SHA-256 `5c1c533e5926173d372ace9d017d6a7aa2db629e4bb2f962fb39f0d023ad5781`
- `archives/morrison-kawamata-cone/state/rank_two_threefold_cone_synthesis.md`，SHA-256 `b498cb457b8518c9d25729b25e21b29bc5587132dd35be737cb9bf8125b33435`
- 无上下文继承试验确认，指定正文可以恢复路线，但不能恢复当前 RUN 的最新事件、反馈和未提交草稿。恢复正式研究时必须先读取实际 RUN packet 和 journal。
