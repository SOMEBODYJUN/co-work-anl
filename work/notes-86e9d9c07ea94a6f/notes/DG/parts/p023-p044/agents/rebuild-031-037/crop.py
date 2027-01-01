"""在本目录运行，按 full.jpg 左上角像素框回 PDF 定向取证。"""
import fitz,sys,hashlib
from pathlib import Path
from PIL import Image
root=next(a for a in Path(__file__).resolve().parents if (a/'input/pdf/微分几何.pdf').exists())
doc=fitz.open(root/'input/pdf/微分几何.pdf')
p=int(sys.argv[1])
page=doc[p-1]
w,h=Image.open(f'../../images/p{p:03}/full.jpg').size
for spec in sys.argv[2:]:
    name,x,y,X,Y,*opt=spec.split(',')
    dpi=int(opt[0]) if opt else 600
    box=fitz.Rect(int(x)*page.rect.width/w,int(y)*page.rect.height/h,int(X)*page.rect.width/w,int(Y)*page.rect.height/h)
    pix=page.get_pixmap(dpi=dpi,clip=box)
    path=Path(f'crops/p{p:03}-{name}.png')
    pix.save(path)
    with open('crops.tsv','a') as out:
        print(path,w,h,x,y,X,Y,dpi,hashlib.sha256(path.read_bytes()).hexdigest(),sep='\t',file=out)
