from pathlib import Path
import csv
import hashlib
import io

ROOT=Path(__file__).resolve().parents[2]
p=ROOT/'FILE_MANIFEST.csv'
with p.open(encoding='utf-8-sig',newline='') as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=[r for r in reader if not r['path'].startswith('复习资料/')]
for row in rows:
    if row['path']=='.gitattributes':
        attributes=ROOT/'.gitattributes'
        row.update(bytes=str(attributes.stat().st_size),
            sha256=hashlib.sha256(attributes.read_bytes()).hexdigest(),
            source_version='2026-12-31 追加用户上传原题的空白保留范围',
            purpose='仅冻结原文副本豁免空白检查；编写文件保持常规检查')
for f in sorted((ROOT/'复习资料').rglob('*')):
    if not f.is_file() or '__pycache__' in f.parts:
        continue
    rows.append(dict(path=f.relative_to(ROOT).as_posix(),bytes=str(f.stat().st_size),
        sha256=hashlib.sha256(f.read_bytes()).hexdigest(),
        source_version='2026-12-31 用户上传题源与逐题清洗派生；原件保留',
        disposition='用户本轮明确授权同分支提交推送',
        purpose='数分高代全量题面、方法比较、独立复核与直接圈题阅读'))
with p.open('w',encoding='utf-8-sig',newline='') as f:
    writer=csv.DictWriter(f,fieldnames=fields,lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
print('manifest_updated',sum(r['path'].startswith('复习资料/') for r in rows))
