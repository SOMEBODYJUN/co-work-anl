# 固定上游验证

现有执行环境安装的 SciPy 1.17.0，BSD 许可随附。分布实现与测试文件哈希在 [原例输出](example.json)。上游标签为 [SciPy v1.17.0](https://github.com/scipy/scipy/tree/v1.17.0)，[API 中的数值原例](https://docs.scipy.org/doc/scipy-1.17.0/reference/generated/scipy.stats.hypergeom.html) 以 20 只动物、7 只狗、不放回选 12 只调用冻结分布求 PMF。保留原例的数值计算，绘图环节省略。安装源码的 Python 层转交 Boost Math，实际原版出数由安装 wheel 给出。

执行环境没有 pytest。运行器从安装包带的测试源码直接加载原始 TestHypergeom 类，调用其中不依赖 pytest fixtures 的五项方法，覆盖参数端点、概率精度、CDF 与极尾 SF。记录见 [执行结果](check.json)。应用脚本对真实报告范围逐格核对 PMF，再用分数卷积保留整数精度，避免测试样本数由组合条数虚扩。

    B=research/B/20261213_quant_study/continuation/naming_selection
    OPENBLAS_NUM_THREADS=1 python -B "$B/upstream/check.py"
