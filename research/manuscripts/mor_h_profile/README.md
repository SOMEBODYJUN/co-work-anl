# 距离剖面与近端点算法收敛

这是按作者锁定结构重新编写的中文 LaTeX 主稿草案。

章节顺序如下。

1. 第一节为 Introduction。前半部分说明 PPA 收敛判定问题和已有路线，后半部分定义距离剖面并给出基本引理。
2. 第二节给出完整近端纤维上的 PPA 收敛定理。
3. 第三节解释距离剖面与正则性、次单调性的本质关系，并给出可核验例。
4. 第四节比较既有理论。
5. 第五节研究 profile class 上的 sharp 两支界、阈值和 surplus-paid 结果。
6. 第六节列出覆盖、有限长度和指定安全零簇的边界。
7. 第七节定义验证器接口。
8. 第八节建立 AC 电网模型并报告当前 host-level 实验。

编译命令为

```bash
tectonic main_zh.tex
```

当前文件没有加入正式参考文献条目。引用将在文献逐条核对后加入。AC 实验部分明确区分 Euclidean true operator residual、AC 方程的 infinity-norm mismatch 和 H-inspired 工作管 guard。
