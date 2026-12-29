# MDPH：三种期刊格式对照

作者：Jiangqijun Zhou
单位：**Yunnan University（云南大学）**
邮箱：**zhoujiangqijun@gmail.com**

本包按作者要求保留同一份论文内容，提供三种署名排版，便于比较字体、标题、页眉、数学环境及图表布局。没有补写院系、职称、邮编、ORCID、基金、收稿日期、稿号或 DOI。

| 版本 | 完整 PDF | 根目录主文件 | 页数 |
| --- | --- | --- | --- |
| MOR / Mathematics of Operations Research | `output/MDPH_MOR.pdf` | `main.tex` | 37 |
| SIAM Journal on Optimization | `output/MDPH_SIAM.pdf` | `main_SIAM.tex` | 34 |
| Mathematical Programming | `output/MDPH_MP.pdf` | `main_MP.tex` | 37 |

另附 `output/MDPH_Format_Comparison.pdf`：每版首页及同一核心引理所在页，共六页，顺序为 MOR、SIAM、MP。书签标明版本。

## Overleaf 与本地编译

将整个解压目录上传到 Overleaf，选择 **pdfLaTeX**。默认 `main.tex` 为 MOR；切换到上述另外两个根目录主文件即可查看 SIAM 和 MP。

每个版本也可独立使用：只上传 `MOR/`、`SIAM/` 或 `MP/` 文件夹内的全部文件，主文件选该目录中的 `main.tex`。各版正文已合并在单个可编辑主文件中，图形文件位于对应的 `figures/`。

本地使用常规 TeX Live / MiKTeX，在本包根目录执行：

```sh
python3 build.py
```

只编译某版可加 `--venue MOR`、`--venue SIAM` 或 `--venue MP`。每版自动运行三遍 pdfLaTeX。编译不需要网络、BibTeX、Python 第三方包或 shell-escape。正常的 LaTeX 宏包与字体需要由 TeX 发行版提供：AMS、mathtools、bm、booktabs、tabularx、enumitem、adjustbox、microtype、hyperref、newtx、TeX Gyre、Latin Modern；SIAM 另使用 ntheorem、algorithm 和 cleveref，MOR 使用 natbib。Overleaf 的完整 TeX Live 环境包含这些标准依赖。

## 保留内容的处理

三版共用 `content/abstract.tex`、`content/body.tex` 中的底稿。9 处较长展示公式改为分行，2 处较长行内公式移为展示公式，3 张表仅在超过版心时等比例缩放。各版用原生定理、证明、附录和文献机制，并保留全部 54 个式号、26 条文献和 130 个原有交叉引用标签的编号。3 幅重绘图的 PDF 文件逐字节相同。

`verify.py` 将这些有明确记录的排版操作逆回，再与底稿逐字节比较；另核对数学 token、原有编号、图形哈希、PDF 中的作者信息、字体嵌入及编译日志。运行核验需要 PyMuPDF：

```sh
python3 -m pip install PyMuPDF
python3 build.py
python3 verify.py
```

直接修改某一版本时，编辑该版本的 `main.tex` 即可。若要三版一起更新，则编辑共同正文及 `layouts/`，运行 `python3 generate.py` 后再编译；重新生成会覆盖三版的主文件。修改稿件后，原有“与底稿一致”的核验结果不再自动适用。

## 模板与署名比较稿的范围

- **SIAM**：官方标准类 `siamart251216.cls`，版本 1.4.8（2025-12-16）。完整官方原始发布包随附于 `SIAM/siam-official.zip`，类文件未修改。按作者要求用带机构及邮箱的作者脚注，无审稿行号。
- **MOR**：从官方作者门户取得 2026-02-26 模板包，使用原始 `informs4.cls`、MOR 选项及 11 pt 的 1.5 倍行距设置。作为作者署名比较稿，去掉编辑填写的示例卷期、稿号、红色模板说明栏和“已投稿”措辞；正文仍使用期刊类定义的层级、字体、页眉、图表与数学样式。完整未修改模板包位于 `MOR/official_template.zip`。
- **MP**：使用 Springer 官方 SVJour3 单栏 `smallextended` 样式，原始类文件与选项文件未修改，正文和数学采用 Times 系列字体；清除编辑用的空稿号框，保留类的版心和标题间距。原始官方包位于 `MP/official_template.zip`。本次获取 MP 当前指南页面时服务器返回 HTTP 503，因此没有据此认证其 2026 年全部投稿细则。

这是保留全文的**署名版式比较包**。MOR 当前送审规则要求匿名，且对摘要长度另有限制；SIAM 的页数限制也不是仅换模板就能满足。本次没有删改摘要、删去定理或压缩正文来满足投稿篇幅。选定期刊后可在该版基础上单独制作送审稿。

核验、编译和模板来源记录在 `review/`。这些记录确认本次排版及转录保留，不重新认证原文数学结论或实验有效性。
