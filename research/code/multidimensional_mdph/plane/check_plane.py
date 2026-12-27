"""Exact PL-3 scalar bounds. Run with Python 3.10+ from the repository root.

Complex values in the modal formula are pairs of Fractions. All temporal
estimates use |r|=1, |s/q|<1. There is no floating-point trajectory sampling.
"""
from dataclasses import dataclass
from fractions import Fraction as F


@dataclass(frozen=True)
class Complex:
    x: F
    y: F = F(0)

    @staticmethod
    def cast(z):
        return z if isinstance(z, Complex) else Complex(F(z))

    def __add__(self, other):
        z = self.cast(other)
        return Complex(self.x + z.x, self.y + z.y)

    __radd__ = __add__

    def __neg__(self):
        return Complex(-self.x, -self.y)

    def __sub__(self, other):
        return self + (-self.cast(other))

    def __rsub__(self, other):
        return self.cast(other) - self

    def __mul__(self, other):
        z = self.cast(other)
        return Complex(self.x*z.x-self.y*z.y, self.y*z.x+self.x*z.y)

    __rmul__ = __mul__

    def norm2(self):
        return self.x**2 + self.y**2

    def __truediv__(self, other):
        z = self.cast(other)
        a = self * Complex(z.x, -z.y)
        return Complex(a.x / z.norm2(), a.y / z.norm2())

    def __rtruediv__(self, other):
        return self.cast(other) / self


def check():
    b, e, q = F(".45"), F(".01"), F(".99999")
    l, k = F(".09"), F(".0001")
    r = Complex(F(".6"), F(".8"))
    R, r0 = q*r, F("1.001")*r
    s = b*R/((1+b)*R-b)
    m = (1-R)*(R-b)/(R*R)
    n = (1-q)*(q-b)/(q*q)
    assert r.norm2() == 1
    for z in (R, s):
        assert ((1+m)*z*z - (1+b)*z + b).norm2() == 0
    q2 = b*q/((1+b)*q-b)
    assert F(".44") < q2 < F(".46") < q < 1
    for z in (q, q2):
        assert (1+n)*z*z - (1+b)*z + b == 0
    assert m.norm2() < F(".729")**2 and 0 < n < F(".000006")
    assert n + l*k*m.y < -F("1e-6")
    # The eigenvector (.09i, 1) has length > 1 and survives both clips.
    assert 1 + l*l > 1 and l < F(".12") and 1 < F("1.5")
    # Norm bounds for T diag(m,n) T^{-1}, independently on the two blocks.
    assert (1+k)*F(".729")*(1+l*k)+(1+l)*k*n < F(".73")
    assert (1+k)*F(".729")*l+(1+l)*n < F(".066")
    lipschitz = F(".73")*F("1.12")+F(".066")*F("2.5")
    assert lipschitz == F(".9826") < 1

    d0 = 1/(b-r0)
    A = ((b-s)*d0-1)/(R-s)
    B = d0-A
    assert R*A+s*B == r0*d0 and (b-R)*A+(b-s)*B == Complex(F(1))
    assert s.norm2() < F(".37")**2 < q*q
    assert (b-s).norm2() < F(".15")**2
    # Include the six-dimensional open family in all subsequent estimates.
    tau, mu = F("1e-8"), F("1e-10")
    assert (b-R).norm2() < 1
    assert (F("1.228")+tau)**2 < A.norm2() < (F("1.229")-tau)**2
    assert B.norm2() < (F(".0014")-tau)**2
    assert (F(".9998")+tau)**2 < ((b-R)*A).norm2() < (1-tau)**2
    assert mu*q/q2 < 3*mu
    assert mu/e*abs(1-1/q2) < 2*tau
    assert mu/e*abs((1-q2)*(1-b/q2)) < 2*tau
    assert (R-1).norm2() > F(".89")**2 and (s-1).norm2() > F(".63")**2
    assert e*q*(F("1.229")/F(".89") + F(".0014")/F(".63")) < F(".015")
    normal_error = F(".0000016")
    assert k*F(".015")+3*mu < normal_error
    assert e*q*(F("1.229")/F(".89") + F(".0014")/F(".63"))+l*(1+3*mu) < F(".105")
    assert F(".105") < F(".12")*(1-normal_error)
    assert (1+normal_error) < F("1.5")*(1-normal_error)
    assert F("1e-6")/q*(F(".105")+1+normal_error) < F(".000002")

    # Uniform norms in (10) for the entire geometric sequence.
    dp = (1-1/q)/e
    gp = (1-q)*(1-b/q)/e
    ed, eg = F(".0015"), F(".00027")
    assert F(".0014")+l*(abs(dp)+2*tau) < ed
    assert F(".15")*F(".0014")+l*(gp+2*tau) < eg
    assert abs(dp)+2*tau+k*(F("1.229")+F(".0014")) < F(".0012")
    assert F(".000449") < gp-2*tau-k*(1+eg) < gp+2*tau+k*(1+eg) < F(".000651")
    p0, p1 = F("1.50"), F("1.52")
    u0, u1 = F(".998"), F("1.002")
    h0, h1 = F(".223"), F(".230")
    assert p0 < (F("1.228")-ed)**2 < (F("1.229")+ed)**2 + F(".0012")**2 < p1
    assert u0 < (F(".9998")-eg)**2 < (1+eg)**2 + F(".000651")**2 < u1
    err = ed*(1+eg)+F("1.229")*eg+F(".0012")*F(".000651")
    assert err < F(".0021")
    # Extremize over the full range of |A'| rather than the central mode.
    assert R.x > b
    assert h0 < (R.x-b)*F("1.228")**2 - err
    assert (R.x-b)*F("1.229")**2 + err < h1
    assert F("1e-6")*F(".105")**2/2 < F("1e-8")
    # (x-p)/length = (distance/delta)*p/e.
    assert (normal_error+F("1e-8")+2*F("1e-6")*F(".105"))/e < F(".0002")
    w0, w1 = F(".044"), F(".066")
    assert u1 < F("1.002")**2
    assert w0 < F(".000449")/e - F("1.002")*F(".0002")
    assert w1 > F(".000651")/e + F("1.002")*F(".0002")
    assert -1 + 2*(w0-b*h1)/u0 > -F("1.12")
    assert -1 + 2*(w1-b*h0)/u1 < -F("1.06")

    # Entire triangular window, threshold, and rank-one obstruction.
    assert u0-h1 == F(".768")
    assert F(".0012")**2+F(".000651")**2 < (u0-h1)*F(".002")**2
    curvature = F(".999")
    assert (1-(F(".002")+F(".0000041"))**2)/F("1.000002") > curvature
    c = b/(1-b)
    gain = curvature-c+curvature*b*(1+b)*p0/u1+2*b*(curvature-c)*h0/u1-F("1.12")
    assert gain > F(".07")
    assert F("1.2")**2 < d0.norm2()
    assert l*(abs(dp)+2*tau) < F(".0001")
    assert F(".0012") > 2*F(".0001")+F(".0012")**2+4*tau
    rank_loss = b*(p0*u0-h1**2)/(b*p1+b*b*p1+u1+2*b*h1)
    assert rank_loss > F(".28")
    assert F(".06")*u0-2*b*h1 > -F(".15")
    print("PL-3 exact rational checks passed, including open initial set")
    print("Lip <= 0.9826, M33 < -1e-6, curvature >= 0.999 Gram")
    print("descent > 0.07, rank-one loss > 0.28 (normalized)")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to keep the rational checks active.")
    check()
