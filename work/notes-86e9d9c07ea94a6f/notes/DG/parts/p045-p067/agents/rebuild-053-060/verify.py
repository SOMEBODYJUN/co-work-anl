"""本段作者自检。在本文件的目录中运行。提交版的 cache 可用 render.py 重建。"""
from pathlib import Path
from hashlib import sha256
import json, re
from PIL import Image, ImageDraw, ImageOps
from itertools import product
from collections import Counter
import sympy as s
from render import pdf
def sha(b):return sha256(b).hexdigest()
def check(p,h):
    assert sha(Path(p).read_bytes())==h,p
def read(p):return json.loads(Path(p).read_text())
m=read('source-map.json')
pages=read('image-index.json')
d=read('detail-index.json')
check(pdf,m["source_sha256"])
assert pages["sha256"]==m["source_sha256"]
assert not m['old_units'] and m['prior_markdown']=='not_provided'
src={v['id']:v for v in m['source_units']}
dst={v['id']:v for v in m['target_units']}
assert len(src)==len(m['source_units']) and len(dst)==len(m['target_units'])
for n in range(52,62):
    p=f'p{n:04d}'
    imgs=pages['pages'][str(n)]
    for v in imgs.values():check(v['path'],v['sha256'])
    if n in [52,61]:continue
    assert set(imgs)=={p}|{p+f'-r{a}c{b}' for a in range(1,4) for b in range(1,3)}
    full=ImageOps.invert(Image.open(imgs[p]['path']).convert('L'))
    mask=ImageDraw.Draw(full)
    us=[u for u in src.values() if u['page_id']==p]
    for u in us:
        x,y,X,Y=u['bbox_px']
        assert 0<=x<X<=full.width and 0<=y<Y<=full.height
        mask.rectangle((x,y,X-1,Y-1),fill=0)
        assert u['regions']
        assert set(u['regions'])=={k for k,b in imgs.items() if k!=p and b['bbox_px'][0]<X and b['bbox_px'][1]<Y and b['bbox_px'][2]>x and b['bbox_px'][3]>y}
        for a in u['evidence_ids']:
            kind,k=a.split(':')
            assert (kind=='detail' and k in d) or (kind=='image' and k in imgs)
        for k in ['transcription','study']:
            assert u[k+'_ids'] and all(u['id'] in dst[t]['source_ids'] for t in u[k+'_ids'])
    # Only a pixel sanity check. Cannot detect mistaken character assignments.
    residual=sum(full.histogram()[3:])
    assert not residual,(p,residual)
    print(p,'6 regions,',len(us),'source units,',sum(v['page']==n for v in d.values()),'detail crops, outside-box ink (gray < 253) =',residual)
for k,v in d.items():
    check(v['path'],v['sha256'])
    check('evidence/'+k+'.png',v['sha256'])
    assert any('detail:'+k in u['evidence_ids'] for u in src.values()),k
for f in m['figures']:check(f['path'],f['sha256'])
for token in ['整页','r1c1','r1c2','r2c1','r2c2','r3c1','r3c2']:
    assert Path("observations.md").read_text().count('**'+token+'**')==8
for k in ['transcription','study']:
    check(m[k]['path'],m[k]['sha256'])
    body=Path(m[k]['path']).read_text()
    lines=body.splitlines()
    assert body.count('color:red')==1
    assert len(re.findall(r'(?m)^(?:> )?\$\$$',body))%2==0
    assert set(re.findall(r'!\[.+?\]\((figures/[^)]+)\)',body))=={f['path'] for f in m['figures']}
    assert body.count('{')==body.count('}')
    seen=set()
    for t in dst.values():
        if t['artifact_id']!=k:continue
        a,b=t['start_line']-1,t['end_line']
        assert not set(range(a,b))&seen
        seen.update(range(a,b))
        txt='\n'.join(lines[a:b])
        assert sha(txt.encode())==t['text_sha256'],t['id']
        assert txt.count('$')%2==0 and txt.count('$$')%2==0
        if t['origin']=='supplement':
            assert txt.startswith('> [!info]') and all(q.startswith('>') for q in txt.splitlines())
        for sid in t['source_ids']:
            assert t['id'] in src[sid][k+'_ids']
            if k=='transcription':assert src[sid]['text']==txt
    assert all(not l.strip() or i in seen for i,l in enumerate(lines))
    print(k,len(lines),'lines, SHA256',m[k]['sha256'])
