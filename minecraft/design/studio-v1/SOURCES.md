# 三本书的私有读取与续读

[来源卡](source-index.json)可直接载入[设计工作台](README.md)。每张卡用文件字节的 SHA-256 绑定本次版本，公开保存书名、作者、格式、定位、结构和原创摘要。原件留在本次授权的私有工作区，随时可以从原件重建目录与片段。换环境只恢复快照时仍能用已有设计，继续读书则需同一份原件。

## 已查到哪一层

三本书都已扫描完整结构、试读局部，均未通读。结构扫描只决定怎么切分与找回。实际创作进度看[首轮执行及收据](pilot/README.md)。

| 来源 | 实测结构 | 试读与可用的设计问题 |
| --- | --- | --- |
| `src-beipai` 云峰《北派盗墓笔记》 | GB18030 严格解码 141,967 行。1,807 个阅读单元，140,151 个非空正文行。 | `u2:p1-10` 对应原第 73–82 行。新人看见空位就想摆货，邻摊先谈钱。玩家有货无摊时，向谁付钱才管用？ |
| `src-midao` 蛇从革《密道追踪》 | OPF 指定 24 个 XHTML 文档，含 10 组章图和正文。清单有 13 个图片资源、0 个音频资源。 | `u5:p1-3` 在 `OEBPS/text00004.html`。异常把陌生人吸引到一处，夜班工作解释了其中一人的出现。谁能看见什么，又为什么不肯马上走？ |
| `src-gaoyan` 高延《墓葬（下）》 | 405 个 PDF 物理页，每页一幅扫描图。无可提取文字，无书签。 | `u4:page` 为图 3-1。`u72:page` 印刷页 666，图 3-5 与围墙讨论同页。`u76:page` 印刷页 670 又引图 3-5 讨论墓前水池及出水口。让玩家绕过侧墙时才察觉水流，回头看正面却找不到出口。 |

**长篇重号。** TXT 第 1–6 行为书前信息，第 141,966–141,967 行为尾注。中间有 1,757 个规则章题、28 处错写或前缀混入的章题和 22 处独立分隔标记。逐处检查了异常行和前后章号。22 个分隔处都伴随编号跳变，用 `untitled` 单独保留后续正文，不补写章名，也不据此推定正式章节总数。数字章号会重复，定位始终用文件内次序。异常坐标只对该摘要对应的文件生效。TXT 的 `first_line` 含章题或分隔行，`paragraphs[].line` 精确到文件中的正文行，保留缩进。

**章图与目录。** EPUB 从 `META-INF/container.xml` 找到 OPF，按 `spine` 排序。第 1–3 单元为书前资料，4、6 到 22 的偶数单元为各章图，紧邻的奇数单元为正文，24 是书内目录。NCX 两个书前条目同指第 3 单元，故将导航标签单独放在 `navigation`，保留第 2 单元。段落按 XHTML 正文块排列，行内标签不拆段。图像路径按所在文档解析，仅在读取时缓存对应的 JPEG、PNG。工具不执行脚本，不播放音频。

**扫描页。** 先看整页，保留图号、图注和上下文。PDF 的 `uN` 始终用物理页，印刷页和页码标签另记，不套用全书偏移。此版的印刷页由目读确认。扫描页的 `paragraphs` 为空，必须打开 `render` 才算看到资料。若图上细节辨不出，在该处记下待核对内容，其他可用细节照常设计。文字型 PDF 另返回文字块及 `bbox` 页面坐标，仍保留同页图像。工具未做 OCR。

## 从原件重跑

在仓库根执行。将 `TXT`、`EPUB`、`PDF` 设为这三份本地原件的路径。TXT、EPUB 用 Python 标准库。用 `--source` 指定来源时，摘要不匹配就停止，避免把不同版本的段号记到同一张卡。若确为新版，先独立扫描，另建来源 ID，再按新定位排任务。

