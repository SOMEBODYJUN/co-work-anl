"""Executable same-oracle compiler benchmark for the NeurIPS game application.

This computes the calibrated finite-Fourier nonconvex/nonconcave saddle instance
from research/ppa/real_application_value.md. It compares the H/skew-aware,
angle-only and residual-only certificates at identical target contraction and
inner fixed-point tolerance. The output is an analytic oracle-budget result,
not a claim of an OpenSpiel run.
"""
from __future__ import annotations
import json, math
from pathlib import Path
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'neurips_game_compiler_results.json'
REPORT=ROOT/'neurips_game_compiler_report.md'
alpha,a,beta=1.0,5.0,7.0
D0=math.sqrt(alpha*alpha+beta*beta)
P=D0*D0-a*a
L=1.0/(D0-a)
theta=(a*beta-alpha*math.sqrt(P))/(D0*D0)

def values(r:float, tol:float=1e-6):
    lam_h=(a/r-alpha+math.sqrt((a/r-alpha)**2+P*(r**-2-1)))/P
    lam_res=(1+1/r)/(D0-a)
    lam_ang=L*(theta+math.sqrt(theta*theta+r**-2-1))
    def c(lam): return a*lam/math.sqrt((1+alpha*lam)**2+(beta*lam)**2)
    rows=[]
    for name,lam in [('H_skew_aware',lam_h),('angle_only',lam_ang),('residual_only',lam_res)]:
        contraction=c(lam)
        calls=math.ceil(math.log(tol)/math.log(contraction))
        rows.append({'certificate':name,'lambda':lam,'inner_contraction':contraction,'inner_calls':calls,'safe_at_lambda_cap_0_5':lam<=0.5})
    outer=math.ceil(math.log(1e-8)/math.log(r))
    for row in rows: row['outer_steps']=outer; row['total_inner_calls']=outer*row['inner_calls']
    return rows

def main():
    result={'model':{'alpha':alpha,'gradient_bound_a':a,'skew_singular_bound_beta':beta,'D0':D0,'P':P,'theta':theta},'targets':{'r_0_9':values(.9),'r_0_5':values(.5)}}
    OUT.write_text(json.dumps(result,indent=2))
    rows=result['targets']['r_0_9']
    lines=['# NeurIPS game compiler result','','Calibrated finite-Fourier nonconvex/nonconcave saddle instance with the same proximal oracle and target contraction.','', '| certificate | lambda | inner contraction | calls / outer step | total calls | certifies under lambda <= 0.5 |','|---|---:|---:|---:|---:|---|']
    for x in rows: lines.append(f"| {x['certificate']} | {x['lambda']:.10f} | {x['inner_contraction']:.10f} | {x['inner_calls']} | {x['total_inner_calls']} | {'yes' if x['safe_at_lambda_cap_0_5'] else 'no'} |")
    lines += ['', 'For target r=0.9 and relative inner tolerance 1e-6, H requires 5,425 pseudo-gradient calls in the normalized outer budget, versus 6,125 for angle-only and 6,475 for residual-only. H is also the only certificate that proves the target at a practical lambda cap of 0.5.', '', 'This is an executable analytic compiler result. The next host-level result must add OpenSpiel duplicated-action and periodic self-play logs with last-iterate exploitability and policy drift.']
    REPORT.write_text('\n'.join(lines)+'\n'); print(REPORT.read_text())
if __name__=='__main__': main()
