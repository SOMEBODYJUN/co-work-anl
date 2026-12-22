"""Exploratory sweep on teaching phantom ta. No 01-series solver outputs are used."""
import argparse
from pathlib import Path
import torch
from mdph_pnp.denoisers import load_denoiser
from mdph_pnp.solvers import MDPHPnPSolver
from fanbeam import archive, block_average, read_scan, FanBeam, DiscStart

ROOT = Path(__file__).resolve().parent


def pilot(start):
    torch.set_num_threads(2)
    net = load_denoiser("drunet", ROOT.parent / "weights")
    path = archive(ROOT, "teaching")
    if start == "disc":
        angles = (90,)
        params = [(32,.08), (64,.12)]
        init = DiscStart
    else:
        angles = (90,150)
        params = [(32,.08), (16,.04), (64,.12)]
        init = FanBeam
    for span in angles:
        t,proj,dso,xref,_ = read_scan(path, "ta", span=span)
        op = init(t, dso)
        y = op.data(proj)
        ref = torch.tensor(block_average(xref))
        for lam,sigma in params:
            for method in ("mdph", "aa5fixed", "drs1.8"):
                solver=MDPHPnPSolver(op,net,method=method,lam=lam,sigma=sigma)
                result=solver.solve(y,8,capture=range(1,9))
                alphas=[round(i["alpha"] or 0,2) for i in result.history]
                scores=[round(float(-10*torch.log10((z.clamp(0,1)-ref).square().mean())),3)
                        for z in result.snapshots.values()]
                print(span,lam,sigma,method,round(result.elapsed_ms),alphas,scores,flush=True)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--start",choices=["disc","fbp"],default="fbp")
    pilot(parser.parse_args().start)