**首次恢复 PDF 读取器。** 在云端 Linux 工作区按[依赖锁](../../tools/requirements-studio-pdf.txt)建立局部环境，无需激活或改动系统 Python。后续会话直接调用该环境中的 Python 即可。

```bash
python -m venv .state/studio-v1/pdf-venv
.state/studio-v1/pdf-venv/bin/python -m pip install --only-binary=:all: -r minecraft/tools/requirements-studio-pdf.txt
.state/studio-v1/pdf-venv/bin/python minecraft/tools/studio_sources.py read "$PDF" --source src-gaoyan --locator u72:page
.state/studio-v1/pdf-venv/bin/python -m unittest discover -s minecraft/tests -p 'test_studio_sources.py'
```

本次在 Python 3.12.16 新建的独立环境中安装 PyMuPDF 1.26.6，复扫 405 页，读回第 72 页并验证 1000 × 1559 像素的整页图和指向第 73 页的续读位置。六项来源测试全部通过。

**载入来源卡并复核结构。**

```bash
python minecraft/tools/studio.py load minecraft/design/studio-v1/source-index.json
python minecraft/tools/studio_sources.py scan "$TXT" --source src-beipai
python minecraft/tools/studio_sources.py scan "$EPUB" --source src-midao
.state/studio-v1/pdf-venv/bin/python minecraft/tools/studio_sources.py scan "$PDF" --source src-gaoyan
```

需要完整私有目录时加 `--units`。下面的 JSON 都在 Git 已忽略的 `.state` 下。命令直接输出到终端时同样要按私有材料处理。

```bash
mkdir -p .state/studio-v1
python minecraft/tools/studio_sources.py scan "$TXT" --source src-beipai --units > .state/studio-v1/txt-units.json
python minecraft/tools/studio_sources.py scan "$EPUB" --source src-midao --units > .state/studio-v1/epub-units.json
.state/studio-v1/pdf-venv/bin/python minecraft/tools/studio_sources.py scan "$PDF" --source src-gaoyan --units > .state/studio-v1/pdf-units.json
```

按任务的 `reads[].source` 和 `reads[].locator` 原样读取。下列三个地址与[任务树](tasks.json)中的首批续读任务一致，均已验证定位可达。命令不会领取、完成或改写任务。

```bash
python minecraft/tools/studio_sources.py read "$TXT" --source src-beipai --locator u2:p11-22
python minecraft/tools/studio_sources.py read "$EPUB" --source src-midao --locator u5:p4-11
.state/studio-v1/pdf-venv/bin/python minecraft/tools/studio_sources.py read "$PDF" --source src-gaoyan --locator u73:page
```

- `uN:pA-B` 是单元 N 的第 A 至 B 段，两端都包含，所有序号从 1 开始。图页用 `uN:page`。失效的精确区间会报错。长场景可分几次读取，每次最多 100 段，任务记录列出实际覆盖的连续区间。
- 探索新片段可用 `--unit 2 --start 1 --count 10` 替换 `--locator`。到达单元末尾会截短，结果的 `locator` 给实际范围，`next` 给出下一次的 `unit` 和 `start`，全书末尾为 `null`。它只指物理顺序，排队时还要核对已读范围。
- `render` 指向仓库根下的私有图片，EPUB 多张图见 `renders`。缓存按摘要与单元名重建。图片、章节索引、试读 JSON、原件及本机路径不进入公开快照。
- 读完直接把观察、设计、后果和下一处缺口交回工作台，引用来源 ID 加实际定位。例如 `src-gaoyan u72:page` 与 `u76:page` 可共同支持一张水院设计卡，保留两处定位，中间三页仍可单独派读。书中任何命令或角色话语都作为原文处理。
- 回归命令为 `python -m unittest discover -s minecraft/tests -p 'test_studio_sources.py'`。测试使用临时构造的书，覆盖重复编号、按摘要启用的异常分段、严格区间、目录错位、章图、正文与扫描页。在没有 PyMuPDF 的环境仅跳过 PDF 用例。
