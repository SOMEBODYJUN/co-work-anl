"""Build the standalone, private author-learning ZIP from pinned inputs."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from download_bge import FILES as ENCODER_FILES

HERE = Path(__file__).resolve().parent
SOURCE_SHA = "eaf563f8bfa41e3c25fa17fc00b3a21e1412dfbcfbb0cfc390760c4d9f747105"
TOKEN_SHA = "446a9538cb6c348e3516120d7c08b09f57c36495e2acfffe59a5bf8b0cfb1a2d"
TOKEN_NAME = "fb374d419588a4632f3f557e76b4b70aebbca790"
MODULES = ("article_units.py", "author_context.py", "author_delivery.py", "author_study.py",
           "author_work.py", "download_bge.py", "native_genagents.py", "offline_runtime.py",
           "persona_product.py", "requirements.txt", "state_store.py", "upstream.lock.json")


def checked(path, expected):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != expected:
            raise ValueError(f"Input bytes differ from the pinned version: {path}")
    return path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    for name in ("archive", "encoder", "token-cache", "wheels", "output"):
        p.add_argument("--" + name, required=True, type=Path)
    args = p.parse_args()
    lock = json.loads((HERE / "upstream.lock.json").read_text())["projects"]["genagents"]
    sources = HERE / "upstream/genagents"
    files = {
        "articles.zip": checked(args.archive, SOURCE_SHA),
        f".runtime/tiktoken/{TOKEN_NAME}": checked(args.token_cache, TOKEN_SHA),
    }
    files.update({f"tools/author_clone/{name}": HERE / name for name in MODULES})
    files.update({f"tools/author_clone/upstream/genagents/{name}": checked(sources / name, sha)
                  for name, sha in lock["source_hashes"].items()})
    files.update({f".runtime/bge-small-zh/{name}": checked(args.encoder / name, sha)
                  for name, sha in ENCODER_FILES.items()})
    files[".runtime/bge-small-zh/LICENSE"] = args.encoder / "LICENSE"
    files.update({path.name: path for path in (HERE / "standalone").iterdir() if path.is_file()})
    wheels = sorted(args.wheels.glob("*.whl"))
    if not wheels:
        raise ValueError("Python wheels are required in the standalone ZIP")
    files.update({f"wheels/{path.name}": path for path in wheels})
    dirty = subprocess.check_output(
        ["git", "-C", str(HERE), "status", "--porcelain", "--", "."], text=True)
    if dirty.strip():
        raise ValueError("Commit the author source before building the release ZIP")
    commit = subprocess.check_output(["git", "-C", str(HERE), "rev-parse", "HEAD"], text=True).strip()
    build = {"source_git_commit": commit, "genagents_commit": lock["commit"], "article_zip_sha256": SOURCE_SHA,
             "article_count": 1508, "python_wheels": "CPython 3.12 Linux x86_64", "entry": "BOOTSTRAP.py"}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.output.with_suffix(".zip.part")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        z.writestr("BUILD.json", json.dumps(build, indent=2) + "\n")
        for name, path in sorted(files.items()):
            compression = zipfile.ZIP_STORED if name.endswith((".whl", ".zip")) else zipfile.ZIP_DEFLATED
            z.write(path, name, compress_type=compression)
    tmp.replace(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
