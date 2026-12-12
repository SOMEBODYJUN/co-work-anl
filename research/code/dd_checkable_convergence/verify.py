"""Finite exact checks and a trajectory diagnostic; proofs are in the topic files."""
from fractions import Fraction as Q
from pathlib import Path
import hashlib
import json
import math
import platform

HERE = Path(__file__).resolve().parent
count = 0


def check(condition):
    global count
    assert condition
    count += 1


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


# C518, alpha=1: actual extra edges on the two crossing planes.
# h itself is not rational; all squared geometric identities are exact.
for den in range(1, 201):
    t = Q(1, den)
    a = t / (1 + t)
    h2 = t * (t - a)
    s2 = 2 * (t*t + a*a) + h2
    defect = (t-a)**2 + (t+a)*a + h2
    D = 2*t*t - 2*a*(t-a)
    check(defect == D)
    check(s2 >= 4*a*a)
    check(2 - D/(t*t) == 2*a*(t-a)/(t*t))
    check(2 - D/(t*t) >= t/2)
    target2 = t*t - Q(4, 5)*a*(t-a)
    check((5*target2/(t*t)-1)/2 == D/(t*t))
    check(target2 >= a*a and target2 < t*t)
    # Opposite or perpendicular choices two steps apart, ignoring w only
    # decreases the distance. This checks all four nearest-point pairings.
    a2 = a/(1+a)
    for p in [(t, Q(0)), (Q(0), t)]:
        for q in [(-a2, Q(0)), (Q(0), -a2)]:
            check(sum((x-y)**2 for x, y in zip(p,q)) >= t*t)

# C519, m=3, M=c=1. Test the actual polynomial operator at rational
# output points; no selected-value/true-residual distinction exists here.
for v in [(Q(i, 10), Q(j, 10)) for i in range(-5, 6) for j in range(-5, 6)]:
    z = dot(v, v)  # a^2
    for u in [(Q(i, 10), Q(j, 10)) for i,j in [(0,0),(2,3),(-4,1),(5,5)]]:
        for skew in [False, True]:
            Au = (-u[1], u[0]) if skew else u
            h = z*z
            ft = tuple(h*x for x in Au)
            fn = (-z*v[1]+h*v[0], z*v[0]+h*v[1])
            normal_input = tuple(vv+ff for vv,ff in zip(v,fn))
            residual2 = dot(ft,ft)+dot(fn,fn)
            anchor = -dot(ft,ft)+dot(fn,v)
            check(dot(normal_input,normal_input) == z+3*z**3+z**5)
            check(residual2 == z**3+z**5+z**4*dot(u,u))
            check(anchor == z**3-z**4*dot(u,u))
            check(anchor >= 0)
            check(residual2 >= z**3)


def matmul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def rank(rows):
    a = [list(map(Q,r)) for r in rows]
    pivot = 0
    for col in range(len(a[0])):
        index = next((i for i in range(pivot,len(a)) if a[i][col]),None)
        if index is None:
            continue
        a[pivot], a[index] = a[index],a[pivot]
        d = a[pivot][col]
        a[pivot] = [x/d for x in a[pivot]]
        for i in range(len(a)):
            if i != pivot:
                c = a[i][col]
                a[i] = [x-c*y for x,y in zip(a[i],a[pivot])]
        pivot += 1
    return pivot


# Includes a zero kernel, pure rotation and a nonnormal accretive matrix
# with rank-deficient symmetric part (hypocoercive coupling).
rank_cases = []
for name,A,expected in [
    ('identity',[[1,0],[0,1]],True),
    ('rotation',[[0,-1],[1,0]],False),
    ('zero_kernel',[[1,0],[0,0]],True),
    ('zero',[[0,0],[0,0]],True),
    ('coupled',[[0,-1],[1,1]],True),
    ('kernel_rotation',[[0,0,0],[0,0,-1],[0,1,0]],False),
]:
    d = len(A)
    S = [[A[i][j]+A[j][i] for j in range(d)] for i in range(d)]
    block, rows = S, []
    for _ in range(d):
        rows.extend(block)
        block = matmul(block,A)
    rA, rO = rank(A), rank(rows)
    check((rA == rO) == expected)
    rank_cases.append(dict(name=name,rank_A=rA,rank_O=rO,converges=expected))

# Binary64 diagnostic for the two m=3 models; not an infinite-time proof.
normal_radius = 0.5
norm_I = norm_R = 0.5
phase_R = length_I = length_R = 0.0
snapshots = []
for k in range(1,100001):
    t2 = normal_radius*normal_radius
    z = t2
    for _ in range(7):
        z -= (z+3*z**3+z**5-t2)/(1+9*z*z+5*z**4)
    check(z > 0 and z < t2)
    check(abs(z+3*z**3+z**5-t2) < 1e-14)
    normal_radius = math.sqrt(z)
    h = z*z
    norm_I /= 1+h
    norm_R /= math.sqrt(1+h*h)
    phase_R += math.atan(h)
    length_I += math.sqrt(z**3+z**5+h*h*norm_I*norm_I)
    length_R += math.sqrt(z**3+z**5+h*h*norm_R*norm_R)
    if k in [100,1000,10000,100000]:
        snapshots.append(dict(steps=k,normal_radius=normal_radius,
            tangent_I=norm_I,tangent_R=norm_R,phase_R=phase_R,
            length_I=length_I,length_R=length_R,k_times_h=k*h))

output = dict(status='PASS',finite_checks=count,python=platform.python_version(),
              exact_arithmetic='fractions.Fraction',trajectory_precision='binary64',
              script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              rank_cases=rank_cases,trajectory_snapshots=snapshots,
              limitation='Finite checks do not prove universal claims or convergence.')
(HERE/'results.json').write_text(json.dumps(output,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status=output['status'],finite_checks=count,rank_cases=rank_cases,
                     last_snapshot=snapshots[-1]),ensure_ascii=False))
