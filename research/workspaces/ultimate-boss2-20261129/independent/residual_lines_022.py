"""Separate the two residual labelings on the actual polarized W in P^8."""
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
from math import comb
from pathlib import Path

import sympy as sp


def pin(name, digest):
    assert sha256(Path(__file__).with_name(name).read_bytes()).hexdigest() == digest


pin("reflected_mark_invariants_018.py","037d34662ab373a4923ac7e0604c68e396e947639d1349217ed23a632cf61e17")
from reflected_mark_invariants_018 import MarkChart, chord, cross, dot, primitive


class PlaneSections:
    def __init__(self):
        self.chart = MarkChart(False)
        self.points = self.chart.points

    def lift(self, first, second, order, *, directions=False):
        """The first argument is a cubic-pencil basepoint, the second a second chord point."""
        L = cross(first,second)
        if not L[2]:
            return None
        u,v = (Q(z,L[2]) for z in L[:2])
        r0,r1 = Q(first[0],first[1]), Q(second[0],second[1])
        denominator = sum(g*second[0]**i*second[1]**j*second[2]**k
                          for g,(i,j,k) in zip(self.chart.second_cubic,chord.MON))
        if not denominator:
            return None
        C0 = second[0]**3+second[1]**3-second[0]*second[1]*second[2]
        z=-Q(C0,denominator)
        if not z:
            return None
        second_binary=[0]*4
        for (i,j,k),g in zip(chord.MON,self.chart.second_cubic):
            for h in range(k+1):
                second_binary[3-i-h] += g*comb(k,h)*(-u)**h*(-v)**(k-h)
        f=[ff+z*g for ff,g in zip((1,u,v,1),second_binary)]
        if not f[0]:
            return None
        r2 = -f[1]/f[0]-r0-r1
        roots=[r0,r1,r2]
        if len(set(roots))<3:
            return None
        assert all(((f[0]*r+f[1])*r+f[2])*r+f[3] == 0 for r in roots)
        roots=[roots[i] for i in order]
        sextics=[u**i*v**j for i in range(7) for j in range(7-i)]
        quartics=[u**i*v**j for i in range(5) for j in range(5-i)]
        row=sextics+[z*s for s in sextics]
        for r in roots[:2]:
            k,l=f[1]+3*f[0]*r,2*f[2]+3*f[1]*r+3*f[0]*r*r
            row.extend(k*s for s in quartics)
            row.extend(l*s for s in quartics)
            row.extend((k*v-l*u)*u**i*v**(4-i) for i in range(5))
        coordinate=sp.Matrix(primitive([dot(row,s) for s in self.chart.sections]))
        if not any(coordinate):
            return None
        if not directions:
            return coordinate
        pairs=[]
        for s,(r,chosen) in enumerate(zip(roots[1:],(6,3))):
            new=self.chart.cremona(self.chart.forms[s],[r, 1, -u*r-v])
            pairs.append(self.chart.projection(self.chart.centers[s][chosen],new))
        return sp.Matrix(primitive([i*j for i in pairs[0] for j in pairs[1]])),coordinate


def span(candidates):
    matrix=sp.zeros(9,0)
    for v in candidates:
        if v is not None:
            extend=matrix.row_join(v)
            if extend.rank()>matrix.cols:
                matrix=extend
                if matrix.cols==4:
                    return matrix
    raise AssertionError("insufficient support points")


def marked_embedding(chart):
    samples=[]
    for i in range(2,10):
        for j in range(2,10):
            pair=chart.lift(chart.points[3],[i,1,j],(0,1,2),directions=True)
            if pair is not None and any(pair[0]):
                samples.append(pair)
            if len(samples)>=28:
                break
        if len(samples)>=28:
            break
    for ids in combinations(range(len(samples)),4):
        S=sp.Matrix.hstack(*(samples[i][0] for i in ids))
        if not S.det():
            continue
        Y=sp.Matrix.hstack(*(samples[i][1] for i in ids))
        Ycols=Y.T.rref()[1]
        if len(Ycols)!=4:
            continue
        S_inv=S.inv()
        Y_inv=Y[Ycols,:].inv()
        for j,(s,y) in enumerate(samples):
            if j in ids:
                continue
            c,d=S_inv*s,Y_inv*y[Ycols,:]
            if all(c) and all(d):
                result=Y*sp.diag(*(v/u for v,u in zip(d,c)))*S_inv
                assert all(sp.Matrix.hstack(result*s,y).rank()==1 for s,y in samples)
                return result
    raise AssertionError("missing projective frame")


def ruling_test():
    chart=PlaneSections()
    embedding=marked_embedding(chart)
    residuals=[((144,41),(-9747,29140)),((-167,12),(-11913,310))]
    pts=[embedding*sp.Matrix([a*b for a in u for b in v]) for u,v in residuals]
    spans={}
    for j in (4,5):
        # Slot three stays above its original basepoint p_j; slot two is free.
        spans[f"3E{j}"]=span(chart.lift(chart.points[j],[r,1,h],(2,1,0))
                               for r in range(2,11) for h in range(2,11))
        # Slot two is the third point of the fixed join in I2 opposite j.
        others=[i for i in (3,4,5) if i!=j]
        line=cross(*(chart.points[i] for i in others))
        spans[f"2J{j}"]=span(chart.lift(chart.points[t],[r,1,-Q(line[0]*r+line[1],line[2])],(0,1,2))
                               for t in (3,4,5,6,7,8) for r in range(2,11))
    ranks=[]
    for j,k in ((4,5),(5,4)):
        space=sp.Matrix.hstack(spans[f"2J{j}"],spans[f"3E{k}"])
        row=(space.rank(), *(sp.Matrix.hstack(space,p).rank() for p in pts))
        print("Rational projective-span ranks for 2J%d, 3E%d:" % (j,k),row)
        ranks.append(row)
    assert ranks==[(8,8,9),(8,9,8)]
    return ranks


if __name__=="__main__":
    ruling_test()
