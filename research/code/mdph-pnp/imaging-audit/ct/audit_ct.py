"""Offline numeric checks and equal-weight per-phantom summary for delivered CSV/NPZ pairs."""
import csv
import argparse
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parent
CASES = ["01a","01b","01c"]
PRIMARY = ["adaptive","cap2","drs1.8","drs2.0","drs1.6","aa5-1.6","guard2.2",
           "guard2.5","hybrid","hybrid2","aa5"]
EXTRA = ["hqs","drs1.0","noguard"]
LONG = ["adaptive","cap2","drs1.8","drs2.0","aa5-1.6","guard2.2"]


def load(folder, cases, methods, nfe):
    series={}
    for case in cases:
        with open(folder/f"{case}.csv", newline="") as f:
            rows=list(csv.DictReader(f))
        assert len(rows)==nfe*len(methods) and {r["method"] for r in rows}==set(methods)
        img=np.load(folder/f"{case}.npz",allow_pickle=False)
        np.testing.assert_allclose(img["angles_deg"],np.arange(0,91,3))
        np.testing.assert_allclose(img["held_angles_deg"],np.arange(105,166,5))
        ref=img["reference"]
        assert ref.shape == (128,128) and img["projections"].shape==(31,560)
        for method in methods:
            traj=[r for r in rows if r["method"]==method]
            series[case,method]=traj
            assert [int(r["nfe"]) for r in traj]==list(range(1,nfe+1))
            assert all(r["case"]==case and r["status"]=="budget" for r in traj)
            assert max(float(r["cg_rel"]) for r in traj)<.005
            assert max(float(r["adjoint_error"]) for r in traj)<1e-12
            if method in ("cap2","hybrid2"):
                assert max(float(r["alpha"] or 0) for r in traj)<=2
            if method=="adaptive":
                used=[float(r["alpha"]) for r,s in zip(traj[:-1],traj[1:])
                      if r["alpha"] and s["rejected"]=="False"]
                assert int(traj[-1]["checked"])==len(used)
                assert int(traj[-1]["over2"])==sum(a>2 for a in used)
            z=img[method].astype(float)
            assert z.shape==ref.shape and np.isfinite(z).all()
            psnr=-10*np.log10(np.mean((z.clip(0,1)-ref)**2))
            np.testing.assert_allclose(psnr,float(traj[-1]["psnr"]),rtol=1e-10)
            roi=np.hypot(*(np.indices(z.shape)-63.5))<51.2
            a=(z<.4) & roi
            b=(~img["segmentation"]) & roi
            dice=2*(a&b).sum()/max(1,a.sum()+b.sum())
            np.testing.assert_allclose(dice,float(traj[-1]["void_dice"]),rtol=1e-10)
            if method=="hqs":
                np.testing.assert_allclose([float(r["lam"]) for r in traj],np.geomspace(100,64,nfe))
        img.close()
    return series


def summarize(series, cases, methods):
    fields=("psnr","ssim","held_rel","observed_rel","void_dice","rmse_unclipped")
    print("method",*fields,"rejected","max_cg",sep=",")
    for m in methods:
        last=[series[c,m][-1] for c in cases]
        all_rows=[r for c in cases for r in series[c,m]]
        means=[np.mean([float(x[key]) for x in last]) for key in fields]
        print(m,*(f"{v:.7f}" for v in means),
              sum(r["rejected"]=="True" for r in all_rows),
              f'{max(float(r["cg_rel"]) for r in all_rows):.7f}',sep=",")


def main(base):
    series=load(base/"results",CASES,PRIMARY,8)
    series.update(load(base/"supplement",CASES,EXTRA,8))
    long=load(base/"extension16",["01c"],LONG,16)
    for m in LONG:
        for left,right in zip(series["01c",m],long["01c",m][:8]):
            for field in ("psnr","ssim","held_rel","residual","cg_rel"):
                np.testing.assert_allclose(float(left[field]),float(right[field]),rtol=2e-5)
    print("Eight calls per scan, three phantoms")
    summarize(series,CASES,PRIMARY+EXTRA)
    print("Sixteen calls, 01c only")
    summarize(long,["01c"],LONG)
    for c in CASES:
        a=series[c,"adaptive"][-1]
        print(c,"over2/checked",a["over2"],a["checked"],"init",a["init_psnr"],a["init_held"])
        print("adaptive PSNR differences",{
            m:round(float(a["psnr"])-float(series[c,m][-1]["psnr"]),4)
            for m in ("cap2","drs1.8","drs2.0","aa5-1.6","hqs")})


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--base",type=Path,default=ROOT)
    main(parser.parse_args().base)
