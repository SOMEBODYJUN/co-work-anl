"""Prepare baseline and temporary seeded copies for a blind audit replay."""
import argparse
import json
from pathlib import Path
import random
import shutil

CAGE = Path(__file__).resolve().parents[4]
SOURCES = (
    "docs/review/audit/cases/receipts.mjs", "ui/src/quit.js", "ui/src/mobile-cli/services.mjs",
    "ui/src/mobile-cli/transport.mjs", "ui/src/session-poll.mjs", "ui/src/error-message.mjs", "ui/package.json",
)
MUTATIONS = (
    ("MUT-01", "ui/src/quit.js", "      await exit();\n      return true;", "      return true;", "L-01.control"),
    ("MUT-02", "ui/src/mobile-cli/services.mjs", '      return await post("/files/upload/finish", { id, sha256 }, { signal });',
     "      return { size: data.length };", "F-07.control"),
)


def prepare(root):
    variants = [None, *MUTATIONS]
    random.SystemRandom().shuffle(variants)
    manifest = {}
    root.mkdir(mode=0o700)
    for i, mutation in enumerate(variants, 1):
        variant = f"sample-{i}"
        target = root / variant
        for name in SOURCES:
            dest = target / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(CAGE / name, dest)
        manifest[variant] = {"seed": None}
        if mutation is not None:
            seed, name, before, after, check = mutation
            path = target / name
            original = path.read_text(encoding="utf-8")
            if original.count(before) != 1:
                raise ValueError(f"Mutation anchor for {seed} changed in {name}")
            path.write_text(original.replace(before, after, 1), encoding="utf-8")
            manifest[variant] = {"seed": seed, "source": name, "expected_new_failure": check}
    return manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path, help="new scratch directory outside the repository")
    root = parser.parse_args().destination.resolve()
    if root.is_relative_to(CAGE.parent):
        parser.error("Use a scratch directory outside the repository")
    try:
        print(json.dumps(prepare(root), indent=2))
    except (OSError, ValueError) as error:
        parser.exit(2, f"{error}\n")


if __name__ == "__main__":
    main()
