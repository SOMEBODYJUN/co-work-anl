"""Restore three losslessly archived, immutable I28 source inputs on a new clone.

The source and its two studio snapshots have a frozen final blank line. Their
bytes are preserved in a compressed archive; no gate or old hash is changed.
Existing files are verified, never overwritten. Run from any working directory.
"""

from pathlib import Path
import hashlib
import json
import tarfile


def main():
    root = Path(__file__).resolve().parents[4]
    base = root / "research/workspaces/ultimate-boss1-20261129/records"
    record = json.loads((base / "round028_frozen_trailing_newline_transport.json").read_text())
    archive = root / record["archive"]["path"]
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == record["archive"]["sha256"]
    allowed = {member["path"]: member for member in record["members"]}
    with tarfile.open(archive, "r:gz") as stream:
        assert set(stream.getnames()) == set(allowed)
        for name, item in allowed.items():
            target = (root / name).resolve()
            assert target.is_relative_to(root)
            member = stream.getmember(name)
            assert member.isfile()
            raw = stream.extractfile(member).read()
            assert len(raw) == item["bytes"]
            assert hashlib.sha256(raw).hexdigest() == item["sha256"]
            if target.exists():
                assert target.is_file() and target.read_bytes() == raw, name
                print("verified", name)
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open("xb") as destination:
                    destination.write(raw)
                print("restored", name)


if __name__ == "__main__":
    main()
