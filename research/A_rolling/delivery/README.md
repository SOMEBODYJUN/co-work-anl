# A生产包交付

`build_production_package.py`只打包当前生产接续必需文件，不运行模型、不提交知识轮、不修改生产库或K135。现行交付是A_Run_20261229_K134.zip，替代上一版带完整历史工作目录的大包。

```sh
python research/A_rolling/delivery/build_production_package.py --out /实际输出目录/A_Run_20261229_K134.zip
```

包内仅含三份Python运行工具、现行RUN_A/两席及主控方法/06与07/指南/数据格式约定、一个生产数据库和K135未完成目录。原文、评论、旧研究及已提交轮归档已经完整嵌入数据库，不重复携带JSONL或历史工作目录。不打包pilot、旧轮文件、备份、旧导出、实验、审计、测试、构建脚本或仓库历史入口。PACKAGE_MANIFEST记录来源提交、真实进度和文件哈希；不包含Git目录和凭据。

交付前解压到带空格的新路径，校验全部文件哈希和数据库完整性；逐条核数据库原文与原始JSONL一致；实际测试status、来源与知识查询、Main刷新、当前及新轮packet、专题packet、backup/export，以及在解压库副本上合成提交一轮并准备下一项。测试与校验产物留仓库，不塞进生产包。开始生产后manifest不用于判定合法增量是否损坏。
