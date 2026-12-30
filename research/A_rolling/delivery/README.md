# A生产包交付

`build_production_package.py`从当前仓库现行资产构建可搬迁的生产接续ZIP，不运行模型、不提交知识轮、不修改生产库或K135。

```sh
python research/A_rolling/delivery/build_production_package.py --out /实际输出目录/A_Production_20261229_K134.zip
```

包内包含全部生产state与pilot、原始文章和评论、当前工具/提示词/认知原文、旧研究导入依赖及质量修复记录；排除独立validation、对比实验、重复checkpoints和旧export。包根入口专用于本地生产，仓库原版入口转存package_provenance/repository。源文件逐一校验不改字节。PACKAGE_INFO记录真实来源提交和生产状态，PACKAGE_MANIFEST记录全部交付文件哈希；不包含Git目录和凭据。

交付前解压到带空格的新路径，运行verify_package及完整工具测试，并在解压库上只读准备临时下一轮、生成新路径Research packet和Main方法；不假装已跑豆包。通过后保存校验结果与ZIP哈希。开始生产后manifest不用于判定合法增量是否损坏。
