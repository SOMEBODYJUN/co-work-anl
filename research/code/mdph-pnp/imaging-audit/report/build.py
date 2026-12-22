"""Build the offline Chinese viewer from completed imaging experiment outputs.

Run python report/build.py from the experiment directory. Requires NumPy.
Images are for display only. Metrics come from the full-precision experiment logs.
"""
import argparse
import base64
import csv
import json
import math
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
MOTION = ["psnr", "ssim", "rmse_unclipped", "range_fraction"]
CT = ["psnr", "ssim", "held_rel", "void_dice", "observed_rel", "rmse_unclipped", "range_fraction"]
SAR = ["gamma", "mae_db", "bias_db"]
SIM = ["psnr", "ssim", "center_psnr", "rmse_db", "outside"]


def read_csv(path):
    with path.open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def read_jsonl(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s.strip()]


def encode(a, scale=1.0):
    assert np.all(np.isfinite(a))
    return base64.b64encode(np.rint(255 * np.clip(a / scale, 0, 1)).astype(np.uint8).tobytes()).decode()


def normalize(row, columns, rejected=None, high=None):
    fields = {key: float(row[key]) for key in columns}
    return dict(**fields, case=row["case"], method=row.get("method", row.get("arm")),
                nfe=int(row["nfe"]), ms=float(row.get("elapsed_ms", row.get("wall_ms"))),
                status=row["status"], rollback=int(row.get("rollback", rejected or 0)),
                high=row.get("high", high))


def trajectories(rows, columns):
    nreject = defaultdict(int)
    nhigh = defaultdict(int)
    metrics = []
    for row in rows:
        key = row["case"], row["method"]
        rejected = row["rejected"] == "True"
        nreject[key] += rejected
        if row.get("over2"):
            h = int(row["over2"])
        elif row.get("trial_alpha"):
            nhigh[key] += int(not rejected and float(row["trial_alpha"]) > 2)
            h = nhigh[key]
        else:
            h = None
        if row["method"].startswith(("hybrid", "aa", "hqs", "dpir")):
            h = None
        metrics.append(normalize(row, columns, nreject[key], h))
    return metrics


def new_case(ref, group, border=0, mask=None):
    n = len(ref)
    assert ref.shape == (n, n)
    case = dict(n=n, border=border, ref=encode(ref), images={}, base={})
    if mask is None:
        mask = np.ones_like(ref, dtype=bool)
        if border:
            mask[:] = False
            mask[border:-border, border:-border] = True
    case["mask"] = encode(mask)
    peak = group["peak"]

    def add(key, source, row=None):
        x = np.asarray(source, dtype=np.float64)
        assert x.shape == ref.shape and np.all(np.isfinite(x))
        if group["kind"] not in ("sar", "sim"):
            x = np.clip(x, 0, 1)
        delta = x[mask] - ref[mask]
        if group["kind"] == "sar":
            gamma = np.mean(np.expm1(-10*delta) + 10*delta)
            if row is not None:
                np.testing.assert_allclose(row["gamma"], gamma, atol=2e-7)
            diff = np.abs(x-ref) * 100/math.log(10)
        else:
            db = -10*np.log10(max(1e-14, np.mean(delta**2)))
            if row is not None:
                np.testing.assert_allclose(row["psnr"], db, atol=3e-5)
            diff = np.abs(x-ref)
        if key in case["images"]:
            raise ValueError(f"Duplicate image {key}")
        case["images"][key] = [encode(x), encode(diff, peak)]
    return case, add


def finish(group):
    rows = group["rows"]
    observed = {(r["case"], r["method"], r["nfe"]) for r in rows}
    if len(observed) != len(rows):
        raise ValueError(f"Duplicate metric {group['key']}")
    group["count"] = len({r["case"] for r in rows})
    group["steps"] = sorted({r["nfe"] for r in rows if r["method"] != "restormer"})
    for name, c in group["cases"].items():
        c["steps"] = sorted({int(k.split(":")[0]) for k in c["images"]
                             if ":" in k and not k.endswith(":restormer")})
        if not c["steps"]:
            raise ValueError(f"Missing final snapshots {name}")
        for key in c["images"]:
            if ":" in key:
                step, method = key.split(":")
                assert (name, method, int(step)) in observed
    print(group["key"], group["count"], "evaluated /", len(group["cases"]), "pictured /",
          len(rows), "records")
    return group


