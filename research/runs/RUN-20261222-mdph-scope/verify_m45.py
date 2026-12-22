#!/usr/bin/env python3
"""Symbolic algorithm checks and paired reanalysis of the MDPH-PnP run ledger."""
import argparse
import json
from pathlib import Path
from statistics import mean

import numpy as np
import sympy as sp

R = sp.Rational


def equal(actual, expected):
    if isinstance(actual, sp.MatrixBase):
        assert (actual - expected).applyfunc(sp.simplify).is_zero_matrix
    else:
        assert sp.simplify(actual - expected) == 0, (actual, expected)


def verify_algorithms():
    t, lam, alpha, b = sp.symbols("t lam alpha b", positive=True)
    u, n, p = sp.symbols("u n p", real=True)
    profile = (1 + t) ** 2 / 2 - t**2
    equal(sp.diff(profile, t).subs(t, lam) / 2, (1 - lam) / 2)
    equal(sp.diff(profile, t, 2) / -2, R(1, 2))
    for step, factor in ((1, R(1, 2)), (R(3, 2), R(4, 5))):
        equal(abs(1 - 3 * step / (1 + step)), factor)
    epsilon = sp.symbols("eps", positive=True)
    anchor_offset = sp.Matrix([-sp.sqrt(epsilon), epsilon])
    force = sp.Matrix([epsilon, epsilon])
    equal(force.dot(anchor_offset) / force.dot(force), (1 - 1 / sp.sqrt(epsilon)) / 2)
    h = sp.symbols("h", nonzero=True)
    v_norm = h**2 * (1 + 1 / b)
    equal(b * (h + t * h / b) ** 2 / v_norm - t**2, b * (b + 2*t - t**2) / (b + 1))
    vmap = sp.Matrix([[1, -3*b/(b+1)], [0, 1-3/(b+1)]])
    step2 = vmap.subs(b, 3) * vmap.subs(b, 1)
    equal(step2, sp.Matrix([[1, R(-3, 8)], [0, R(-1, 8)]]))
    equal(step2[0, 1] / (1 - step2[1, 1]), R(-1, 3))
    for odd, expected_ratio in ((3, R(1, 8)), (5, R(1, 4))):
        z = np.array([0.4, 1.0])
        for k in range(80):
            b_now = 1 if k % 2 == 0 else odd
            y = np.asarray(vmap.subs(b, b_now), dtype=float) @ z
            if k % 2 == 0:
                assert np.isclose(np.sqrt(odd) * abs(y[1] / z[1]), np.sqrt(odd)/2)
            else:
                assert np.isclose(abs(y[1]/z[1]) / 2, float(expected_ratio))
            z = y
    for k in range(80):
        assert abs(1 - 3 / (2 + 2.0**-k)) <= .5

    alm_hess = sp.Matrix([[2, -1], [-1, R(7, 2)]])
    equal(alm_hess.det(), 6)
    f = -u*n + 3*n*n/4
    tangent = sp.Matrix([1, 0])
    equal((tangent.T * sp.hessian(f, (u, n)) * tangent)[0], 0)
    alm = sp.Matrix([[R(1, 3), R(-1, 3)], [R(1, 6), R(5, 6)]])
    assert alm.eigenvals() == {R(1, 2): 1, R(2, 3): 1}
    relax = sp.eye(2) + 3*(alm-sp.eye(2))
    equal(relax * sp.Matrix([1, 1]), sp.Matrix([-2, 1]))
    equal(sp.Matrix([[R(1, 2), 1]]) * relax, sp.zeros(1, 2))
    alm_profile = ((1+t)**2 + R(2, 3)*(1+t)**2/4) / R(5, 2) - t**2
    equal(alm_profile, (7+14*t-8*t*t)/15)
    equal(sp.diff(alm_profile, t).subs(t, 1)/2, R(-1, 15))

    M = sp.Matrix([[1, R(-1, 2)], [R(-1, 2), 1]])
    ell = sp.Matrix([[R(-1, 2), 1]])
    force_direction = sp.Matrix([R(1, 2), 1])
    v = M.inv() * force_direction
    equal(v, sp.Matrix([R(4, 3), R(5, 3)]))
    equal((ell*M.inv()*ell.T)[0], 1)
    equal(v.dot(M*v), R(7, 3))
    equal((ell*v)[0], 1)
    ubar = R(4, 3)*(u-p/2)
    pbar = (p+ubar-u/2)/2
    equal(M*sp.Matrix([u-ubar, p-pbar]), (pbar-ubar/2)*force_direction)
    dp = (1+t)**2/R(7, 3)-t**2
    equal(dp, (3+6*t-4*t*t)/7)
    equal(sp.diff(dp,t).subs(t,1)/2, R(-1, 7))
    equal(sp.diff(dp,t,2)/-2,R(4,7))
    dp_anchor_offset = sp.Matrix([-sp.sqrt(epsilon),epsilon-sp.sqrt(epsilon)/2])
    equal(epsilon*force_direction.dot(dp_anchor_offset) / (epsilon**2*force_direction.dot(force_direction)),
          4*(1-1/sp.sqrt(epsilon))/5)
    uf=sp.symbols("uf")
    prox_example=-uf**2+uf**4+uf**2/2
    equal(sp.diff(prox_example,uf).subs(uf,0),0)
    equal(prox_example.subs(uf,R(1,2)),R(-1,16))

    w = sp.symbols("w", real=True)
    g = (t*t+w*w)*(t*w-1)**2+t*t/2
    equal(g.subs(w,1/t),t*t/2)
    equal(g.subs(t,0),w*w)
    equal(sp.hessian(g,(t,w)).subs({t:1,w:0}).det(),-24)
    tt=dual=R(1)
    for k in range(20):
        u_next=(tt-dual)/2
        tt_next=(u_next+dual)/2
        dual_next=u_next+dual-tt_next
        equal(u_next,0)
        equal(tt_next, R(1,2**(k+1)))
        equal(dual_next,tt_next)
        equal(1/tt_next,2**(k+1))
        tt,dual=tt_next,dual_next

    A1=sp.Matrix([[-1,1],[-1,3]])
    A2=sp.Matrix([[0,3],[1,-3]])
    I=sp.eye(2)
    J1,J2=(I+A1).inv(),(I+A2).inv()
    assert A1*A2!=A2*A1
    T=I-J1+J2*(2*J1-I)
    equal(T,sp.Matrix([[1,R(-2,5)],[0,R(4,5)]]))
    Q=I.row_join(-I)
    lift=J1.col_join(J1-T)
    G=(A1.row_join(I)).col_join((-I).row_join(A2.inv()))
    equal(Q*lift,T)
    equal(G*lift,Q.T*(I-T))
    fixed=sp.Matrix([p,0])
    iz=sp.Matrix([u,n])
    w=G*lift*iz
    equal(w.dot(lift*(iz-fixed)),2*n*(u-p)/5)
    equal(w.dot(w),2*n*n/5)
    print("A1–A3: symbolic certificates, spectra, exact ratios, and ADMM escape (2^20) passed")


