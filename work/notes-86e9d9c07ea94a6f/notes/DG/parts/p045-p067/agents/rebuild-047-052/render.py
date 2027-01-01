from pathlib import Path
import fitz, hashlib, json
ROOT=next(p for p in Path(__file__).resolve().parents if (p/'input/pdf/微分几何.pdf').exists())
SRC=ROOT/'input/pdf/微分几何.pdf'
EXPECT='a71faab951af74e549f1fbed9b83312ff4c8b8dcd5171b1d0d7ecb16f47fc9e1'
def sha(p):
 h=hashlib.sha256(); h.update(Path(p).read_bytes()); return h.hexdigest()
assert sha(SRC)==EXPECT
pdf=fitz.open(SRC); assert len(pdf)==67
base=Path(__file__).parent
pages=base/'pages'; regs=base/'regions'; ev=base/'evidence'
# six overlapping regions in page pixel coordinates at 220 dpi, 8% overlap.
records=[]
for n in range(46,54):
 pm=pdf[n-1].get_pixmap(dpi=220, colorspace=fitz.csRGB, alpha=False)
 page=fitz.Pixmap(pm)
 whole=pages/f'p{n:04d}-220.png'; page.save(str(whole))
 W,H=pm.width,pm.height
 # 3 rows x 2 cols, 8% overlap; all boxes clipped to page
 xs=[0, int(W/2-0.04*W), W]; ys=[0,int(H/3-0.04*H),int(2*H/3+0.04*H),H]
 for ri in range(3):
  for ci in range(2):
   x0=max(0,xs[ci]); x1=min(W,xs[ci+1] + (int(.08*W) if ci==0 else 0))
   y0=max(0,ys[ri]); y1=min(H,ys[ri+1] + (int(.08*H) if ri<2 else 0))
   clip=fitz.Rect(x0*72/220,y0*72/220,x1*72/220,y1*72/220)
   crop=pdf[n-1].get_pixmap(dpi=220,colorspace=fitz.csRGB,alpha=False,clip=clip)
   path=regs/f'p{n:04d}-r{ri+1}c{ci+1}-220.png'; crop.save(str(path))
   records.append({'page':n,'kind':'region','region':f'r{ri+1}c{ci+1}','path':str(path.relative_to(base)),'bbox_px_220':[x0,y0,x1,y1],'sha256':sha(path)})
 records.append({'page':n,'kind':'page','path':str(whole.relative_to(base)),'bbox_px_220':[0,0,W,H],'sha256':sha(whole)})
# Targeted 660 dpi crops for formulas and seams.
targets={
 46:[('seam-bottom',0,2150,1819,2573)],
 47:[('title',0,150,1600,520),('red-integral',40,500,1200,1100),('model',0,1050,1500,2573)],
 48:[('metric',0,80,1450,800),('param',0,700,1500,1650),('map',0,1450,1819,2573)],
 49:[('field',0,120,1819,850),('connection',0,800,1819,1450),('properties',0,1300,1500,2573)],
 50:[('covariant',0,800,1500,1500),('ode',0,1300,1819,2200),('curve',0,1900,1500,2573)],
 51:[('inner-product',0,450,1700,1150),('geodesic',0,1050,1700,1900),('figures',0,1750,1500,2573)],
 52:[('loop',0,100,1100,900),('definition',0,700,1500,1700),('connection',0,1450,1700,2573)],
 53:[('seam-top',0,0,1819,600)]}
for n, arr in targets.items():
 p=pdf[n-1]
 for label,x0,y0,x1,y1 in arr:
  # coordinates are in 220 dpi pixels, convert to PDF points for 660 render
  clip=fitz.Rect(x0*72/220,y0*72/220,x1*72/220,y1*72/220)
  pix=p.get_pixmap(dpi=660, colorspace=fitz.csRGB, alpha=False, clip=clip)
  path=ev/f'p{n:04d}-{label}-660.png'; pix.save(str(path))
  records.append({'page':n,'kind':'target','label':label,'path':str(path.relative_to(base)),'bbox_px_220':[x0,y0,x1,y1],'dpi':660,'sha256':sha(path)})
(base/'image-index.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
print('wrote',len(records),'images')
