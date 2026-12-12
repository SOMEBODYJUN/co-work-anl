"""Finite checks of C516/C517 geometry; this is not a proof or a timing benchmark."""
from __future__ import annotations
import hashlib
import json
import math
from pathlib import Path
import platform
import numpy as np
import scipy
from scipy.integrate import quad

ROOT = Path(__file__).resolve().parent
RHO = math.sqrt(.8)
SEED = 20261212
rng = np.random.default_rng(SEED)
checks = 0
max_error = 0.


def close(a, b, scale=1.):
    global checks, max_error
    err = abs(float(a)-float(b))/max(scale, abs(float(a)), abs(float(b)), 1e-30)
    max_error = max(max_error, err)
    assert err < 3e-9, (a, b, err)
    checks += 1


def ge(a, b, scale=1.):
    global checks
    assert float(a)-float(b) >= -3e-9*max(scale, abs(float(a)), abs(float(b))), (a, b)
    checks += 1


def radius(t, b, sigma):
    rhs = t*t + .5*b(t)**2
    lo, hi = 0., t
    for _ in range(60):
        a = (lo+hi)/2
        B = max(b(a), 2*min(a, sigma))
        if a*a+B*B > rhs:
            hi = a
        else:
            lo = a
    a = (lo+hi)/2
    j = b(t)/math.sqrt(2)
    n = math.sqrt(max(0., t*t-a*a))
    return a, j, n


def shape(b, t, sigma, cuts=()):
    pts = [0.] + sorted(x for x in cuts if 0 < x < t) + [t]
    # Add the unique threshold interval endpoint for a monotone gauge.
    lo, hi = 0., t
    for _ in range(80):
        mid = (lo+hi)/2
        if b(mid) < sigma:
            lo = mid
        else:
            hi = mid
    if 0 < hi < t:
        pts.append(hi)
        pts.sort()
    I = sum(quad(lambda r:r/max(sigma*sigma, b(r)**2), a, c,
                 epsabs=2e-9, epsrel=2e-10, limit=200)[0]
            for a,c in zip(pts[:-1],pts[1:]))
    L = max(0., math.log(b(t)/sigma)) if t else 0.
    return I, L


def trajectory(b, t0, sigma, cuts=()):
    I, L = shape(b, t0, sigma, cuts)
    lower = 1+(I+L-5/8-math.log(2))/(2+math.log(math.sqrt(2)))
    upper = 2+20*I+(I+L)/math.log(1/RHO)
    t = t0
    U = None
    full = middle = 0
    for N in range(1, 400001):
        a,j,n = radius(t,b,sigma)
        s = math.hypot(j,n)
        close(s, max(b(a),2*min(a,sigma)), t0)
        if s <= sigma*(1+2e-12):
            ge(sigma, s, t0)
            ge(N, lower)
            ge(upper, N)
            return dict(calls=N, full=full, midpoint=middle, I=I, L=L,
                        lower=lower, upper=upper, final_residual=s)
        if U is None or s*s <= .8*U*U:
            newt, newU = a,s
            full += 1
        else:
            newt, newU = math.sqrt(a*a+n*n/4),U
            middle += 1
        ge(t,newt,t0)
        ge(newU,b(newt),t0)
        if U is not None:
            delta = t*t+U*U/2-newt*newt-newU*newU/2
            ge(delta,s*s/8,t0*t0)
            ge(delta,U*U/10,t0*t0)
        t,U = newt,newU
    raise AssertionError('iteration budget exceeded')


# Powers straddle the length threshold p=2; plateaus test noninvertible b.
def plateau(t):
    return .3*min(t,.1)+.1*max(t-.3,0)


def sharp_step(t):
    return .1*t + .02*min(1.,max(0.,(t-.15)/1e-8))


cases = []
for p in [.5,1.,1.5,2.]:
    b = lambda t,p=p:t**p
    for sigma in [.02,.005,.001]:
        row = trajectory(b,.5,sigma)
        row.update(gauge=f'power_{p}', sigma=sigma)
        cases.append(row)
for name,b,cuts in [('plateau',plateau,(.1,.3)),
                    ('sharp_step',sharp_step,(.15,.15000001))]:
    row = trajectory(b,.5,.002,cuts)
    row.update(gauge=name,sigma=.002)
    cases.append(row)

# Actual three-dimensional coordinates, inverse and all-real relaxation geometry.
for _ in range(300):
    p = float(rng.choice([.5,1.,1.5,2.]))
    b = lambda t,p=p:t**p
    sigma = 10**rng.uniform(-4,-1)
    t = 10**rng.uniform(-3,-.1)
    angle = rng.uniform(-math.pi,math.pi)
    v = t*np.array([math.cos(angle),math.sin(angle)])
    a,j,n = radius(t,b,sigma)
    Qv = np.array([-v[1],v[0]])
    w = (a*a*v+a*n*Qv)/(t*t)
    x = np.array([rng.normal(),*v])
    y = np.array([x[0]+j,*w])
    step = x-y
    anchor = np.array([x[0],0.,0.])
    close(np.linalg.norm(w),a)
    close(np.dot(step,y-anchor),-b(t)**2/2)
    close(np.dot(v-w,w),0)
    recovered = (a*a*w-a*n*np.array([-w[1],w[0]]))/(a*a)
    close(np.linalg.norm(recovered-v),0)
    for alpha in [-2.,0.,.5,1.,3.]:
        z = x+alpha*(y-x)
        close(np.dot(z[1:],z[1:]),a*a+(1-alpha)**2*n*n)