def motion(folder):
    paths = sorted(folder.glob("*.npz"))
    if not paths or folder.name in ("pilot", "diffpir"):
        return None
    records = read_jsonl(folder/"results.jsonl")
    if {r["case"] for r in records} != {path.stem for path in paths}:
        raise ValueError(f"Mismatch between image and metric cases in {folder}")
    first = records[0]
    n = int(first["size"])
    label = "原幅" if n == 255 else f"{n} 像素"
    prior = {"drunet": "DRUNet", "diffusion256": "扩散先验"}.get(first["prior"], first["prior"])
    degree = float(first["degree"])
    if prior == "扩散先验":
        label = "扩散先验"
    if not degree:
        label = f"未扰动核 · {n}"
    if folder.name == "low-lambda":
        label = "低 λ"
    model = f"核旋转 {degree:g}°" if degree else "核未旋转"
    group = dict(key=folder.name, kind="motion", label=f"去模糊 · {label}",
                 title="相机运动去模糊", tag=f"Levin  /  {prior}  /  {model}",
                 metrics=MOTION, cases={}, rows=[], peak=.20, horizon=int(first["budget"]))
    for path in paths:
        name = path.stem
        raw = [r for r in records if r["case"] == name]
        if not raw:
            raise ValueError(f"No matching log for {name}")
        for r in raw:
            for key in ("prior", "size", "degree", "budget"):
                assert r[key] == first[key]
        if folder.name == "low-lambda":
            # Same parameters won both grids, hence the explicit paired repeat is redundant.
            chosen = json.loads((folder/"selected.json").read_text())
            assert all(v["lam"] == 3.0 and v["sigma"] == .025 for v in chosen.values())
            for r in raw:
                if r["arm"] == "adaptive-same-cap2":
                    repeat = next(u for u in raw if u["arm"] == "cap2" and u["nfe"] == r["nfe"])
                    for field in MOTION:
                        np.testing.assert_allclose(r[field], repeat[field], atol=1e-5)
            raw = [r for r in raw if r["arm"] != "adaptive-same-cap2"]
        with np.load(path, allow_pickle=False) as f:
            c, add = new_case(f["ref"].astype(float), group, raw[0]["crop_border"])
            c["base"] = {"psnr": raw[0]["input_psnr"]}
            add("start", f["input"], c["base"])
            if folder.name == "diffusion" and (folder.parent/"diffpir"/path.name).exists():
                extra = folder.parent/"diffpir"
                diffusion = read_jsonl(extra/"results.jsonl")
                assert {r["seed"] for r in diffusion} == {0, 13, 71}
                assert {r["case"] for r in diffusion} == {name}
                group["diff"] = diffusion
                with np.load(extra/path.name, allow_pickle=False) as sample:
                    for key in ("input", "ref"):
                        np.testing.assert_array_equal(sample[key], f[key])
                    for row in diffusion:
                        if row["seed"] == 0:
                            step, method = row["nfe"], row["arm"]
                            add(f"{step}:{method}", sample[f"{method}_{step}"], row)
                            stat = normalize(row, MOTION)
                            stat["seed"] = 0
                            group["rows"].append(stat)
            for r in raw:
                method, step = r["arm"], r["nfe"]
                add(f"{step}:{method}", f[f"{method}_{step}"], r)
                group["rows"].append(normalize(r, MOTION))
        group["cases"][name] = c
    return finish(group)


