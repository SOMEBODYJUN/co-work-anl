import sys,fitz,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parents[8]
doc=fitz.open(root/'input/pdf/微分几何.pdf')
for spec in sys.argv[1:]:
 page,name,dpi,x0,y0,x1,y1=spec.split(',')
 page=int(page);dpi=int(dpi)
 box=list(map(int,[x0,y0,x1,y1]))
 out=Path(f'f{page}-{name}.png')
 assert not out.exists()
 clip=fitz.Rect([i*72/300 for i in box])
 doc[page-1].get_pixmap(dpi=dpi,clip=clip).save(str(out))
 with Path('crops.jsonl').open('a') as f:
  print(json.dumps(dict(file=out.name,page=page,dpi=dpi,bbox_300dpi=box,sha256=hashlib.sha256(out.read_bytes()).hexdigest())),file=f)
