"""Compare synthetic Git histories sent only to fresh local bare repositories.

The marker is artificial. The observation concerns Git reachability, not a test of
an agent/v1 implementation, a real release, or the project's existing history.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory

SYSTEM = Path(__file__).resolve().parents[1]
PRIVATE = SYSTEM.parents[1] / ".state/agent-system-reassessment/history-probes"
BASELINE = SYSTEM / "evidence/history-projection.json"
MARKER = "RTEST7-SYNTHETIC-ONLY"


def probe(directory: Path) -> dict:
    # No inherited Git dirs, hooks, credentials, proxy, or configuration.
    template = directory / "empty-template"
    template.mkdir()
    env = {
        "PATH": os.environ["PATH"], "LC_ALL": "C",
        "GIT_ALLOW_PROTOCOL": "file", "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull, "GIT_TERMINAL_PROMPT": "0",
        "GIT_TEMPLATE_DIR": str(template), "GIT_CEILING_DIRECTORIES": str(directory),
    }
    for role in ("AUTHOR", "COMMITTER"):
        env[f"GIT_{role}_NAME"] = "Sample"
        env[f"GIT_{role}_EMAIL"] = "sample@example.invalid"
        env[f"GIT_{role}_DATE"] = "2001-01-01T00:00:00+0000"

    def git(cwd: Path, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=cwd, env=env, stdin=subprocess.DEVNULL,
            capture_output=True, text=True, check=True, timeout=20,
        ).stdout.strip()

    def init(name: str, *flags: str) -> Path:
        path = directory / name
        path.mkdir()
        git(path, "init", "-q", "--initial-branch=sample", "--object-format=sha1", *flags)
        return path

    src = init("source")
    (src / "clean.txt").write_bytes(b"public-data\n")
    git(src, "add", "clean.txt")
    git(src, "commit", "-q", "-m", "baseline")
    base = git(src, "rev-parse", "HEAD")
    (src / "hidden.txt").write_bytes((MARKER + "\n").encode())
    git(src, "add", "hidden.txt")
    git(src, "commit", "-q", "-m", "private intermediate")
    git(src, "rm", "-q", "hidden.txt")
    (src / "clean.txt").write_bytes(b"public-data\nmore public data\n")
    git(src, "add", "clean.txt")
    git(src, "commit", "-q", "-m", "candidate")
    tree = git(src, "rev-parse", "HEAD^{tree}")
    candidates = {
        "deleted_in_tip": git(src, "rev-parse", "HEAD"),
        "message_only": git(src, "commit-tree", tree, "-p", base, "-m", MARKER),
        "clean_projection": git(src, "commit-tree", tree, "-p", base, "-m", "standalone projection"),
    }

    def matching_files(repo: Path, commit: str) -> int:
        paths = git(repo, "ls-tree", "-r", "--name-only", commit).splitlines()
        return sum(MARKER in git(repo, "show", f"{commit}:{name}") for name in paths)

    observations = {}
    for name, commit in candidates.items():
        dest = init(name + ".git", "--bare")
        git(src, "push", "-q", str(dest), commit + ":refs/heads/sample")
        commits = git(dest, "rev-list", "HEAD").splitlines()
        if git(dest, "rev-parse", "HEAD") != commit or base not in commits:
            raise RuntimeError("Recipient did not get the intended candidate and base.")
        observations[name] = {
            "head": commit,
            "tree": git(dest, "rev-parse", "HEAD^{tree}"),
            "commits": len(commits),
            "head_file_hits": matching_files(dest, "HEAD"),
            "reachable_file_hits": sum(matching_files(dest, c) for c in commits),
            "commit_metadata_hits": sum(MARKER in git(dest, "cat-file", "commit", c) for c in commits),
        }
    return {
        "scope": "Synthetic local Git reachability only. No agent/v1 acceptance or real release.",
        "method": "executable_probe", "transport": "file", "marker": MARKER,
        "probe_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "base": base, "cases": observations,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare the local observations with saved evidence")
    args = parser.parse_args()
    if PRIVATE.resolve() != PRIVATE:
        raise RuntimeError("Expected a local, unlinked scratch directory.")
    PRIVATE.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=PRIVATE) as tmp:
        observed = probe(Path(tmp))
    if args.check:
        if observed != json.loads(BASELINE.read_text(encoding="utf-8")):
            raise SystemExit("Evidence differs. Run without --check to inspect the new observations.")
        print("Local Git behavior reproduced. No agent/v1 acceptance implied.")
    else:
        print(json.dumps(observed, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
