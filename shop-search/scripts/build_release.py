"""Build source, workflow, local plugin, wheel, and deployment bundle from one commit."""

import argparse
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import tomllib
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
    dirty = subprocess.check_output(
        ["git", "status", "--porcelain", "--untracked-files=all", "--", "shop-search"],
        cwd=repository, text=True,
    )
    if dirty:
        parser.error("Commit all Shop Search changes before building; releases use HEAD, not local drafts.")
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repository, text=True).strip()
    archive = subprocess.check_output(
        ["git", "archive", "--format=zip", "--prefix=shop-search/", "HEAD:shop-search"],
        cwd=repository,
    )
    with ZipFile(io.BytesIO(archive)) as source:
        canonical = source.read("shop-search/plugins/shop-search/skills/shop-search/SKILL.md").decode().split("---", 2)[2].lstrip()
        if source.read("shop-search/src/shop_search/data/workflow.md").decode() != canonical:
            parser.error("Packaged workflow differs from the canonical Skill body; sync and commit both.")
        version = tomllib.loads(source.read("shop-search/pyproject.toml").decode())["project"]["version"]
        stem = f"shop-search-{version}"
        source_zip = output / f"{stem}-source.zip"
        source_zip.write_bytes(archive)
        plugin_zip = output / f"{stem}-plugin.zip"
        prefix = "shop-search/plugins/shop-search/"
        with ZipFile(plugin_zip, "w", ZIP_DEFLATED) as plugin:
            for name in source.namelist():
                if name.startswith(prefix) and not name.endswith("/"):
                    plugin.writestr(name.removeprefix(prefix), source.read(name))
        workflow = output / "SHOP_SEARCH_WORKFLOW.md"
        workflow.write_bytes(source.read(prefix + "skills/shop-search/SKILL.md"))
        deployment = {
            "START.md": source.read("shop-search/deployment/START.md"),
            **{
                name: source.read(f"shop-search/{name}")
                for name in ("deployment/searxng.py", "deployment/http_client.py", "docs/deployment.md",
                             "docs/external-api.md", "docs/model-client.md")
            },
        }
        with TemporaryDirectory(prefix="shop-search-build-", dir=output) as directory:
            source.extractall(directory)
            subprocess.run(
                [sys.executable, "-m", "pip", "wheel", "--no-deps", "--no-build-isolation", "--wheel-dir",
                 str(output), str(Path(directory) / "shop-search")], check=True,
            )
    wheel = output / f"shop_search-{version}-py3-none-any.whl"
    artifacts = [source_zip, plugin_zip, workflow, wheel]
    manifest = output / f"{stem}-manifest.json"
    manifest.write_text(json.dumps({
        "version": version, "git_commit": commit,
        "artifacts": {
            **{p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in artifacts},
            **{name: hashlib.sha256(content).hexdigest() for name, content in deployment.items()},
        },
        "limitations": ["AI owns semantic judgments; successful tools do not verify conclusions.",
                        "Local plugin source is not a verified marketplace installation.",
                        "No Claude, DeepSeek or Work cloud account acceptance test performed."],
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    bundle = output / f"{stem}.zip"
    with ZipFile(bundle, "w", ZIP_DEFLATED) as packed:
        for path in [*artifacts, manifest]:
            packed.write(path, path.name)
        for name, content in deployment.items():
            packed.writestr(name, content)
    for path in [*artifacts, manifest, bundle]:
        print(path)


if __name__ == "__main__":
    main()
