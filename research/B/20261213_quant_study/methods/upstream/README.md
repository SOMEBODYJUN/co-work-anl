# Microsoft Qlib 独立取得与原例

以 [microsoft/qlib v0.9.8](https://github.com/microsoft/qlib/tree/54355232463878d2eebb91fe0ee5fa7fa1f5976c) 为来源。实际请求 [官方 tags API](https://api.github.com/repos/microsoft/qlib/git/ref/tags/v0.9.8) 的响应保存在 tag.json，指向 commit 54355232463878d2eebb91fe0ee5fa7fa1f5976c。源码和例程按 Microsoft MIT 授权，保留原始 LICENSE。未把测试行情另行发布。

在本目录可重新获取并打包。全量 tar.gz 的 SHA-256 为 2630d3b12feaef95665c2f2127814768593e6850847a88bf4a7ddf8b4dbadec1。仓库保留未修改的 qlib/ 源码树、构建入口、三份文档与用到的测试，去掉不相干的图文、脚本等。pack_source.py 从固定下载字节重建，抽取件 qlib-source.tar.gz 的 SHA-256 为 4e552de02aecbcd9b94688aad1b92ea3a16cf857cba99815a2ab43d917c9d791。upstream-files.sha256 可逐一核查关键原件。

```sh
curl -fsSL https://api.github.com/repos/microsoft/qlib/git/ref/tags/v0.9.8 -o /tmp/qlib-tag.json
curl -fsSL https://codeload.github.com/microsoft/qlib/tar.gz/54355232463878d2eebb91fe0ee5fa7fa1f5976c -o /tmp/qlib-src.tar.gz
python3 pack_source.py /tmp/qlib-src.tar.gz
```

本次先取源码，另试 pip download 的 cp312 二进制 pyqlib==0.9.8，当前索引只返回 0.9.6、0.9.7，未回退版本。默认编译器 clang++ 缺失，改用 gcc、g++ 可直接构建 rolling 和 expanding 两个 Cython 扩展。下载归档无 Git 元数据，给 setuptools-scm 指定已核实的标签号。运行环境 Linux x86_64、Python 3.12.16，实际使用的依赖和传递依赖见 ../requirements.txt。上游 pyproject.toml 列出完整依赖，此处只装所用模块需要的子集，以 mlflow-skinny 3.12.1 提供本地跟踪。未启动 Redis 服务、交易回测或深度模型。

在 methods 目录执行以下命令，构建位置应在 git 工作树外。原版测试需要额外下载约 52 MB 的上游指定小行情样例，运行升学适配器不需要。replay.sh 固定了该数据的 URL 和 SHA-256，并把 HOME 隔离在新目录。原版 Recorder 会记录当前工作目录的 git 差异，所以仅在独立源码目录复验，不把本地跟踪目录入库。

```sh
bash setup_qlib.sh /tmp/b-qlib
bash upstream/replay.sh /tmp/b-qlib
```

original_tests.txt 是原版测试实际 stdout。13 项通过，包括 DataHandlerLP.from_df、四种 processor 用例、Recorder 启动和本地查找、七个索引用例。另一次打开警告汇总的运行显示，17 个警告中 16 个是 pandas 给 float32 列写入 float64 的未来兼容性，1 个是 MLflow 本地文件后端弃用提示。适配数据预先转 float64。原例不检验招生字段的语义或证据资格。
