"""Out-of-sample two-stage screen, accumulated per-stage CPU kernel medians."""
import csv
import io
import sys
import subprocess
from contact_host import BIN, TOL, hand_cases
from polish import lib,audit
import numpy as np

def run(case, repeats, out):
    label,seed,k,W,b,buf=case
    W=np.asfortranarray(W)
    mu=np.ones(len(b)//3)
    tau=1/np.median(np.diag(W)[::3])
    stats=np.empty(6)
    x=np.empty_like(b)
    data={}
    def record(method, result, routed=0):
        out.writerow([label,seed,k,len(mu),method,routed,*result])
    for budget in (30,40):
        cmd=[BIN,'--import','1',str(tau),str(budget),str(repeats),str(TOL),str(seed)]
        for r in csv.DictReader(io.StringIO(subprocess.check_output(cmd,text=True,input=buf))):
            if r['method'] not in ('IAA5','Safe','SOR14','PIAA2','AA5','PGS'):continue
            sol=[float(r['natural']),float(r['penetration']),int(r['it']),float(r['us'])]
            data[budget,r['method']]=sol
            if budget==40:record(r['method'],sol)
    for mode,name in enumerate(['Origin','Nearest','Sweep']):
        for budget in (10,40):
            times=[lib.polish(len(b),W,b,mu,budget,mode,x,stats) for _ in range(repeats)]
            err,closing,cone=audit(W,b,x,mu)
            assert np.isclose(err,stats[0],atol=1e-9,rtol=1e-6)
            init=[err,closing,int(stats[1]),np.median(times)]
            record(name+str(budget),init)
            if budget!=10:continue
            for fallback in ['IAA5','Safe','PIAA2','SOR14']:
                more=err>TOL
                result=init
                if more:
                    alt=data[30,fallback]
                    result=[*(alt[:2] if alt[0]<err else init[:2]),init[2]+alt[2],init[3]+alt[3]]
                assert result[2]<=40
                record(name+'+'+fallback,result,int(more))

if __name__=='__main__':
    out=csv.writer(sys.stdout,lineterminator='\n')
    out.writerow('scene seed frame nc method routed natural closing calls us'.split())
    for case in hand_cases(range(12,28)):
        run(case,int(sys.argv[1]),out)
        sys.stdout.flush()
