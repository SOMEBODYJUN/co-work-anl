#!/usr/bin/env python3
"""Assemble DG-C's three first-read proposals without changing their source maps."""

from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
RANGES = ((45, 52, "rebuild-045-052"),
          (53, 60, "rebuild-053-060"),
          (61, 67, "rebuild-061-067"))
LINK = re.compile(r"(\]\()([^\n)]+)(\))")
PAGE = re.compile(r"^## (?:物理页|第)\s*(\d+)\s*(?:页)?\s*$", re.M)
HEADING = re.compile(r"^(#{1,4})(\s+)", re.M)


def read_segment(first: int, last: int, agent: str, filename: str) -> str:
    directory = ROOT / "agents" / agent
    source = directory / filename
    content = source.read_text(encoding="utf-8")
    if filename == "source-transcript.md":
        found = [int(n) for n in PAGE.findall(content)]
        if found != list(range(first, last + 1)):
            raise ValueError(f"{source}: page sequence {found}")
    elif not content.strip():
        raise ValueError(f"{source}: empty study notes")

    def relocate(match: re.Match[str]) -> str:
        target = match.group(2)
        if target.startswith(("#", "/", "http://", "https://", "data:", "mailto:")):
            return match.group(0)
        path = target.split("#", 1)[0]
        if not (directory / path).exists():
            raise ValueError(f"{source}: missing linked file {path}")
        return f"{match.group(1)}agents/{agent}/{target}{match.group(3)}"

    content = LINK.sub(relocate, content)
    content = HEADING.sub(lambda m: "#" * (len(m.group(1)) + 2) + m.group(2), content)
    return f"\n## 物理页 {first}–{last}\n\n" + content.rstrip() + "\n"


def main() -> None:
    for filename, title in (
        ("source-transcript.md", "微分几何 · 物理页 45–67 原序转写（首读提议稿）"),
        ("study-notes.md", "微分几何 · 物理页 45–67 复习稿（首读提议稿）"),
    ):
        preface = (f"# {title}\n\n"
                   "协调 RUN `notes-86e9d9c07ea94a6f`。下文依 45–52、53–60、61–67 三个实际首读小段拼接；"
                   "各小段的逐单元映射和证据保持在 `agents/rebuild-*/` 原目录。"
                   "此阅读稿尚未通过全稿独立二读或终审。\n\n")
        (ROOT / filename).write_text(
            preface + "\n".join(read_segment(*part, filename) for part in RANGES),
            encoding="utf-8")


if __name__ == "__main__":
    main()
