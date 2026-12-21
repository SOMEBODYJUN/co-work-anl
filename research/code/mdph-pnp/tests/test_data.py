"""Check split reproducibility and corruption handling without network downloads."""
import json

import pytest

from benchmarks import data


def test_references_independent():
    datasets = json.loads(data.MANIFEST.read_text(encoding="utf8"))["datasets"]
    for name, count in data.COUNTS.items():
        samples = datasets[name]["samples"]
        assert [x["index"] for x in samples] == list(range(count))
        assert len({x["sha256_f32le"] for x in samples}) == count
    assert len({x["patient_random_id"] for x in datasets["ct"]["samples"]}) == 16
    assert len({x["source"].split("-")[0] for x in datasets["mri"]["samples"]}) == 16


def test_offline_phantom_roundtrip(tmp_path):
    pytest.importorskip("skimage")
    data.prepare(tmp_path, "phantom")
    x = data.load(tmp_path, "phantom", 0, 64)
    assert x.shape == (64, 64)
    assert 0 <= x.min() and x.max() <= 1
    path = tmp_path / "references" / "phantom-00.npy"
    raw = path.read_bytes()
    path.write_bytes(raw[:-1] + bytes([raw[-1] ^ 1]))
    with pytest.raises(ValueError, match="hash mismatch"):
        data.load(tmp_path, "phantom", 0, 64)
    data.prepare(tmp_path, "phantom")
    assert (data.load(tmp_path, "phantom", 0, 64) == x).all()
