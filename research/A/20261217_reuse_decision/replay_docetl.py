"""Run the actual DocETL map with a fixed fixture; not a model-quality trial."""

import json
from importlib.metadata import version
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

import yaml

from research_bundle import HERE, bind, read_threads
from verify_adapter import development_fixture


def main():
    cwd = Path.cwd()
    threads, _ = read_threads()
    inputs, fixture = development_fixture(threads)
    with tempfile.TemporaryDirectory(prefix="relation-replay-", dir=cwd) as folder:
        os.environ["DOCETL_HOME_DIR"] = folder
        os.environ["LITELLM_LOCAL_MODEL_COST_MAP"] = "True"
        from docetl.operations.utils.llm import LLMResult
        from docetl.operations.utils.validation import validate_output_types
        from docetl.runner import DSLRunner

        config = yaml.safe_load((HERE / "relations.yaml").read_text())
        # Used for upstream schema/token handling only; the model call is replaced.
        config["default_model"] = "gpt-4.1-mini-2025-04-14"

        def fixed(model, operation, messages, schema, **kwargs):
            assert operation == "map"
            prompt = messages[0]["content"]
            assert all(t["source_id"] in prompt for t in inputs[0]["threads"])
            assert all(e["quote"] in prompt for e in fixture[0]["evidence"])
            value = {k: fixture[0][k] for k in ("claims", "evidence", "search_requests", "open_questions")}
            valid, errors = validate_output_types(value, schema, model)
            assert valid, errors
            return LLMResult(response=value, validated=True, total_cost=0.0)

        try:
            os.chdir(folder)
            Path("bundles.json").write_text(json.dumps(inputs, ensure_ascii=False))
            Path("pipeline.yaml").write_text(yaml.safe_dump(config, allow_unicode=True))
            runner = DSLRunner.from_yaml(str(Path("pipeline.yaml").resolve()), max_threads=1)
            with patch.object(runner.api, "call_llm", side_effect=fixed) as fake:
                cost = runner.load_run_save()
                assert cost == 0 and fake.call_count == 1
            output = json.loads(Path("relation_candidates.json").read_text())
            bound = bind(threads, inputs, output)
            assert bound[0]["claims"][0]["measurement_proposal"] == fixture[0]["claims"][0]["measurement_proposal"]
            assert bound[0]["claims"][0]["evidence"][1]["speech_act"] == "评论者另所自述"
            assert bound[0]["search_requests"] == fixture[0]["search_requests"]
        finally:
            os.chdir(cwd)
    (HERE / "docetl_replay.json").write_text(json.dumps({
        "docetl_version": version("docetl"),
        "source_commit": "3313079b9dbd40dd49e0afbe4b9c204b12614f00",
        "whole_threads": 2, "exact_anchors": 2, "search_requests": 1,
        "model_calls": 0, "response": "fixed_development_fixture",
        "scope": "actual upstream map/schema/checkpoint/output and local evidence binding; no semantic quality trial",
    }, indent=2) + "\n")
    print("Actual DocETL map replay: 2 whole threads, 2 exact anchors, 1 request; fixed response; 0 model calls")


if __name__ == "__main__":
    main()
