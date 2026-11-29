# 用现成 LLM 学习《窥市寻真》

主控按批派真实 Work 工作者。固定版 genagents 提供原生记忆、重要性、反思、检索和回答。代码完整保存用户提供的原始 Markdown、出版日期、段落位置、已接受响应和状态快照。每批可读的认识随原生 ZIP 交付，累计档收录作者正文和原文索引。

## 交给 Pro 的独立执行包

包内 `PRO_START.md` 是启动词，`START_HERE.md` 记录派工、即时交付、中断恢复、旧批补交和问答命令。每个正式批次先上传，在同一对话发出真实文件链接，登记后立即派下一批。上传成功到发消息之间保留独立断点。

从仓库重建独立 ZIP 时，在私有目录准备原始文章包和固定依赖：

```sh
git submodule update --init tools/author_clone/upstream/genagents
python tools/author_clone/download_bge.py /private/bge
python -m pip download --only-binary=:all: --dest /private/wheels \
  -r tools/author_clone/requirements.txt
python tools/author_clone/build_pro_zip.py --archive /private/articles.zip \
  --encoder /private/bge --token-cache /private/o200k_base.tiktoken \
  --wheels /private/wheels --output /private/kuishixunzhen-pro.zip
```

在 CPython 3.12 Linux x86_64 上准备离线依赖。编码器目录需带 BGE 的 MIT 许可证。token 文件使用 tiktoken 的 `o200k_base` 词表，构建时校验原文、原生源码、词表和编码器 SHA-256。包带用户文章，独立 ZIP、文章、运行目录和学习结果保留在私有工作区。

仓库入口 `python work.py author --run RUN next` 仍可用于调度。独立 ZIP 直接运行 `python BOOTSTRAP.py`。
