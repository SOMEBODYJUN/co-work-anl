"""Run inside the modified Texo checkout after static Nuxt generation."""
from pathlib import Path
import shutil

out = Path('.output')
site = out / 'public'
if not (site / 'index.html').is_file():
    raise SystemExit('Run pnpm exec nuxt generate first')
for folder in ('models', '../pdfjs-dist', '../playwright-core'):
    src = Path(folder)
    if folder.endswith('playwright-core'):
        shutil.copytree(src, out / src.name, dirs_exist_ok=True)
    elif folder.endswith('pdfjs-dist'):
        dst = site / 'pdfjs'
        (dst / 'build').mkdir(parents=True, exist_ok=True)
        for sub in ('cmaps', 'standard_fonts', 'wasm', 'iccs'):
            shutil.copytree(src / sub, dst / sub, dirs_exist_ok=True)
        for sub in ('LICENSE', 'package.json', 'build/pdf.min.mjs', 'build/pdf.worker.min.mjs'):
            shutil.copy2(src / sub, dst / sub)
    else:
        shutil.copytree(src, site / 'models', dirs_exist_ok=True)
(site / 'ort').mkdir(exist_ok=True)
for f in Path('node_modules/@huggingface/transformers/dist').glob('*threaded.jsep.*'):
    shutil.copy2(f, site / 'ort' / f.name)
