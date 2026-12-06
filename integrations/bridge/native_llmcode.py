"""Invoke LLMCode's native coding function on a canonical CSV."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "integrations" / "upstream" / "LLMCode"))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--instruction", required=True)
    parser.add_argument("--model", default="gpt-4o-mini")
    args = parser.parse_args()
    import pandas as pd
    from llmcode import coding, llms  # native upstream modules
    frame = pd.read_csv(args.input)
    if "text" not in frame.columns:
        raise SystemExit("LLMCode input requires a text column")
    llms.init("OpenAI")
    codes = coding.code_texts(args.instruction, [], [], args.model, frame["text"].astype(str).tolist())
    output = frame.copy()
    output["codes"] = codes
    args.output.parent.mkdir(parents=True, exist_ok=True)
    output.to_csv(args.output, index=False)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
