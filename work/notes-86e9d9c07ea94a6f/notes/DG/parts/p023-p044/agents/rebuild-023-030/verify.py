"""Finite forward/reverse and symbolic checks for DG 23–30. Supplements are proved in the study text."""
import hashlib, json
from pathlib import Path
import sympy as s
d=Path(__file__).resolve().parent
a=json.loads((d/'source-target.json').read_text())
sha=lambda b:hashlib.sha256(b).hexdigest()
trans=(d/'source-transcript.md').read_bytes()
study=(d/'study-notes.md').read_bytes()
assert sha(trans)==a['source_transcript_sha256'] and sha(study)==a['study_notes_sha256']
def slice_at(data,lines):
    i,j=lines
    return '\n'.join(data.decode().splitlines()[i-1:j])
for unit in a['sources'].values():
    text=slice_at(trans,unit['transcript_lines'])
    assert text==unit['body'] and sha(text.encode())==unit['sha256']
    assert text in slice_at(study,unit['study_lines'])
assert set(a['sources'])==set(a['study_to_sources']) and len(set(a['study_to_sources']))==len(a['study_to_sources'])
for extra in a['supplements']:
    assert sha(slice_at(study,extra['study_lines']).encode())==extra['sha256'] and set(extra['targets'])<=set(a['sources'])
for img,h in a['image_hashes'].items():
    assert sha((d/'../../images'/img).read_bytes())==h
for img in a['crop_manifest']:
    assert sha((d/img['file']).read_bytes())==img['sha256']
print('verified original and study unit counts',len(a['sources']),'editorial additions',len(a['supplements']),'page/tile images',len(a['image_hashes']),'directed crops',len(a['crop_manifest']))
u,v,t,R=s.symbols('u v t R',positive=True)
r=R*s.Matrix([s.sin(u)*s.cos(v),s.sin(u)*s.sin(v),s.cos(u)])
n=r/R
c=-1/R
assert n+c*r==s.zeros(3,1)
assert (r.dot(r)-1/c**2).trigsimp()==0
assert n.diff(v)+c*r.diff(v)==s.zeros(3,1) and (n.diff(v)+r.diff(v)).subs({u:s.pi/2,v:0,R:2})==s.Matrix([0,3,0])
print('p23–24 sphere at R=2, original b gives (0,3,0), corrected b=0')
G=s.Matrix([[5,1],[1,2]])
B=s.Matrix([[2,3],[3,-1]])
S=G.inv()*B
A=B*G.inv()
D=-S
assert G.is_positive_definite and S.T==A and S!=A and S.T*G==G*S==B
assert G*D==-B and D!=-G.inv()*(-B)
assert D[0,1]!=D[1,0] and (G*D)[0,1]!=(G*D)[1,1]
assert s.factor((B-t*G).det()-G.det()*(S-s.eye(2)*t).det())==0
assert G.inv()*G*s.Matrix([3,5])==s.Matrix([3,5])
x=s.Matrix([3,4])
assert (x.T*s.diag(5,-2)*x)[0]/x.dot(x)==s.Rational(13,25)
print('p24–25,28–30 columns and rows, pencil and quotient pass. D =',D)
J=s.Matrix([[1,0],[2*u,1]])
P=J.inv()
assert P.diff(u)*J+P*J.diff(u)==s.zeros(2)
assert P*s.Matrix([0,2])==s.Matrix([0,2])
print('p26 change (u,v) -> (u,v+u^2), flat source, new Gamma^2_11=2; inverse cancellation pass')
Z=s.Matrix([u,v,u*v])
O={u:0,v:0}
assert Z.diff(u,v).subs(O)==Z.diff(v,u).subs(O)==s.Matrix([0,0,1])
def K(A,B):
    return s.trigsimp(s.simplify(-((B.diff(u)/A).diff(u)+(A.diff(v)/B).diff(v))/(A*B)))
assert K(R,R*s.sin(u))==1/R**2 and K(1/v,1/v)==-1 and K(s.S.One,s.S.One)==0
assert s.simplify(1*(-1)-2*2)==-5
print('p27–29 mixed M=1, sphere, half-plane and flat K pass')
L=s.Matrix([[2,3],[1,0]])
z=s.Matrix([4,-2])
assert (L.T*L).inv()*L.T*(L*z)==z
assert s.simplify((1/(1-t)).diff(t)-(1/(1-t))**2)==0
e=s.symbols('e',positive=True)
ell=2-2*e+s.pi*e
assert s.limit(ell,e,0,dir='+')==2 and float(ell.subs(e,s.Rational(1,10)))>2
print('p29–30 Gram reconstruction, nonlinear ODE, punctured-plane lower bound and limit pass')

Q=s.Matrix([s.sinh(u)*s.cos(v),s.sinh(u)*s.sin(v),s.cosh(u)])
H=s.diag(1,1,-1)
J=Q.jacobian([u,v])
assert s.trigsimp((Q.T*H*Q)[0])==-1
assert ((J.T*H*J)-s.diag(1,s.sinh(u)**2)).applyfunc(s.trigsimp)==s.zeros(2)
assert K(s.S.One,s.sinh(u))==-1 and K(1/v,1/v)==-1
print('p28 ambient Lorentz model and upper half-plane K=-1. Mathematics cannot disambiguate the name.')
import re
for txt in (trans,study):
    links=re.findall(r'!\[.*?\]\((crops/[^)]+)\)',txt.decode())
    assert all((d/p).is_file() for p in links)
    print('embedded diagram and detail links checked:',len(links))

A=s.exp(u*u)
B=A*(1+s.Integral(s.exp(-2*t*t),(t,0,u)))
assert s.simplify(B.diff(u,2)/B-A.diff(u,2)/A)==0
assert s.simplify(A.diff(u,2)/A-2-4*u*u)==0
assert s.simplify((B/A).diff(u)-s.exp(-2*u*u))==0
print('p27 same nonconstant negative K, monotonic radius quotient verified')
