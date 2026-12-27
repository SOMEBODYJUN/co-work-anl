"""Package the exploration and the original geometric definitions for review."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / "research/runs/RUN-20261227-mdph-mother-object"
CODE = Path(__file__).resolve().parent
OUTPUT = RUN / "MDPH_mother_object_review.zip"


def main():
    selected = [
        RUN / "SPEC.md", RUN / "DECISION.md", RUN / "artifacts/checks.json",
        *sorted((RUN / "reports").glob("*.md")),
        *sorted(CODE.rglob("*.py")), CODE / "README.md",
        CODE / "explorer_c/results.json",
        ROOT / "research/topics/common_structure/ppa_distance_profile.md",
        ROOT / "research/topics/multidimensional_mdph/simplex_master.md",
        ROOT / "research/topics/multidimensional_mdph/curvature_obstructions.md",
    ]
    if len(selected) != len(set(selected)):
        raise ValueError("Duplicate review member")
    with ZipFile(OUTPUT, "w", compression=ZIP_DEFLATED) as archive:
        for path in selected:
            data = path.read_bytes()
            info = ZipInfo(path.relative_to(ROOT).as_posix(), (2026, 12, 27, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data)
    with ZipFile(OUTPUT) as archive:
        assert archive.testzip() is None
        for path in selected:
            assert archive.read(path.relative_to(ROOT).as_posix()) == path.read_bytes()
    print(f"{len(selected)} members; {OUTPUT.stat().st_size} bytes")
    print(hashlib.sha256(OUTPUT.read_bytes()).hexdigest())


if __name__ == "__main__":
    main()
