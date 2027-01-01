from pathlib import Path
import sys, json, hashlib
import fitz
from PIL import Image
root=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').exists() and (p/'input/pdf/微分几何.pdf').exists())
sys.path.insert(0,str(root/'.agents/skills/math-notes-evidence-audit/scripts'))
from prepare_pdf import region_boxes,sha256_file
pdf=root/'input/pdf/微分几何.pdf'
doc=fitz.open(pdf)
assert len(doc)==67 and sha256_file(pdf)=='a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1'
def write(obj,name):
    Path(name).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def render():
    Path('cache').mkdir(exist_ok=True)
    m={'pdf':'input/pdf/微分几何.pdf','sha256':sha256_file(pdf),'total':len(doc),'dpi':220,'overlap':0.08,'pymupdf':fitz.VersionBind,'pages':{}}
    for n in range(52,62):
        page=doc[n-1]
        pix=page.get_pixmap(dpi=220,colorspace=fitz.csRGB,alpha=False)
        full=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        images=m['pages'][str(n)]={}
        def save(i,b,im):
            file=Path('cache')/(i+'.png')
            im.save(file)
            images[i]={'path':str(file),'bbox_px':b,'sha256':sha256_file(file)}
        save(f'p{n:04d}',[0,0,*full.size],full)
        if n not in [52,61]:
            for r,c,b in region_boxes(*full.size,0.08):
                save(f'p{n:04d}-r{r}c{c}',b,full.crop(b))
        write(m,'image-index.json')
def crop(n,t,b,dpi=660):
    out=Path('detail-index.json')
    idx=json.loads(out.read_text()) if out.exists() else {}
    page=doc[n-1]
    path=Path('cache')/f'p{n:04d}-{t}-{dpi}.png'
    pix=page.get_pixmap(clip=fitz.Rect(*[k*72/220 for k in b]),dpi=dpi,colorspace=fitz.csRGB,alpha=False)
    pix.save(path)
    idx[path.stem]={'page':n,'bbox_at_220dpi':b,'dpi':dpi,'path':str(path),'sha256':sha256_file(path)}
    write(idx,'detail-index.json')
if __name__=='__main__':
    if len(sys.argv)==1:render()
    elif sys.argv[1]=='details':
        for v in json.loads(Path('detail-index.json').read_text()).values():crop(v['page'],Path(v['path']).stem[6:].rsplit('-',1)[0],v['bbox_at_220dpi'],v['dpi'])
    else:crop(int(sys.argv[1]),sys.argv[2],list(map(int,sys.argv[3:7])),int(sys.argv[7]))
