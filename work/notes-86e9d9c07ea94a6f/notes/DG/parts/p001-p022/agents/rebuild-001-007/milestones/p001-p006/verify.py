from pathlib import Path
import fitz, json, hashlib, os, io
from PIL import Image
base=Path(__file__).resolve().parent
e=base.parents[1]/'evidence'
repo=base.parents[7]
pdf=repo/'input/pdf/微分几何.pdf'
def hashcheck(path,expected=None):
 h=hashlib.sha256(path.read_bytes()).hexdigest()
 if expected:assert h==expected
 print(h,'',str(path.relative_to(repo)))
 return h
h=hashcheck(pdf)
doc=fitz.open(pdf)
assert len(doc)==67
for n in range(1,9):
 path=e/f'p{n:04}-images.json'
 j=json.loads(path.read_text())
 hashcheck(path)
 assert j['source_pdf_sha256']==h and j['dpi']==300 and j['page']==n
 w=e/j['whole']['file']
 hashcheck(w,j['whole']['sha256'])
 im=Image.open(w).convert('RGB')
 assert im.tobytes()==doc[n-1].get_pixmap(dpi=300).samples
 if n<=7:
  for reg in j['regions']:
   f=e/reg['file']
   hashcheck(f,reg['sha256'])
   assert Image.open(f).convert('RGB').tobytes()==im.crop(reg.get('bbox_px',reg.get('box'))).tobytes()
