"""Paired ablation. Only the bound and the acceptance guard change."""
import csv
from time import perf_counter
import numpy as np
from bench import prepare, reference, physical

with open('caps.csv','w') as stream:
    out=csv.writer(stream,lineterminator='\n')
    out.writerow('scene seed budget cap guard steps high rollback natural closing'.split())
    for scene,n,tau in [('grasp',4096,1600),('stack',128,1600),('slip',128,4)]:
        data = prepare(scene,n,n,tau)
        for budget in (40,2000):
            for cap,guard in [(1,0),(2,1),(3.5,1),(16,1),(16,0)]:
                t=perf_counter()
                x,stats=reference(data,budget,1e-5,cap>1,cap,guard)
                wall=perf_counter()-t
                errors=physical(data[1],data[3],x)
                np.testing.assert_allclose(errors['natural'],stats[:,3],rtol=1e-7,atol=1e-10)
                assert np.isfinite(stats).all()
                for i,r in enumerate(stats):
                    out.writerow([scene,i+6,budget,cap,guard,*map(int,r[:3]),r[3],errors['penetration'][i]])
                print(scene,budget,cap,guard,int((stats[:,3]<=1e-5).sum()),int(stats[:,0].sum()),int(stats[:,2].sum()),max(stats[:,3]),round(wall,3),flush=True)