def verify_circle():
    d, a = sp.symbols("d a", real=True)
    b = d / 2
    inp = sp.expand((1+d)*((1+b)**2+b*b))
    out = sp.expand((1+d)*((1+(1-a)*b)**2+((1-a)*b)**2))
    equal(inp, 1+2*d+R(3,2)*d**2+R(1,2)*d**3)
    equal(out.subs(a, 4), 1-2*d+R(3,2)*d**2+R(9,2)*d**3)
    first = -d+R(5,2)*d**3
    equal(sp.series(inp.subs(d, first)-out.subs(a,4), d, 0, 4).removeO(), 0)
    equal(sp.series(first.subs(d, first),d,0,4).removeO(), d-5*d**3)
    angle = sp.atan(-3*b/(1-3*b))-sp.atan(b/(1+b))
    equal(sp.series(angle,d,0,3).removeO(),-2*d-2*d*d)
    equal(sp.diff(out,d).subs(d,0)/2,1-a/2)
    circle_DF = sp.Matrix([[1,0],[1,0]])
    assert set(((circle_DF+circle_DF.T)/2).eigenvals()) == {(1+sp.sqrt(2))/2,(1-sp.sqrt(2))/2}

    def orbit_step(d_now, relaxation):
        b_now=d_now/2
        w=(1-relaxation)*b_now
        target=(1+d_now)*((1+w)**2+w*w)-1
        z=target/2
        for _ in range(5):
            z-=(2*z+1.5*z*z+.5*z**3-target)/(2+3*z+1.5*z*z)
        return z,np.arctan2(w,1+w)-np.arctan2(b_now,1+b_now)

    for relaxation in (3.99,4.,4.02):
        z=.006
        final_phase=0.
        dif=0.
        horizon=10000 if relaxation==4 else 20
        for k in range(horizon):
            old=z
            z,phi=orbit_step(z,relaxation)
            final_phase+=phi
            if k%2==0:
                old_even=old
            else:
                dif=1/z**2-1/old_even**2
        if relaxation==4:
            assert abs(dif-10)<.15
            assert final_phase<-.25
        elif relaxation<4:
            assert abs(z)<.006
        else:
            assert abs(z)>.006
        print(f"Circle alpha={relaxation}: {horizon} steps, delta={z:.8f}, unwrapped angle={final_phase:.8f}, reciprocal-square gain={dif:.6f}")


