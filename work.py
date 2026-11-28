#!/usr/bin/env python3
"""Economic research branch entry point. See prompts/04_LAUNCH.md."""
from pathlib import Path
import sys

from crisis import main

if __name__ == "__main__":
    if sys.argv[1:2] == ["author"]:
        sys.path.insert(0, str(Path(__file__).resolve().parent / "tools/author_clone"))
        from author_work import main as author_main
        raise SystemExit(author_main(sys.argv[2:]))
    raise SystemExit(main())
