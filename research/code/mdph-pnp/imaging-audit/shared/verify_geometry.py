"""Exact checks for two indistinguishable PnP trajectories."""
from fractions import Fraction as F

def check():
    alpha=F(21,10)
    m=F(1,8);M=F(50,51)
    y=F(9,10);lam=F(1,99)
    def u(z):return (z+lam*y)/(1+lam)
    z0=y;r0=F(1,4);z1=z0-F(8,5)*r0;r1=F(1,5)
    bb2=(z1-z0)/(r1-r0)
    assert bb2==8 and min(F(14,5),F(8,5)+F(1,2),F(37,20)*F(5,2))==alpha
    z2=z1-alpha*r1
    assert (z0,z1,z2)==(F(9,10),F(1,2),F(2,25))
    r2=-F(18,100)
    assert abs(r2)<r1<r0 and abs(r2)<F(118,100)*max(r0,r1)
    for p,drops in ((F(296,1000),False),(F(284,1000),True)):
        x=[z2,p,z1,z0];r=[r2,F(0),r1,r0]
        slopes=[(v-w)/(b-a) for a,b,w,v in zip(x,x[1:],r,r[1:])]
        assert min(slopes)>=m and max(slopes)<=M
        for q in [m,*slopes,m]:
            d=(F(99,100)-q)/F(98,100)
            assert F(0)<d<F(1)
            assert F(0)<1-q<F(1)
        zl=-F(18,1000)/F(98,100);zr=(1-F(18,1000))/F(98,100)
        assert 0<u(zl)-(r2+m*(zl-z2))<1
        assert 0<u(zr)-(r0+m*(zr-z0))<1
        assert (abs(z2-p)<abs(z1-p))==drops
        print(p,abs(z1-p),abs(z2-p),drops)
    sigma=abs(r2)/r1
    low=max(1/M,alpha-sigma/m)
    high=min(1/m,alpha-sigma/M)
    assert low<alpha/2<high
    print('root distance interval:',low,high,'threshold:',alpha/2)
    print('PASS')
if __name__=='__main__':check()