def verify_pnp_counterexample():
    def residual(x):
        return x if x <= 1 else 1+(x-1)/R(24,5)

    start, old_alpha = R(29,5),R(12,5)
    current=start-old_alpha*residual(start)
    equal(current,1)
    equal(residual(start),2)
    bb2=(current-start)/(residual(current)-residual(start))
    equal(bb2,R(24,5))
    for trial_alpha in (R(12,5), R(13,5), R(14,5)):
        trial=current-trial_alpha*residual(current)
        assert abs(trial)>abs(current)
        assert abs(residual(trial))<R(118,100)*abs(residual(start))
    p,q=sp.Matrix(sp.symbols("p_:3")),sp.Matrix(sp.symbols("q_:3"))
    equal((p-q).dot(p-q)/p.dot(p),1-2*p.dot(q)/p.dot(p)+q.dot(q)/p.dot(p))
    print("BB2 counterexample passed: estimate 4.8, accepted capped distance increase 1 -> 1.4–1.8")


def read_jsonl(path):
    with path.open() as src:
        return [json.loads(line) for line in src if line.strip()]


def reanalyze_mri(registry):
    raw={}
    for folder in ("brain4","ab4","paired4"):
        for row in read_jsonl(registry/"runs"/folder/"raw.jsonl"):
            if row["family"]=="mri":
                key=(row["index"],row["method"])
                assert key not in raw
                raw[key]=row
    ii=sorted({i for i,_ in raw})
    assert ii==list(range(2,12))
    methods=("drs1.0","aa5","drs1.6","drs1.8","drs2.2","cap2","mdph","guard_off")
    hits={}
    print("MRI 4x: method, 16-NFE dB, successes, mean hit calls, seconds, paired-baseline calls and seconds")
    for m in methods:
        pm=[]
        hh={}
        for i in ii:
            cur=raw[i,m]
            ref=raw[i,"drs1.6"]
            assert all(cur[key]==ref[key] for key in ("initial","noise","task","prior","size","limit"))
            assert cur["status"]==ref["status"]=="budget" and cur["nfe"]==cur["limit"]==16
            pm.append(cur["history"][-1]["psnr"])
            limit=ref["history"][-1]["psnr"]-.2
            h=next((h for h in cur["history"] if h["psnr"]>=limit),None)
            if h is not None:
                hh[i]=h
        hits[m]=hh
        if hh:
            references=[
                next(h for h in raw[i,"drs1.6"]["history"] if h["psnr"]>=raw[i,"drs1.6"]["history"][-1]["psnr"]-.2)
                for i in hh
            ]
            print(m,f"{mean(pm):.6f}",len(hh),
                  f"{mean([h['nfe'] for h in hh.values()]):.3f}",
                  f"{mean([h['elapsed_ms'] for h in hh.values()])/1000:.6f}",
                  f"{mean([h['nfe'] for h in references]):.3f}",
                  f"{mean([h['elapsed_ms'] for h in references])/1000:.6f}")
        else:
            print(m,f"{mean(pm):.6f}",len(hh))
    assert len(hits["aa5"])==2
    print("AA5 paired subjects:",sorted(hits["aa5"]))
    seconds=np.array([[hits[m][i]["elapsed_ms"]/1000 for i in ii] for m in ("mdph","cap2")])
    dif=seconds[0]-seconds[1]
    net_seconds=[]
    psnr_dif=[]
    for m in ("mdph","cap2","guard_off"):
        prefixes=[raw[i,m]["history"][:hits[m][i]["nfe"]] for i in ii]
        net_seconds.append(mean(sum(r["net_ms"] for r in pref)/1000 for pref in prefixes))
        assert not any(r["rejected"] for i in ii for r in raw[i,m]["history"])
    for i in ii:
        psnr_dif.append(raw[i,"mdph"]["history"][-1]["psnr"]-raw[i,"cap2"]["history"][-1]["psnr"])
    print("MRI mdph-cap2: NFE %",100*(11.2/11.6-1),"time %",100*(seconds[0].mean()/seconds[1].mean()-1),
          "slower",int((dif>0).sum()),"network means",net_seconds,"dB",mean(psnr_dif),
          "dB wins",sum(d>0 for d in psnr_dif))
    assert round(float(seconds[0].mean()),2)==3.61 and round(float(seconds[1].mean()),2)==3.07
    assert round(mean(psnr_dif),3)==.037