print(len(d),'detail hashes,',len(m['figures']),'figures,',len(src),'source IDs,',len(dst),'target IDs',dict(Counter(t['origin'] for t in dst.values())))
print('P53 Y(x1,x2)=(x2,x1), p=(3,7), X=(1,0) / P55 X=∂x, Y=x∂y; p=(3,7)')
for t in [-2,-1,1,2]:
    q=s.Matrix([7,3+t])
    p=s.Matrix([7,3])
    v=(q-p)/t
    assert list(v)==[0,1] and p+t*v==q
    x,y=3,7
    a,b=(x-(x+t))/t,((x+t)-x)/t
    assert (a,b)==(-1,1) and x+t+t*a==x and x+t*b==x+t
    z=(x+t,y)
    z=(z[0],z[1]+z[0]*t)
    z=(z[0]-t,z[1])
    z=(z[0],z[1]-z[0]*t)
    assert z==(x,y+t*t) and z[1]-t*t==y
    print('t=',t,'direction=',list(v),'two Lie quotients=',(a,b),'X,Y,-X,-Y endpoint=',z)
x,y=s.symbols('x y',real=True)
q=(x,y)
V=s.Matrix
a,b,c=V([1,0]),V([0,x]),V([y,0])
der=lambda v,w:w.jacobian(q)*v
br=lambda v,w:der(v,w)-der(w,v)
assert der(a,der(b,c))==a and der(b,der(a,c))==s.zeros(2,1) and der(br(a,b),c)==a
print('P59 flat example X=∂x,Y=x∂y,Z=y∂x: three terms (1,0), (0,0), (1,0) -> zero')
I=range(2)
# g=dx²+e^(2x)dy². G[k,j,i] uses direction last.
g=s.diag(1,s.exp(2*x))
gi=g.inv()
G={(k,j,i):s.simplify(sum(gi[k,l]*(g[j,l].diff(q[i])+g[i,l].diff(q[j])-g[i,j].diff(q[l]))/2 for l in I)) for k,j,i in product(I,repeat=3)}
for i,j,k in product(I,repeat=3):
    assert G[k,j,i]==G[k,i,j]
    assert s.simplify(g[j,k].diff(q[i])-sum(g[l,k]*G[l,j,i]+g[j,l]*G[l,k,i] for l in I))==0
def nabla(v,w):
    return der(v,w)+V([sum(v[i]*w[j]*G[k,j,i] for i,j in product(I,repeat=2)) for k in I])
R=lambda v,w,z:nabla(v,nabla(w,z))-nabla(w,nabla(v,z))-nabla(br(v,w),z)
def coeff(k,d,i,j):
    return G[k,d,j].diff(q[i])-G[k,d,i].diff(q[j])+sum(G[l,d,j]*G[k,l,i]-G[l,d,i]*G[k,l,j] for l in I)
E=[s.eye(2).col(i) for i in I]
for i,j,h in product(I,repeat=3):
    z=R(E[i],E[j],E[h])
    for k in I:
        assert s.simplify(z[k]-coeff(k,h,i,j))==0
        assert s.simplify(z[k]+coeff(k,h,j,i))==0
K=s.simplify((g*R(*E,E[1]))[0]/g.det())
assert K==-1
v,w,z=V([x,1]),V([1,x*y]),V([x+y,y])
f=x**2+y
A=R(v,w,z)
for U in (R(f*v,w,z),R(v,f*w,z),R(v,w,f*z)):
    assert s.simplify(U-f*A)==s.zeros(2,1)
print('P57–60 g=diag(1,exp(2x)), G[k,j,i] nonzero', {p:t for p,t in G.items() if t})
print('torsion=0, Dg=0, all 16 curvature components match operator and antisymmetry, K=',K)
print('trilinearity example v=(x,1), w=(1,xy), z=(x+y,y), f=x²+y: three residuals zero')
print('Local checks only. No independent review or full-source audit asserted.')
