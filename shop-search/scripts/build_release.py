"""Build release ZIPs from the committed Shop Search tree and a core wheel."""

import argparse
import io
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_dir", type=Path)
    args = parser.parse_args()
    output = args.output_dir.resolve()
    output.mkdir(parents=True, exist_ok=True)
    project = Path(__file__).resolve().parents[1]
    repository = subprocess.check_output(
        ["git", "rev-parse", "--show-toplevel"], cwd=project, text=True,
    ).strip()
    archive = subprocess.check_output(
        ["git", "archive", "--format=zip", "--prefix=shop-search/", "HEAD:shop-search"],
        cwd=repository,
    )
    source_zip = output / "shop-search-0.1.0-source.zip"
    source_zip.write_bytes(archive)
    plugin_zip = output / "shop-search-0.1.0-plugin.zip"
    prefix = "shop-search/plugins/shop-search/"
    with ZipFile(io.BytesIO(archive)) as source, ZipFile(plugin_zip, "w", ZIP_DEFLATED) as plugin:
        for name in source.namelist():
            if name.startswith(prefix) and not name.endswith("/"):
                plugin.writestr(name.removeprefix(prefix), source.read(name))
    with TemporaryDirectory(prefix="shop-search-build-", dir=output) as directory:
        with ZipFile(source_zip) as source:
            source.extractall(directory)
        subprocess.run(
            [sys.executable, "-m", "pip", "wheel", "--no-deps", "--no-build-isolation", "--wheel-dir",
             str(output), str(Path(directory) / "shop-search")],
            check=True,
        )
    print(source_zip)
    print(plugin_zip)


if __name__ == "__main__":
    main()