def reanalyze_blur(registry):
    items={(r["index"],r["method"]):r for r in read_jsonl(registry/"final_split.jsonl")}
    ids=sorted({key[0] for key in items})
    assert len(ids)==26
    model_pair=("hybrid","hybrid2")
    left,right=([items[i,m] for i in ids] for m in model_pair)
    for r,s in zip(left,right):
        assert all(r[k]==s[k] for k in ("index","seed","sigma","prior","lam","limit","nfe","status"))
        assert r["nfe"]==12 and r["status"]=="budget"
    diff=np.array([r["psnr"]-s["psnr"] for r,s in zip(left,right)])
    # Descriptive paired bootstrap, not a statement about model generality.
    means=np.random.default_rng(1066).choice(diff,(100000,len(diff))).mean(axis=1)
    print(f"Blur: N={len(diff)}, wins={(diff>0).sum()}, mean={diff.mean():.7f}, median={np.median(diff):.7f}, "
          f"min={diff.min():.7f}, max={diff.max():.7f}, percentile interval={np.quantile(means,[.025,.975])}")
    assert np.sum(diff>0)==21 and np.round(diff.mean(),3)==.020


def reanalyze_probes(registry, output):
    all_rows=[]
    for name in ("probes","probe_fp64","probe_stress","probe_stress_fp64",
                 "probe_operating","probe_operating_fp64"):
        data=json.loads((registry/(name+".json")).read_text())
        source_rows=[]
        for record in data["rows"]:
            pair_rows=[]
            for direction, group in record["pairs"].items():
                for p in group:
                    slope=p["rayleigh"]
                    gain=p["gain"]
                    assert np.isclose(p["firm_margin"],slope-gain**2,rtol=1e-8,atol=1e-10)
                    assert abs(slope)<=gain+1e-9
                    residual_gain=np.sqrt(max(0.,1-2*slope+gain**2))
                    pair_rows.append((residual_gain,direction,p["radius_inf"],slope,gain))
            witness=max(pair_rows)
            metrics=record["conservative_pairs"]
            source_rows.append(dict(source=name, model=record["name"], dtype=data["dtype"], sigma=record["sigma"],
                                    slope=metrics["rayleigh"], gain=metrics["gain"], firm=metrics["firm_margin"],
                                    residual_max=float(witness[0]), direction=witness[1], h=witness[2],
                                    same_pair_slope=witness[3],same_pair_gain=witness[4]))
        print(name,data["dtype"],len(source_rows),sum(r["slope"]<0 for r in source_rows),
              sum(r["residual_max"]>1 for r in source_rows))
        all_rows+=source_rows
    nom=[r for r in all_rows if r["source"]=="probe_fp64"]
    assert len(nom)==11 and sum(r["residual_max"]>1 for r in nom)==7
    assert all(r["gain"]>1 and r["firm"]<0 for r in nom)
    for r in all_rows:
        if r["source"] in {"probe_fp64","probe_operating_fp64","probe_stress_fp64"}:
            print(r["source"],r["model"],f"{r['sigma']:.4f}",f"{r['residual_max']:.6f}",r["direction"],r["h"])
    if output:
        import csv
        with output.open("w",newline="") as file:
            writer=csv.DictWriter(file,fieldnames=list(all_rows[0]),lineterminator='\n')
            writer.writeheader()
            writer.writerows(all_rows)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pnp-results",type=Path)
    parser.add_argument("--probe-csv",type=Path)
    args=parser.parse_args()
    verify_algorithms()
    verify_circle()
    verify_pnp_counterexample()
    if args.pnp_results is not None:
        reanalyze_mri(args.pnp_results)
        reanalyze_blur(args.pnp_results)
        reanalyze_probes(args.pnp_results,args.probe_csv)