# Nonconvex target: unit circle, exact closed annular graph with unique inverse.
# r'=1+.6(r-1), theta<=.48*d.  Anchor >=(.24-1.29375*.48^2)*d^2
# >=-.08*d^2 = -b(d)^2/2 for b(d)=.4*d on d<=.25.
nonconvex = []
for start_r in [.76,.9,1.1,1.24]:
    x = np.array([start_r,0.])
    U = None
    full = middle = 0
    for k in range(180):
        r = np.linalg.norm(x)
        t = abs(r-1)
        if t < 1e-13:
            break
        theta = .48*t*math.sin(31*math.log(t))**2
        rot = np.array([[math.cos(theta),-math.sin(theta)],
                        [math.sin(theta), math.cos(theta)]])
        y = (1+.6*(r-1))*(rot@(x/r))
        s = np.linalg.norm(x-y)
        ge(2*np.dot(x-y,y-x/r),-(.4*t)**2)
        ge(s,.4*abs(np.linalg.norm(y)-1))
        if U is None or s*s <= .8*U*U:
            z,newU = y,s
            full += 1
        else:
            z,newU = (x+y)/2,U
            middle += 1
        newt = abs(np.linalg.norm(z)-1)
        ge(t,newt)
        ge(newU,.4*newt)
        if U is not None:
            delta = t*t+U*U/2-newt*newt-newU*newU/2
            ge(delta,max(s*s/8,U*U/10))
        x,U = z,newU
    assert abs(np.linalg.norm(x)-1) < 1e-12
    nonconvex.append(dict(start_r=start_r,full=full,midpoint=middle,
                          final_distance=abs(np.linalg.norm(x)-1)))

# Finite-horizon arbitrary-query construction including repeated inputs and
# previous outputs. Rebuild the fixed affine target only after the transcript.
K = 12
n_dim = 3*K+1
b = lambda t:.2*min(t,1.)
sigma = .001
r = [.5]
c,j,es,fs,xs,ys = [],[],[],[],[],[]
x0 = np.zeros(n_dim)
for i in range(K):
    if i == 0:
        x = x0.copy()
    elif i % 3 == 0:
        x = xs[0].copy()
    elif i % 3 == 1:
        x = ys[-1].copy()
    else:
        x = rng.normal(size=n_dim)
    xs.append(x)
    rows = es+fs+xs
    mat = np.array(rows)
    _,sing,vh = np.linalg.svd(mat,full_matrices=True)
    rank = int(np.sum(sing>1e-10))
    e,f = vh[rank],vh[rank+1]
    es.append(e);fs.append(f)
    a,ji,ci = radius(r[-1],b,sigma)
    z = sum(((np.dot(x,es[h])-c[h])*es[h] for h in range(i)),
            start=np.zeros(n_dim))
    y = x-z+ci*e+ji*f
    r.append(a);c.append(ci);j.append(ji);ys.append(y)
_,sing,vh = np.linalg.svd(np.array(es+fs+xs),full_matrices=True)
rank = int(np.sum(sing>1e-10))
e_star = vh[rank]
A = np.array(es+[e_star])
target = np.array(c+[r[-1]])
close(np.linalg.norm(A@A.T-np.eye(K+1)),0)
close(np.linalg.norm(target),.5)
for i,(x,y) in enumerate(zip(xs,ys)):
    dx = np.linalg.norm(A@x-target)
    dy = np.linalg.norm(A@y-target)
    p = x-A.T@(A@x-target)
    step = x-y
    close(dx*dx, sum((np.dot(x,es[h])-c[h])**2 for h in range(i))+r[i]**2)
    close(dy,r[i+1])
    close(np.dot(step,y-p),-j[i]**2)
    ge(2*np.dot(step,y-p),-b(dx)**2)
    ge(np.linalg.norm(step),b(dy))
assert all(np.linalg.norm(ys[i]-ys[h])>1e-10 for i in range(K) for h in range(i))

result = dict(seed=SEED,python=platform.python_version(),numpy=np.__version__,
              scipy=scipy.__version__,dtype='binary64',tolerance=3e-9,
              checks=checks,max_normalized_identity_error=max_error,
              script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              cases=cases,nonconvex_circle=nonconvex,
              arbitrary_query=dict(budget=K,dimension=n_dim,initial_distance=.5,
                                   repeated_inputs=True,previous_output_queries=True))
(ROOT/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k not in {'cases','nonconvex_circle'}},indent=2))
for row in cases:
    print(row['gauge'],row['sigma'],row['calls'],row['full'],row['midpoint'])
