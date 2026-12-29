# MDPH：完整 TeX 恢复包

依据作者提供的 37 页 PDF 恢复全部可见文字、公式、表格、图注和 26 条参考文献。默认版本使用重绘插图，同时保留原图版本和原始 PDF。恢复针对排印内容；PDF 不能还原原作者未显示的源码注释、宏名或源码换行。

## 直接查看

- `output/metric_distance_profile.pdf`：重绘插图版，37 页。
- `output/metric_distance_profile_original_figures.pdf`：原图恢复版，37 页。
- `reference/original.pdf`：作者提供的原始文件，未改动。

三幅图已由 gpt-6.3-astra / ultra 席位按科研出版图规范重绘，采用统一字体、配色、线型和图例。图 1 保留原矢量几何，图 2 使用原实验逐次数据，图 3 的全部图像像素和色标保持不变。原图和可编辑重绘脚本均在 `source/figures/`。

## 编译

完整上传解压后的项目目录到 Overleaf，主文件选 `main.tex`，编译器选 **pdfLaTeX**。恢复原图时主文件选 `main_original_figures.tex`。无需下载字体、运行 Python、启用 shell-escape、调用 BibTeX 或访问网络。

本地使用常规 TeX Live / MiKTeX 安装，需有以下标准包：`lmodern`、`geometry`、`amsmath`、`amssymb`、`amsthm`、`mathtools`、`bm`、`booktabs`、`tabularx`、`array`、`enumitem`、`graphicx`、`xcolor`、`hyperref`。

从项目根目录运行：

```sh
python3 build.py
```

脚本调用 `pdflatex`，每版连续编译三遍，检查编译错误、未定义引用和越界行，更新 `output/` 下的 PDF 和构建记录。只需一版时使用 `--edition redesigned` 或 `--edition original`。也可直接对上述根目录入口运行 pdfLaTeX 三遍。

本包已在 pdfTeX 1.40.26 / TeX Live 2025 环境实际编译。正文、公式、图注、表格和文献所提取的 **76,466 个有序字符记录**与原 PDF 严格一致；字体、字号和所属页一致。此字符比较不包括插图内部及页脚页码，插图另有数据和像素检查。第 9、32 页图注附近最大纵差分别为 0.007、0.002 PDF 点，其余按 0.0001 点核对未见差异。第 19 页保留两处与原稿一致的宽字距提示（Underfull hbox），无越界行（Overfull）或未定义引用。

## 修改与复现

- `source/metric_distance_profile.tex`：导言区、宏、标题和正文入口。
- `source/sections/front_body.tex`：标题、摘要、第 1–3 节。
- `source/sections/back_body.tex`：第 4 节及附录 A，按原顺序载入后续部分。
- `source/sections/imaging.tex`：第 5–6 节、表 1–3、图 2–3。
- `source/sections/bibliography.tex`：原有 26 条参考文献；使用内置文献环境。
- `source/figures/draw.py`：从随附数据重绘全部三图；成品矢量 PDF 已包含，正常编译不必运行。
- `source/figures/check.py`：核对几何、轨迹、原图像素、尺寸和字体。
- `verify_pdf.py`：将两版 PDF 与原稿逐字符比较；默认严格模式，不忽略折行连字符。

仅重绘和核验需要 Python 第三方包：

```sh
python3 -m pip install -r requirements-figures.txt
python3 source/figures/draw.py
python3 source/figures/check.py
python3 build.py
python3 verify_pdf.py --output review/pdf_verification.json
```

重绘使用包内数据离线完成。`recover_assets.py` 是从完整 Git 仓库重新提取素材的辅助工具，不是本包编译或绘图所需步骤。修改正文或图后，旧核验报告将不再代表新输出，应重新运行对应检查。

## 核验记录

`review/` 包含两部分转录复核、图形来源与重绘方法、严格字符核验 JSON、图形核验结果及解压编译记录。`output/build_manifest.json` 记录两份成稿的哈希与构建结果。`SHA256SUMS.txt` 记录包内文件哈希。本次工作复原和美化作者原稿，没有改写其数学结论、实验数字或文献内容。