def ct(folder, extension):
    sources = ["extension16"] if extension else ["results", "supplement"]
    nfe = 16 if extension else 8
    group = dict(key=f"ct{nfe}", kind="ct", label=f"扇束 CT · {nfe} 次",
                 title="有限角扇束 CT 重建", tag="HTC 2022  /  DRUNet  /  31 视角 · 90°",
                 metrics=CT, cases={}, rows=[], peak=.25, horizon=nfe)
    for p in sorted((folder/sources[0]).glob("*.npz")):
        name = p.stem
        with np.load(p, allow_pickle=False) as base:
            ref = base["reference"]
            c, add = new_case(ref, group)
            sino = base["projections"].reshape(31,140,4).mean(axis=2)
            c["sino"] = encode(sino, 2.5)
            start = base["initial"]
        for directory in sources:
            f = folder/directory/f"{name}.csv"
            raw = read_csv(f)
            result = trajectories(raw, CT)
            c["base"] = dict(psnr=float(raw[0]["init_psnr"]), held_rel=float(raw[0]["init_held"]),
                             void_dice=float(raw[0]["init_void_dice"]))
            with np.load(f.with_suffix(".npz"), allow_pickle=False) as img:
                np.testing.assert_array_equal(img["reference"], ref)
                np.testing.assert_array_equal(img["initial"], start)
                for r in result:
                    if r["nfe"] == nfe:
                        m = r["method"]
                        add(f"{nfe}:{m}", img[m], r)
            group["rows"].extend(result)
        add("start", start, c["base"])
        group["cases"][name] = c
    return finish(group) if group["cases"] else None


def sar(folder, simulation):
    suffix = "_sim" if simulation else ""
    kind, source, tile = ("sim", "sim", 0) if simulation else ("sar", "test", 1)
    metrics = SIM if simulation else SAR
    label = "模拟斑点" if simulation else "实测留出"
    group = dict(key=kind, kind=kind, label=f"SAR · {label}", title="雷达图像缺测条带恢复",
                 tag=f"SAR2SAR  /  DRUNet  /  {label}", metrics=metrics, cases={},
                 peak=.15 if simulation else 6, horizon=10)
    raw = read_csv(folder/f"{source}.csv")
    for r in raw:
        r["case"] = f"{r['scene']} · {r['tile']}"
    group["rows"] = trajectories(raw, metrics)
    for scene in sorted({r["scene"] for r in raw}):
        name = f"{scene} · {tile}"
        subset = [r for r in raw if r["case"] == name and int(r["nfe"]) == 10]
        with np.load(folder/"previews"/f"{scene}{suffix}.npz", allow_pickle=False) as img:
            known, score = img["known"], img["score"]
            assert not (known & score).any() and score.sum() == 1024
            ref = img["ref"] if simulation else np.zeros_like(img["y"], dtype=float)
            if not simulation:
                ref[score] = img["scored_observations"]
            c, add = new_case(ref, group, mask=None if simulation else score)
            c["known"] = encode(known)
            c["observed"] = encode(img["y"])
            c["base"] = {key:float(subset[0]["init_"+key]) for key in metrics if "init_"+key in subset[0]}
            add("start", img["init"], c["base"])
            for r in subset:
                add(f"10:{r['method']}", img[r["method"]], normalize(r, metrics))
            group["cases"][name] = c
    if not simulation and (folder/"probe.csv").exists():
        probes = [r for r in read_csv(folder/"probe.csv") if float(r["eps"]) == .001]
        group["probe"] = dict(n=len(probes), expanded=sum(float(r["observed_gain"]) > 1 for r in probes),
                              gain=float(np.median([float(r["observed_gain"]) for r in probes])))
    return finish(group)


def build(root, out):
    motion_dir = root/"motion-results"
    order = ["full", "holdout", "diffusion"]
    paths = sorted((f for f in motion_dir.iterdir() if f.is_dir()),
                   key=lambda f: (order.index(f.name) if f.name in order else len(order), f.name))
    groups = [motion(p) for p in paths]
    if (root/"ct").exists():
        groups += [ct(root/"ct", extension) for extension in (False, True)]
    if (root/"nonlinear").exists():
        groups += [sar(root/"nonlinear", simulation) for simulation in (False, True)]
    groups = list(filter(None, groups))
    if not groups:
        raise ValueError("No experiments found")
    assert len({g["key"] for g in groups}) == len(groups)
    names = [g["label"] for g in groups]
    for g in groups:
        if names.count(g["label"]) > 1:
            g["label"] += " · " + g["key"]
    data = json.dumps(groups, separators=(",", ":"), ensure_ascii=False, allow_nan=False)
    html = (HERE/"viewer.html").read_text(encoding="utf8").replace("/*DATA*/", data.replace("</", "<\\/"))
    out.write_text(html, encoding="utf8")
    print(f"{out.name}  {out.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root", type=Path, default=HERE.parent)
    p.add_argument("--out", type=Path, default=HERE/"MDPH-Imaging-Audit.html")
    args = p.parse_args()
    build(args.root, args.out)
