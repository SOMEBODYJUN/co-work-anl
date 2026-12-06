"""Thin adapters that delegate execution to each upstream project's native API.

No analysis algorithm lives here. The bridge only supplies canonical files,
invokes the documented entry point, and records the upstream commit.
"""
from __future__ import annotations

import os
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UPSTREAM = ROOT / "integrations" / "upstream"


def commit(path: Path) -> str:
    return subprocess.check_output(["git", "-C", str(path), "rev-parse", "HEAD"], text=True).strip()


@dataclass(frozen=True)
class Adapter:
    name: str
    path: Path
    license: str
    required: tuple[str, ...]

    def check(self) -> dict:
        missing = [item for item in self.required if not (self.path / item).exists()]
        return {"tool": self.name, "path": str(self.path), "license": self.license,
                "commit": commit(self.path), "missing": missing,
                "status": "ok" if not missing else "missing-files"}

    def env(self) -> dict[str, str]:
        result = os.environ.copy()
        result["COLLEGE_ANALYSES_ROOT"] = str(ROOT)
        if self.name == "docetl":
            result["PYTHONPATH"] = str(self.path) + os.pathsep + result.get("PYTHONPATH", "")
        return result


class DocETLAdapter(Adapter):
    def __init__(self):
        super().__init__("docetl", UPSTREAM / "docetl", "MIT",
                         ("README.md", "pyproject.toml", "docetl/cli.py"))

    def command(self, pipeline: Path) -> list[str]:
        return [sys.executable, "-m", "docetl.cli", "run", str(pipeline)]


class LangExtractAdapter(Adapter):
    def __init__(self):
        super().__init__("langextract", UPSTREAM / "langextract", "Apache-2.0",
                         ("README.md", "pyproject.toml", "langextract/extraction.py"))

    def command(self, input_path: Path, output_path: Path, model: str) -> list[str]:
        return [sys.executable, "-m", "integrations.bridge.native_langextract",
                "--input", str(input_path), "--output", str(output_path), "--model", model]


class ContentAnalysisAdapter(Adapter):
    def __init__(self):
        super().__init__("content-analysis-plugin", UPSTREAM / "content-analysis-plugin", "dual-license",
                         ("README.md", "skills/content-analysis/SKILL.md", "scripts/validate_coding.py"))

    def command(self, coded_data: Path, codebook: Path, manifest: Path, frequencies: Path) -> list[str]:
        return [sys.executable, str(self.path / "scripts" / "validate_coding.py"),
                "--coded", str(coded_data), "--codebook", str(codebook),
                "--manifest", str(manifest), "--summary", str(frequencies)]


class AICoEAdapter(Adapter):
    def __init__(self):
        super().__init__("aicoe", UPSTREAM / "aicoe", "AGPL-3.0",
                         ("README.md", "cli.py", "aicoe/pipeline.py", "requirements.txt"))

    def command(self, input_dir: Path, model: str = "sonnet", stages: tuple[int, ...] = (1, 2, 3, 4, 5)) -> list[str]:
        return [sys.executable, "cli.py", "--input", str(input_dir), "--model", model,
                "--stages", *(str(stage) for stage in stages), "--yes"]


class LLMCodeAdapter(Adapter):
    def __init__(self):
        super().__init__("LLMCode", UPSTREAM / "LLMCode", "MIT",
                         ("readme.md", "requirements.txt", "llmcode/coding.py", "llmcode/llms.py"))

    def command(self, input_csv: Path, output_csv: Path, instruction: str) -> list[str]:
        return [sys.executable, "-m", "integrations.bridge.native_llmcode",
                "--input", str(input_csv), "--output", str(output_csv), "--instruction", instruction]


class SocialSciKitAdapter(Adapter):
    def __init__(self):
        super().__init__("socialscikit", UPSTREAM / "socialscikit", "MIT",
                         ("README.md", "pyproject.toml", "socialscikit/cli.py", "socialscikit/core/icr.py"))

    def command(self, module: str = "qualikit", port: int = 7861) -> list[str]:
        return [sys.executable, "-m", "socialscikit.cli", module, "--port", str(port)]


def all_adapters() -> tuple[Adapter, ...]:
    return (DocETLAdapter(), LangExtractAdapter(), ContentAnalysisAdapter(),
            AICoEAdapter(), LLMCodeAdapter(), SocialSciKitAdapter())
