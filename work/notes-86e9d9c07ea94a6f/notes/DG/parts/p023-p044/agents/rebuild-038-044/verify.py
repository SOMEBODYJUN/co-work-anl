from pathlib import Path
import sympy as s
root=Path(__file__).parent
def check(title,*expr):
    v=[s.trigsimp(s.simplify(e)) for e in expr]
    assert all(x==0 for x in v), (title,v)
    print(title, v)
raw=(root/'source-transcript.md').read_text().splitlines()
study=(root/'study-notes.md').read_text().splitlines()
def span(z):
    i,j=map(int,z.split('-'))
    return range(i-1,j)
mapped1=set()
mapped2=set()
rows=sorted(i.split('\t') for i in (root/'units.tsv').read_text().splitlines())
for key,a,b,area,desc in rows:
    assert not set(span(a))&mapped1 and not set(span(b))&mapped2
    mapped1.update(span(a))
    mapped2.update(span(b))
    assert [raw[i] for i in span(a)]==[study[i] for i in span(b)]
    photo=root/('../../images/p'+key[:3]+'/full.jpg')
    assert photo.is_file()
for lines,mapped,skip in [(raw,mapped1,4),(study,mapped2,14)]:
    unlinked=[(i+1,l) for i,l in enumerate(lines) if i>=skip and l and not l.startswith(('#','>')) and i not in mapped]
    assert not unlinked,unlinked
    math=None
    for i,line in enumerate(lines):
        v=line.removeprefix('> ')
        if v=='$$':
            if math is None:
                math=line
            else:
                assert math==line
                math=None
        elif math:
            assert math.startswith('>')==line.startswith('>')
        elif v:
            assert v.count('$')%2==0,(i,v)
    assert math is None
print('原序及学习稿双向逐行校对',len(rows),'个单元，全部原文去向一致，块公式标记配对。此项只验文字对应，图像另见观察。')
u,v,c,k,t=s.symbols('u v c k t', positive=True)
g=s.diag(v**2,c**2)
h=g.inv()
q=[u,v]
G=lambda a,i,j:s.simplify(sum(h[a,b]*(s.diff(g[b,i],q[j])+s.diff(g[b,j],q[i])-s.diff(g[i,j],q[b]))/2 for b in range(2)))
check('锥面六项',G(0,0,0),G(0,0,1)-1/v,G(0,1,1),G(1,0,0)+v/c**2,G(1,0,1),G(1,1,1))
rho=c*v
theta=u/c
jac=s.Matrix([rho*s.cos(theta),rho*s.sin(theta)]).jacobian(q)
check('展开再拉回',*(jac.T*jac-g))
x,y=t+1,s.Integer(1)
v0=s.sqrt(x*x+y*y)/c
u0=c*s.atan(y/x)
check('直线回代两式、单位速、原方程混合项反例',s.diff(u0,t,2)+2*s.diff(v0,t)*s.diff(u0,t)/v0,s.diff(v0,t,2)-v0*s.diff(u0,t)**2/c**2,v0**2*s.diff(u0,t)**2+c**2*s.diff(v0,t)**2-1,(2*s.diff(u0,t)*s.diff(v0,t)/v0).subs({t:0,c:2})+1)
for K,w in [(k**2,s.cos(k*u)),(0,s.Integer(1)),(-k**2,s.cosh(k*u))]:
    check('常曲率 '+str(K),w.subs(u,0)-1,s.diff(w,u).subs(u,0),s.diff(w,u,2)+K*w,-s.diff(w,u,2)/w-K,(s.diff(w**2,u).subs(u,0)))
counter=(1+u)**2
check('只给 G_v 的反例，实际 G_u=2',s.diff(counter,v),s.diff(counter,u).subs(u,0)-2)
chi=s.Matrix([s.sin(u)*s.cos(v),s.sin(u)*s.sin(v),s.cos(u)])
Ru=chi.diff(u)
Rv=chi.diff(v)
check('球面径向与环向、极坐标初值',Ru.dot(Ru)-1,Ru.dot(Rv),Rv.dot(Rv)-s.sin(u)**2,s.sin(u).subs(u,0),s.diff(s.sin(u),u).subs(u,0)-1)
check('球极投影',s.diff(2*s.atan(u),u)**2-4/(1+u*u)**2,s.sin(2*s.atan(u))**2-4*u*u/(1+u*u)**2)
check('等长图两端反向积分的负号',s.integrate(1,(u,1,3))-2,s.integrate(1,(u,3,1))+2)
print('原求和若第二行混合项上标取 1，在展开算例 c=2, t=0, x=t+1, y=1 时残量为 -1。')
print('第 38 页取 B=0、F=1，F_s=0 但 F 非零。第 40 页取 G=1，度量正定而 G_t=0。')
