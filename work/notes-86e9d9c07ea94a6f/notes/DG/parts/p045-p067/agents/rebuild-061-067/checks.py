"""Run with python3 -B checks.py from this work proposal. Local consistency checks only."""
import hashlib, json, re
from pathlib import Path
from fractions import Fraction as F
import fitz, jsonschema
from PIL import Image
base=Path(__file__).resolve().parent
root=next(r for r in base.parents if (r/'AGENTS.md').is_file() and (r/'input/pdf/微分几何.pdf').is_file())
def sha(b):return hashlib.sha256(b).hexdigest()
def data(name):return json.loads((base/name).read_text())
ev=base/'evidence'
inv=data('evidence/inventory.json')
pdf=root/inv['source']
assert sha(pdf.read_bytes())==inv['sha256']==data('provenance.json')['source_sha256']
records=inv['images']+[json.loads(l) for l in (ev/'closeups.jsonl').read_text().splitlines()]
assert len(records)==len(set(x['path'] for x in records))==len(list(ev.glob('*.png')))
for x in records:
 assert sha((ev/x['path']).read_bytes())==x['sha256'],x['path']
print('original, 1 adjacent full page, 7 full, 42 regions,',len(records)-50,'closeups match hashes')
d=fitz.open(pdf);p=d[66];draw=p.get_drawings()
assert len(d)==67 and len(draw)==1 and draw[0]['rect']==p.rect and draw[0]['fill']==(1.,1.,1.)
assert p.first_annot is None and not p.get_images() and not p.get_text()
for path in ev.glob('p0067*.png'):
 assert Image.open(path).getextrema()==((255,255),)*3
print('p67 blank, PDF only white fill', p.rect, 'full/regions/two additional crops white')
schema=json.loads((root/'.agents/skills/math-notes-evidence-audit/scripts/schema/ledger.schema.json').read_text())
components={**data('source-map.json'),**data('page-region-checks.json')}
for name,rows in components.items():
 jsonschema.validate(rows,schema['properties'][name])
 assert len({r['id'] for r in rows})==len(rows)
 print('local component',name,len(rows))
targets={r['id']:r for r in components['target_units']}
sources={r['id']:r for r in components['source_units']}
assert len(components['region_checks'])==42 and len(components['page_checks'])==7
for r in components['region_checks']:
 pix=Image.open(ev/(r['region_id']+'.png'))
 assert (r['assessment']=='blank')==(pix.getextrema()==((255,255),)*3), r['region_id']
 assert set(r['source_unit_ids'])=={k for k,s in sources.items() if r['region_id'] in s['region_ids']}
for s in sources.values():
 for k in s['study_target_ids']+s['transcription_target_ids']:assert s['id'] in targets[k]['source_ids']
for doc,typ in [('source-transcript.md','transcription'),('study-notes.md','study')]:
 text=(base/doc).read_text();lines=text.splitlines()
 cov=set()
 for t in targets.values():
  if t['artifact_id']!='dg-c61-'+typ:continue
  a,b=t['start_line']-1,t['end_line']
  assert sha('\n'.join(lines[a:b]).encode())==t['text_sha256']
  for s in t['source_ids']:assert t['id'] in sources[s][typ+'_target_ids']
  for i in range(a,b):
   assert i not in cov
   cov.add(i)
   if t['origin']=='supplement' and i>a:assert lines[i].startswith('>')
 assert all(not l.strip() or i in cov for i,l in enumerate(lines))
 for name in re.findall(r'!\[[^\]]*\]\(([^)]+)\)',text):assert (base/name).is_file()
 heads={re.sub(r'[^\w -]','',h.lower()).replace(' ','-') for h in re.findall('^## (.+)$',text,re.M)}
 assert all(x in heads for x in re.findall(r'\]\(#([^)]+)\)',text))
 assert text.count('$$')%2==0 and all(l.replace('$$','').count('$')%2==0 for l in lines)
 for seg in re.findall(r'\$\$(.*?)\$\$|\$([^$\n]+)\$',text,re.S):
  block=''.join(seg)
  assert block.count('{')==block.count('}') and block.count('\\begin')==block.count('\\end'),block
 print(doc,len(lines),'lines, mapped with matching reverse ids, hashes, image references, headings and math delimiters')
print('open glyphs:',*[k for k,s in sources.items() if s['status']=='unresolved'])
a=F(2,3)
assert 2-a+a+a==F(8,3) and 2-3*a==0 and 3*(1-a)-1==0
print('equilateral in units of pi: ungrouped',2-a+a+a,'grouped',2-3*a, 'angle excess',3*(1-a)-1)
for theta in [F(1,4),F(1,3),F(1,2)]:
 excess=3*theta-1
 assert 2-3*(1-theta)==excess and (1+excess)/3==theta
 print('in units of pi, each angle',theta,'excess',excess)
for g,V,E,N in [(0,4,6,4),(1,1,3,2)]:
 chi=V-E+N
 assert 3*N==2*E and 2*V-N==2*chi and g==1-F(chi,2)
 print('counts',V,E,N,'chi',chi,'genus',g)
for g in [0,1,2,3]:
 total=4*(1-g)
 assert total==2*(2-2*g) and 1-F(total,4)==g
 if g>=2:assert -total==4*(g-1)>0
 print('genus',g,'total curvature in units of pi',total)
for boundary in [F(-2,3),F(0),F(5,4)]:
 assert (2-boundary)+(2+boundary)==4
print('opposite seam orientations give 4 pi for both disks')
