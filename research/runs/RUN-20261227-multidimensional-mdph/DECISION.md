# Paper #3：任意有限记忆、真四方向与可用证书

当前唯一首要主线保持为多维MDPH。C544–C547首轮结果已保存；作者继续要求四维收编、检验证明是否更简便并形成给Gemini的材料。本轮新增C548–C550及可执行有理有限势差证书器，沿同一稿更新，不继续第二篇。

## 已闭合的数学内容

- [C548](../../topics/multidimensional_mdph/finite_memory.md#lags)：任意非负滞后同一非负势及m+1列曲率收益，常历史最优平方和常数；正惯性临界最佳/平均平方残差O(N⁻¹ᐟ²)，固定轨道小o，二维PPA和凸双线性PDHG跨问题达到同阶。原生PDHG两prox全局唯一与真残差转换完整。
- [C549](../../topics/multidimensional_mdph/signed_memory.md#signed)：有符号稳定历史的频率门与固定递推单锚闭图类的最优统一最佳迭代/平方和系数。中心ξ最近锚和当前位置最近锚有显式迁移代价；下界不是跨算法oracle下界，亦不直接属于PDHG类。
- [C550](../../topics/multidimensional_mdph/four_block_admm.md#admm-four)：两变量非凸ADMM的四组坐标松弛，原prox和KKT残差、局部锐半径7/25、中央三维面与四维盒分离、同三坐标全过程边际一收一离管、共同rank4与rank≤3／固定SPD同锚证书分离。正定K限非共线开角域。等参局部门<3/2，全局驻点门≤1/2，端点可落非极小驻点。

## 统一价值的实际判断

[逐篇对照](../../topics/multidimensional_mdph/finite_memory.md#sources)核同一算法、假设和残差：OGDA+整个原参数族可由一个Lipschitz支付和平方收编；惯性PDHG得到更小显式常数；Halpern同误差有限步扣减改进不改变总调用复杂度。CEG+原定步长证明已短，单一球面径向式也可更短，因此未宣布所有证明均被简化。PEP/IQC、矩阵松弛、谱因子和奇偶边际机制本身已有先例。MiKM等近例完整参数比较尚未完成。

[证书工具](../../code/multidimensional_mdph/certifier/README.md)输出可由标准库独立检查的有理原始／对偶证据、Farkas矛盾或可行改进射线。实际四列PPA边给−3001/2400最优距离势差及881/1440曲率扣减，并有真实距离及完整唯一近端实现。该边只核接口，不声称后继自动满足同一图条件。

## 独立重构与执行

三名gpt-6.3-astra/persistent席分别构造四维、统一推导、反驳与一手对照。正权／临界与signed分别双向独立重构，四块原始算法及有限前缀由另两席核过，主代理核承重公式并执行[五项扩展检查](artifacts/extension_checks.json)。检测并修复了EG+恒等式漏a、Böhm锚零点桥、含误差Halpern的终点支付、十进制JSON先转float精度损失，以及稿件外文式号被误重编号等问题。

唯一当前[稿件](../../manuscripts/multidimensional_mdph/main_zh.md)为1524行，SHA256为077e8e7f0b55e513b921f663ec8c1d7bdddf733ecccaf99fb01f849ead7ced74，已获独立数学及语言/读者末读。后续编辑沿该文件继续。

## 作者可交出的材料与后续

[Gemini入口](../../manuscripts/multidimensional_mdph/GEMINI_HANDOFF.md)与其旁的ZIP打包当前文章、七份规范、代码和精确证书，另有文件清单。未向外部服务发送。当前主请求中二维、三维、四维及任意有限记忆的具体接口已补齐；不等于已经刻画全宇宙非单调算法。下一步优先按独立复核的实际反例／缺口修订，补近例全文、自然模型在线K及更广分裂的完整原变量保证。

全库结构检查与稀疏历史缺件相对于4d06e3b的新增差异写入同目录extension_repository_checks.json；不把链接或有限计算检查称为全球新颖性证明。
