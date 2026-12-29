#!/usr/bin/env python3
"""Bundle all three editable formats, compiled PDFs and official template kits."""
from pathlib import Path
import hashlib,zipfile
BASE=Path(__file__).resolve().parent
files=[BASE/name for name in ['README.md','main.tex','main_SIAM.tex','main_MP.tex','generate.py','build.py','verify.py','compare.py','package.py']]
for folder in ['content','layouts']:
    files += [p for p in (BASE/folder).iterdir() if p.is_file() and p.suffix in {'.tex','.json'}]
for venue in ['SIAM','MOR','MP']:
    files += [p for p in (BASE/venue).iterdir() if p.is_file() and (p.suffix in {'.tex','.cls','.clo','.bst','.sty','.zip'} or p.name in {'informs_Logo.pdf','MDPH_'+venue+'.log'})]
    files += list((BASE/venue/'figures').glob('*.pdf'))
files += list((BASE/'output').glob('*.pdf'))
files += [p for p in (BASE/'review').iterdir() if p.is_file() and p.suffix in {'.md','.json','.txt'}]
files=sorted(set(files),key=lambda p:p.relative_to(BASE).as_posix())
checks=''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(BASE).as_posix()+'\n' for p in files)
(BASE/'SHA256SUMS.txt').write_text(checks)
files.append(BASE/'SHA256SUMS.txt')
archive=BASE/'MDPH_Journal_Formats.zip'
with zipfile.ZipFile(archive,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=9) as z:
    for p in files:
        info=zipfile.ZipInfo('MDPH_Journal_Formats/'+p.relative_to(BASE).as_posix(),date_time=(2026,12,29,0,0,0));info.compress_type=zipfile.ZIP_DEFLATED;info.external_attr=0o100644<<16
        z.writestr(info,p.read_bytes(),compresslevel=9)
print(f'{archive.name}: {len(files)} members; {archive.stat().st_size:,} bytes')
