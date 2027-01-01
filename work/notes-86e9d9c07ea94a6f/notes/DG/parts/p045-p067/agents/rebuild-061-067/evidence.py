"""Run from the repository root. The main manifest and its source PDF stay with the coordinator."""
from pathlib import Path
import fitz,sys,json
from PIL import Image
sys.path.insert(0,'.agents/skills/math-notes-evidence-audit/scripts')
from prepare_pdf import region_boxes,sha256_file
out=Path(__file__).parent/'evidence'
pdf=Path('input/pdf/微分几何.pdf')
d=fitz.open(pdf)
assert len(d)==67 and sha256_file(pdf)=='a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1'
if len(sys.argv)>1:
    p,tag,dpi=sys.argv[1:4]; x,y,X,Y=map(int,sys.argv[4:])
    path=out/f'p00{p}-{tag}.png'
    d[int(p)-1].get_pixmap(dpi=int(dpi),clip=fitz.Rect(x,y,X,Y)).save(path)
    with (out/'closeups.jsonl').open('a') as f:
        print(json.dumps(dict(path=path.name,sha256=sha256_file(path),page=int(p),bbox_pt=[x,y,X,Y],dpi=int(dpi))), file=f)
    sys.exit()
records=[]
for p in range(60,68):
    page=d[p-1]
    im=page.get_pixmap(dpi=220)
    full=Image.frombytes('RGB',(im.width,im.height),im.samples)
    for tag,box in [('',[0,0,*full.size])]+[(f'-r{r}c{c}',b) for r,c,b in region_boxes(*full.size,.08) if p>60]:
        path=out/f'p{p:04d}{tag}.png'
        full.crop(box).save(path)
        records.append(dict(path=path.name,page=p,bbox_px=box,sha256=sha256_file(path)))
(out/'inventory.json').write_text(json.dumps(dict(source=str(pdf),sha256=sha256_file(pdf),dpi=220,version=fitz.VersionBind,overlap=.08,images=records),indent=2)+'\n')
