"""Recreate the images as used for this REBUILD. Run in this directory."""
from pathlib import Path
import sys,json,fitz,hashlib
from PIL import Image
root=next(p for p in Path(__file__).resolve().parents if (p/'input/pdf/微分几何.pdf').exists())
sys.path.insert(0,str(root/'.agents/skills/math-notes-evidence-audit/scripts'))
from prepare_pdf import region_boxes,sha256_file
src=root/'input/pdf/微分几何.pdf'
assert sha256_file(src)=='a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1'
f=fitz.open(src)
assert len(f)==67
Path('.images').mkdir(exist_ok=True)
Path('details').mkdir(exist_ok=True)
def save(img,path,bbox,dpi):
    img.save(path)
    return dict(path=path,sha256=sha256_file(Path(path)),bbox_px_220=bbox,dpi=dpi)
def whole(n):
    pm=f[n-1].get_pixmap(dpi=220,colorspace=fitz.csRGB,alpha=False)
    img=Image.frombytes('RGB',(pm.width,pm.height),pm.samples)
    b=[0,0,img.width,img.height]
    result={'page':n,'page_id':f'p{n:04d}','pymupdf':fitz.VersionBind,'render':save(img,f'.images/p{n}.png',b,220),'regions':[]}
    for i,j,box in region_boxes(img.width,img.height,.08):
        result['regions'].append(save(img.crop(box),f'.images/p{n}-r{i}c{j}.png',box,220))
    print(n,b)
    return result
def part(n,x,y,u,v,dpi=660):
    bbox=[x,y,u,v]
    pm=f[n-1].get_pixmap(dpi=dpi,colorspace=fitz.csRGB,alpha=False,clip=fitz.Rect(*(k*72/220 for k in bbox)))
    img=Image.frombytes('RGB',(pm.width,pm.height),pm.samples)
    path=f'details/{n}_{x}_{y}_{u}_{v}_{dpi}.png'
    r=save(img,path,bbox,dpi)
    print(path)
    return r
if __name__=='__main__':
    if len(sys.argv)>1:
        for a in sys.argv[1:]:
            part(*map(int,a.split(',')))
        Path('details.json').write_text(json.dumps([dict(path=str(q),sha256=sha256_file(q),page=int(q.stem.split('_')[0]),bbox_px_220=list(map(int,q.stem.split('_')[1:5])),dpi=int(q.stem.split('_')[-1])) for q in sorted(Path('details').glob('*.png'))],ensure_ascii=False,indent=1)+'\n')
    else:
        Path('images.json').write_text(json.dumps([whole(n) for n in range(44,54)],ensure_ascii=False,indent=1)+'\n')
