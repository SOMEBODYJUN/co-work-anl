"""Local-only configuration shared by DocETL's map and reduce runners."""
import json
import os
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

from .common import UPSTREAM

_cache = None


def runner_class():
    global _cache
    if _cache is None:
        _cache = TemporaryDirectory(prefix="docetl-cache-")
    os.environ["DOCETL_HOME_DIR"] = _cache.name
    os.environ["LITELLM_LOCAL_MODEL_COST_MAP"] = "True"
    pinned = UPSTREAM / "docetl"
    sys.path.insert(0, str(pinned))
    try:
        from docetl import runner
    finally:
        sys.path.remove(str(pinned))
    if not Path(runner.__file__).resolve().is_relative_to(pinned.resolve()):
        raise RuntimeError("DocETL already imported from a different checkout; launch a fresh Python process")
    return runner.DSLRunner


def execute(data, operation, complete):
    """Let the pinned DSL handle scanning, Jinja, grouping, execution and validation."""
    runner_cls = runner_class()
    from docetl.operations.utils.llm import LLMResult
    from docetl.operations.utils.validation import validate_output_types

    with TemporaryDirectory(prefix="docetl-stage-") as temp:
        root = Path(temp)
        src = root / "input.json"
        src.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        runner = runner_cls({
            "datasets": {"records": {"type": "file", "path": str(src)}},
            "default_model": "current-work", "plan_rewrites": False, "operations": [operation],
            "pipeline": {"steps": [{"name": "pilot", "input": "records", "operations": [operation["name"]]}],
                         "output": {"type": "file", "path": str(root / "output.json")}},
        }, max_threads=3)

        def current_work(model, op_type, messages, output_schema, **options):
            if model != "current-work" or operation["type"] != op_type:
                raise ValueError("unexpected inference path in local-only DocETL operation")
            reply = complete(messages, output_schema)
            config = options.get("validation_config")
            if config:
                _, valid = config["validation_fn"](reply.copy())
            else:
                valid, _ = validate_output_types(reply, output_schema)
            if not valid:
                raise ValueError(f"DocETL rejected {op_type} output")
            return LLMResult(response=reply, total_cost=0, validated=True)

        runner.api.call_llm = current_work
        runner.load_run_save()
        return json.loads((root / "output.json").read_text(encoding="utf-8"))
