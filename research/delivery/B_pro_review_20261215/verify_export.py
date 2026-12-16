"""Verify an extracted review package using only the Python standard library."""
import csv
import hashlib
from pathlib import Path, PurePosixPath
import sys

root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent
with (root / "indexes/FILE_MANIFEST.csv").open(encoding="utf-8-sig", newline="") as stream:
    rows = list(csv.DictReader(stream))
seen = set()
git_checked = 0
for row in rows:
    relative = PurePosixPath(row["path"])
    assert not relative.is_absolute() and ".." not in relative.parts
    assert row["path"] not in seen
    seen.add(row["path"])
    file = root / row["path"]
    assert file.is_file() and not file.is_symlink(), row["path"]
    assert file.stat().st_size == int(row["bytes"]), row["path"]
    checksum = hashlib.sha256()
    git_hash = hashlib.sha1(b"blob " + str(file.stat().st_size).encode() + b"\0")
    with file.open("rb") as source:
        for block in iter(lambda: source.read(1024 * 1024), b""):
            checksum.update(block)
            git_hash.update(block)
    assert checksum.hexdigest() == row["sha256"], row["path"]
    if row.get("git_blob"):
        assert git_hash.hexdigest() == row["git_blob"], row["path"]
        git_checked += 1
actual = {p.relative_to(root).as_posix() for p in root.rglob("*") if p.is_file()}
excluded = {"indexes/FILE_MANIFEST.csv", "SHA256SUMS.txt"}
assert actual == seen | excluded, sorted(actual ^ (seen | excluded))
expected_sums = {line[66:]: line[:64] for line in (root / "SHA256SUMS.txt").read_text().splitlines()}
assert expected_sums == {row["path"]: row["sha256"] for row in rows}
print(f"PASS: {len(rows)} files, sizes and SHA-256; {git_checked} original Git blobs; no unlisted payload files.")
