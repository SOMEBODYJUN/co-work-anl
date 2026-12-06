"""Invoke LLMCode's coding and continuation parsers with current Work as backend."""
from contextlib import contextmanager
import hashlib
from pathlib import Path
import random
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from integrations.workbench.exchange import WorkPending
from .common import ROOT, UPSTREAM, context_text, evidence

INSTRUCTION = """给目标单元做归纳式定性编码。就作者的经历、判断、提问、证据质量或劝告分别命名；不要用学校名替代可解释的代码。每条格式为 中文代码｜同一目标单元中的逐字原句，多条用半角分号分开；不要在引文中使用半角分号。零信息单元可以编码为材料缺失、反应或无上下文，但不得虚构事实。教学样例和母文不是该单元证据。"""
# Two real, disjoint teaching units from the normalized corpus.
EXAMPLES = [
    ("TI-0CAE94499E", "要求数分高代都至少3.0以上吗？", "询问课程绩点门槛｜要求数分高代都至少3.0以上吗？"),
    ("TI-CA3046B62E", "@bebeto700：", "引用残缺｜@bebeto700："),
]


@contextmanager
def patched_coding():
    if "llmcode" in sys.modules:
        raise ValueError("start a fresh Python process before loading the pinned LLMCode package")
    with TemporaryDirectory(prefix="llmcode-") as temp:
        root = Path(temp).resolve()
        source = UPSTREAM / "LLMCode" / "llmcode"
        shutil.copytree(source, root / "llmcode")
        files = [source / "llms.py", source / "coding.py"]
        for name in ("lazy-tokenizer.patch", "coding-provider.patch"):
            fix = ROOT / "integrations/patches/LLMCode" / name
            subprocess.run(["git", "apply", "--directory=.", str(fix)], cwd=root, check=True)
            files.append(fix)
        sys.path.insert(0, str(root))
        try:
            from llmcode import coding, llms
            effective = {}
            for mod in (coding, llms):
                path = Path(mod.__file__).resolve()
                effective[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
            yield coding, {
                "native_modules": {p.relative_to(ROOT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in files},
                "patched_module_sha256": effective,
            }
        finally:
            sys.path.remove(str(root))
            for name in list(sys.modules):
                if name == "llmcode" or name.startswith("llmcode."):
                    sys.modules.pop(name)


def analyze(docs, exchanges, output_dir, commit, run_id):
    if any(d["document_id"] in {e[0] for e in EXAMPLES} or d["text"] in {e[1] for e in EXAMPLES} for d in docs):
        raise ValueError("LLMCode teaching examples must be disjoint from evaluated units")
    with patched_coding() as (coding, sources):
        texts = [d["text"] for d in docs]
        def current_work(*, model, prompts, max_tokens, use_cache):
            answers = []
            pending = None
            for doc, prompt in zip(docs, prompts, strict=True):
                exchange = exchanges[doc["document_id"]]
                try:
                    answers.append(exchange.complete([
                        {"role": "system", "content": context_text(doc)},
                        {"role": "user", "content": prompt}], task_type="code_texts.inductive",
                        metadata={"few_shot_ids": [e[0] for e in EXAMPLES]}))
                except WorkPending as exc:
                    pending = exc
            if pending:
                raise pending
            return answers

        # Upstream shuffles examples. A local RNG makes request bytes reproducible.
        def stable_shuffle(items):
            random.Random(7).shuffle(items)

        codes = coding.code_texts(INSTRUCTION, [e[1] for e in EXAMPLES], [e[2] for e in EXAMPLES],
                                  "current-work", texts, use_cache=False,
                                  query_fn=current_work, shuffle=stable_shuffle)
        rows, raw = [], []
        for doc, value in zip(docs, codes, strict=True):
            raw.append({"document_id": doc["document_id"], "codes": value})
            for i, item in enumerate(coding.string_to_codes(value), 1):
                label, sep, quote = item.partition("｜")
                if not sep or not label.strip() or not quote.strip():
                    raise ValueError(f"invalid native code / quote pair: {doc['document_id']} {item!r}")
                rows.append(evidence(doc, "LLMCode", commit, run_id, i, label.strip(), {"code": label.strip()}, quote.strip()))
    return raw, rows, sources
