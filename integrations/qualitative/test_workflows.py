"""Check the committed qualitative pilot from frozen requests, without a network."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import socket
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
import zipfile

from integrations.qualitative.common import ROOT
from integrations.qualitative.run import run, selected
from integrations.workbench.exchange import WorkPending

PILOT = ROOT / "integrations/experiments/pilot-v3"
TOOLS = {"aicoe":"aicoe", "content-analysis-plugin":"content-analysis", "socialscikit":"socialscikit"}


class QualitativeReplay(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (ROOT / "integrations/corpus/pilot/units.jsonl").open(encoding="utf-8") as stream:
            cls.units = [json.loads(line) for line in stream]
        cls.ids = json.loads((Path(__file__).parent / "pilot_selection.json").read_text())

    def test_offline_replay_from_only_the_active_answers(self):
        with tempfile.TemporaryDirectory() as temp, patch.object(socket.socket,"connect",side_effect=AssertionError("network access")) as connect:
            root = Path(temp)
            exchange = root / "exchange"
            for folder in ("requests","responses"):
                (exchange/folder).mkdir(parents=True)
            for tool, directory in TOOLS.items():
                archived = PILOT / directory
                receipt = json.loads((archived/"receipt.json").read_text())
                for request in receipt["request_ids"]:
                    for folder in ("requests","responses"):
                        shutil.copyfile(PILOT/"exchange"/folder/f"{request}.json", exchange/folder/f"{request}.json")
                dest = root/directory
                run(tool, selected(self.units,self.ids[tool]),exchange,dest,"pilot-v3")
                self.assertEqual((dest/"results.jsonl").read_bytes(),(archived/"results.jsonl").read_bytes())
                self.assertEqual(json.loads((dest/"receipt.json").read_text())["request_ids"],receipt["request_ids"])
            connect.assert_not_called()

    def test_changed_parent_queues_new_blind_requests(self):
        subset = selected(self.units,self.ids["content-analysis-plugin"])
        comment = next(d for d in subset if d.get("parent_context"))
        comment["parent_context"] = {**comment["parent_context"],"text":comment["parent_context"]["text"] + "〔回归用上下文变更〕"}
        original = set(json.loads((PILOT/"content-analysis/receipt.json").read_text())["request_ids"])
        with tempfile.TemporaryDirectory() as temp:
            dest = Path(temp)
            with self.assertRaises(WorkPending):
                run("content-analysis-plugin",subset,dest/"exchange",dest/"content-analysis","negative-case")
            ids = {p.stem for p in (dest/"exchange/requests").glob("*.json")}
            self.assertEqual(len(ids),2)
            self.assertFalse(original & ids)
            self.assertFalse((dest/"content-analysis/results.jsonl").exists())

    def test_qdpx_native_selection_and_exported_source(self):
        expected = {d["document_id"]:d["text"] for d in self.units if d["document_id"] in self.ids["aicoe"]}
        with zipfile.ZipFile(PILOT/"aicoe/native/project.qdpx") as zf:
            project = ET.fromstring(zf.read("project.qde"))
            sources = project.findall(".//{*}TextSource")
            self.assertEqual({s.get("name") for s in sources},set(expected))
            for source in sources:
                file = source.get("plainTextPath").removeprefix("internal://")
                text = zf.read(f"sources/{file}").decode()
                self.assertEqual(text,expected[source.get("name")])
                for selection in source.findall("{*}PlainTextSelection"):
                    start, end = int(selection.get("startPosition")),int(selection.get("endPosition"))
                    self.assertEqual(text[start:end],selection.get("name"))

    def test_development_quotes_are_verbatim(self):
        by_id = {d["document_id"]:d["text"] for d in self.units}
        examples = json.loads((Path(__file__).parent / "development_examples.json").read_text())
        for key, quote in examples.values():
            self.assertIn(quote,by_id[key])


if __name__ == "__main__":
    unittest.main()
