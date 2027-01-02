#!/usr/bin/env python3
"""Repository entry point for the Minecraft Java cloud workstation."""
from pathlib import Path
import runpy
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent / "minecraft/tools"))
runpy.run_path(str(Path(__file__).resolve().parent / "minecraft/tools/workstation.py"), run_name="__main__")
