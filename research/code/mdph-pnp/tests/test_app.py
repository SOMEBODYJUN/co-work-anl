"""Check the actual CLI, missing-reference behavior and mask round-tripping."""
from io import BytesIO
import json
from zipfile import ZipFile

import numpy as np
from PIL import Image
import pytest
import torch

from mdph_pnp.app.cli import main
from mdph_pnp.app.experiment import Config, compare, score
from mdph_pnp.app.inputs import acquire, read_gray, read_kspace


def png_bytes(shape=(32, 32)):
    buf = BytesIO()
    img = np.tile(np.linspace(0, 255, shape[1], dtype=np.uint8), (shape[0], 1))
    Image.fromarray(img).save(buf, format="PNG")
    return buf.getvalue()


def test_cli_output_and_no_overwrite(tmp_path):
    out = tmp_path / "sim.zip"
    command = ["run", "--source", "phantom", "--task", "mri4", "--size", "32",
               "--nfe", "3", "--out", str(out)]
    assert main(command) == 0
    with ZipFile(out) as z:
        meta = json.loads(z.read("run.json"))
        for name in ("dpir", "drs1.6", "mdph"):
            row = meta["metrics"][name]
            assert row["nfe"] == 3 and len(row["history"]) == 3
            assert "psnr_db" in row and "ssim" in row
            assert name + "_error.png" in z.namelist()
    with pytest.raises(SystemExit):
        main(command)


def test_real_observation_no_invented_scores(tmp_path):
    src = tmp_path / "blur.png"
    src.write_bytes(png_bytes())
    out = tmp_path / "run.zip"
    assert main(["run", "--source", "observed", "--input", str(src), "--nfe", "5",
                 "--out", str(out)]) == 0
    with ZipFile(out) as z:
        assert "reference.npy" not in z.namelist()
        assert not any("error.png" in name for name in z.namelist())
        assert "psnr_db" not in z.read("run.json").decode()


def test_reference_blindness():
    obs = acquire("reference", "blur", 32, .01, 13, "cpu", png_bytes())
    config = Config(budget=4)
    first = compare(obs, config)
    obs.reference = torch.ones_like(obs.reference)
    second = compare(obs, config)
    for name in ("mdph", "drs1.6", "dpir"):
        np.testing.assert_array_equal(first.images[name], second.images[name])
        a, b = (r.info["metrics"][name] for r in (first, second))
        assert a["psnr_db"] != b["psnr_db"]
        assert [h["alpha"] for h in a["history"]] == [h["alpha"] for h in b["history"]]


def test_custom_mask_keeps_zero_measurements():
    y = np.zeros((32, 32), dtype=np.complex64)
    y[0, 0] = 2
    mask = np.ones_like(y, dtype=bool)
    buf = BytesIO()
    np.savez_compressed(buf, y=y, mask=mask)
    obs = acquire("observed", "kspace", 256, .01, 42, "cpu", buf.getvalue())
    assert obs.reference is None and obs.operator.mask.all()
    assert obs.info["size"] == 32
    run = compare(obs, Config(budget=2))
    assert "psnr_db" not in run.info["metrics"]["mdph"]
    assert run.images["mdph"].shape == (32, 32)
    buf = BytesIO()
    np.save(buf, np.asfortranarray(y))
    _, inferred, origin = read_kspace(buf.getvalue())
    assert origin == "inferred_nonzero" and inferred.sum() == 1


def test_reject_ambiguous_input():
    with pytest.raises(ValueError):
        read_gray(png_bytes((32, 33)))
    for data in (np.zeros((32, 32)), np.ones((32, 31)), np.array(["unsafe"], dtype=object)):
        buf = BytesIO()
        np.save(buf, data)
        with pytest.raises(ValueError):
            read_kspace(buf.getvalue())
    assert score(np.ones((32, 32)), np.ones((32, 32)))["psnr_db"] == "infinity"


def test_hybrid_comparison_respects_separate_budgets():
    sample = acquire("phantom", "mri4", 32, .01, 13, "cpu")
    cfg = Config(budget=16, hybrid=True, adaptive_budget=12, hqs_lam=4., lam=16.)
    run = compare(sample, cfg)
    metrics = run.info["metrics"]
    assert 'mdph' not in metrics
    assert metrics['hybrid']['nfe'] == 12
    assert metrics['drs1.6']['nfe'] == 16
    assert metrics['dpir']['history'][-1]['lam'] == pytest.approx(36)
    with pytest.raises(ValueError):
        Config(budget=8, adaptive_budget=12)
