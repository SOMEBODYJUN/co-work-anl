#!/usr/bin/env python3
"""Host-operated Minecraft production. Run from a checkout opened with work.py."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT / "minecraft/agent-system/runtime"), str(ROOT / "minecraft/tools")]

if __name__ == "__main__":
    from production import main

    main()
