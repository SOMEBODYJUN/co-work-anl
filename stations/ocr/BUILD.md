# 构建 Texo 本地版

普通安装使用已构建好的 `learning-texo-4cff3bcf.zip`。入口直接提供 `public/source.zip` 的源码下载，里面有改动后的原始工程、原版模型、锁文件、许可证、补丁、第三方声明和装配脚本。模型资产只在源码包中存一份，`entry.py` 解包时核对每项 SHA-256 并展开到服务目录。静态页面、Playwright Core 和 ONNX 推理所需资源均随包提供。

## 从指定提交重建

使用 Node 24.24.0、pnpm 10.18.0 和 Python 3.12。`nuxt.config.ts` 用 `git rev-parse HEAD` 记录来源，所以请在有 Git 提交信息的工作树内生成。下列步骤从空的构建目录开始，`$station` 是本目录的绝对路径。构建需要网络，装配成品和本地推理无需 npm、pnpm 和外网。

```bash
git clone https://github.com/alephpi/Texo-web.git
cd Texo-web
git checkout --detach 4cff3bcff82846b31d7c1207d883e1b29d2b7db0
git apply "$station/texo-local.patch"
pnpm install --ignore-scripts --frozen-lockfile
NUXT_TELEMETRY_DISABLED=1 pnpm exec nuxt generate
```

按 [learning.json](../../delivery/learning.json) 中 `ocr.dependencies` 的两个官方 npm 来源取 `pdfjs-dist@6.5.438` 和 `playwright-core@1.66.1`。核对各自的 `publisherDigest`，分别去掉 tar 包的 `package/` 前缀并解压至 `Texo-web` 同级的 `pdfjs-dist` 与 `playwright-core`。核对 `ocr.models` 所有模型和配置的摘要。源码包已有改动，选择直接使用源码包时跳过 `git apply`，解包于对应提交的检出目录并保留 `.git`。

```bash
python3.12 "$station/assemble.py"
python3.12 -I "$station/texo.py" --dir .output
```

`assemble.py` 拷贝 PDF.js 主程序、worker、标准字体、CMaps、WASM、颜色配置和许可证，拷贝 Transformers.js 的本地 JSEP 组件、上游模型和 Playwright Core。应用以单线程 CPU 运行，`/ort/` 和 `/models/` 都指向同一回环地址。开发时把随附的 `source.zip` 放入 `.output/public` 以测试下载。重新发行时，必须把自己的改动、相应源码、上游的锁文件与许可证、六个模型相关文件、第三方声明、`assemble.py` 和修改说明纳入新的 `source.zip`。该版以 AGPL-3.0 提供。

打包范围为 `.output/playwright-core` 及 `.output/public`，不重复打包已存在于源码 ZIP 的 `public/models` 和 `_nuxt` 中由独立 `/ort/` 接管的同版 WASM 副本。重新生成清单及长度、SHA-256，首次用户装配时从源码 ZIP 恢复模型。页面会记录真实构建时间，不能拿另一次构建的整包摘要校验本次二进制。

## 验证

1. 先取 `examples` 下的三张 PNG 拖入原版识别界面，查看 KaTeX 预览，逐次点击复制和保存，逐字符比对编辑框、剪贴板和下载的文件，保留 LaTeX 内的 `~`。参考表达式在 `examples.tex`，实测 PNG 与 PDF 用 KaTeX 0.16.33 在 Chromium 中排版。
2. 用 PDF 选页打开 `examples.pdf`，跳至第 2 页，拖框选中矩阵，核对括号与两行两列。分式、矩阵和积分的预期结果及证据见[学习手册](../../docs/handbook/learning.md)。
3. 在 Windows 以 `texo.py --dir .output --node 完整的node.exe路径 examples/examples.pdf --page 3` 运行同一程序。命令行通过随包 Playwright Core 调用 Edge，不再下载浏览器。Linux 构建机通过 `CHROMIUM` 提供兼容的 Chromium 可执行程序绝对路径。
4. 断开外部网络后重试，检查回环请求依次读到 ONNX、WASM 与 PDF worker，并验证 `/source.zip` 仍能下载。另测 `--ready-file` 交接与复用同一 URL 的行为。

`document_ai.py` 为独立的 Google Cloud 备选入口，默认仅预览，未嵌入浏览器或本地模型流程。它只在提供 `--send` 与明确项目、地区、处理器、已授权的 Google Cloud CLI 时才发送整个文件。
