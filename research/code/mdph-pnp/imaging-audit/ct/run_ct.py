"""Frozen HTC2022 01a/b/c geometry. Only selected limited views enter the solve."""
import argparse
import csv
from pathlib import Path
import sys
import numpy as np
import torch
from mdph_pnp.denoisers import load_denoiser
from fanbeam import FanBeam, DiscStart, block_average, archive, read_scan

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent/"shared"))
from protocol import run, metric, count_applied

OBJECTS = ("01a", "01b", "01c")
METHODS = ("adaptive", "cap2", "drs1.8", "drs2.0", "drs1.6", "aa5-1.6",
           "guard2.2", "guard2.5", "hybrid", "hybrid2", "aa5")
SUPPLEMENT = ('hqs', 'drs1.0', 'noguard')
LAM = 64.
SIGMA = .12
VIEWS = 31
STEPS = 8


class CheckedDisc(DiscStart):
    """Retain a normal-equation residual after each fixed-budget warm CG."""
    def prox(self, z, y, lam, warm=None):
        u = super().prox(z, y, lam, warm=warm)
        self.errors.append(self.prox_error(u,z,y,lam))
        return u


def experiment(path, name, net, out, methods, steps):
    t, proj, dso, xref, seg = read_scan(path, name, views=VIEWS)
    assert np.allclose(np.rad2deg(t), np.arange(0,91,3))
    op = CheckedDisc(t, dso)
    y = op.data(proj)
    ref = block_average(xref).clip(0., 1.)
    labels = block_average(seg) >= .5
    off_t, off_proj, off_dso, _, _ = read_scan(path, name, views=13,
                                                start=105, span=60, official=False)
    assert not np.intersect1d(t,off_t).size
    off = FanBeam(off_t, off_dso)
    held = off.data(off_proj)
    center = np.indices(ref.shape) - (op.size-1)/2
    roi = np.hypot(*center)<.40*op.size
    void = (~labels) & roi

    generator = torch.Generator().manual_seed(274)
    a = torch.randn(op.image_shape, generator=generator, dtype=torch.float64)
    b = torch.randn(op.measurement_shape, generator=generator, dtype=torch.float64)
    err = float(((op.forward(a)*b).sum()-(a*op.adjoint(b)).sum()).abs()/(a.norm()*b.norm()))
    assert err < 1e-12

    def scores(z):
        image = z.numpy().astype(np.float64)
        pred = (image < .40) & roi
        dice = 2*np.sum(pred & void)/max(1,int(pred.sum())+int(void.sum()))
        return dict(**metric(image,ref), void_dice=float(dice),
                    observed_rel=float((op.forward(z)-y).norm()/y.norm()),
                    held_rel=float((off.forward(z)-held).norm()/held.norm()))

    init = op.init(y)
    images = dict(reference=ref, initial=init.numpy(), segmentation=labels,
                  projections=proj, angles_deg=np.rad2deg(t), held_angles_deg=np.rad2deg(off_t))
    base = scores(init)
    header = dict(case=name, views=len(t), size=op.size, prior="drunet", cg=op.cg_steps,
                  adjoint_error=err, init_psnr=base["psnr"], init_held=base["held_rel"],
                  init_void_dice=base["void_dice"])
    records = []
    for method in methods:
        op.errors=[]
        # Match the final nominal data weight; the HQS solver rescales lambda.
        weight = LAM*(.01/SIGMA)**2 if method=="hqs" else LAM
        result = run(op, net, y, method, lam=weight, sigma=SIGMA, noise=.01,
                     steps=steps, save=range(1,steps+1))
        assert len(op.errors)==result.nfe
        for step, info in enumerate(result.history,1):
            x = result.snapshots[step]
            cnt, valid = count_applied(result,step,method)
            records.append(dict(**header, method=method, status=result.status, **info,
                                cg_rel=op.errors[step-1], over2=cnt, checked=valid, **scores(x)))
        if len(result.history) < steps:
            print(f"Early termination {method} at {result.nfe}", flush=True)
        else:
            images[method] = result.x.numpy()
        print(name, method, result.status, result.nfe,
              *(f"{records[-1][key]:.5f}" for key in ("psnr","ssim","held_rel","void_dice")),
              f"{result.elapsed_ms:.0f}ms", flush=True)
        with open(out/f"{name}.csv","w",newline="") as handle:
            writer=csv.DictWriter(handle,fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
        np.savez_compressed(out/f"{name}.npz", **images)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--data",type=Path,default=ROOT)
    parser.add_argument("--out",type=Path,default=ROOT/"results")
    parser.add_argument("--cache",type=Path,default=ROOT.parent/"weights")
    parser.add_argument("--threads",type=int,default=2)
    parser.add_argument("--steps",type=int,default=STEPS)
    parser.add_argument("--objects",nargs="+",choices=OBJECTS,default=OBJECTS)
    parser.add_argument("--methods",nargs="+",choices=METHODS+SUPPLEMENT,default=METHODS)
    args=parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    if any((args.out/f"{n}.{ext}").exists() for n in args.objects for ext in ("csv", "npz")):
        raise FileExistsError("Select a fresh --out directory")
    torch.set_num_threads(args.threads)
    net = load_denoiser("drunet",args.cache)
    with torch.inference_mode():
        net(torch.full((128,128),.5),SIGMA)
    path=archive(args.data,"test")
    for name in args.objects:
        experiment(path, name, net, args.out,args.methods,args.steps)


if __name__=="__main__":
    main()
