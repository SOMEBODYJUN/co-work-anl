"""Keep synthetic personal-data fixtures out of the release tree."""
from pathlib import Path
import tempfile


def private_temp(prefix="pp-"):
    base = Path(tempfile.gettempdir()).resolve()
    repo = Path(__file__).resolve().parents[1]
    # In restricted environments tempfile may fall back to the current directory.
    if base.is_relative_to(repo):
        base = repo / ".state"
        base.mkdir(exist_ok=True)
    return tempfile.TemporaryDirectory(prefix=prefix, dir=base)
