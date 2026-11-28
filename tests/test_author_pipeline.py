"""Regress the portable snapshot boundary without calling any LLM."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from zipfile import ZipFile

from tests.test_author_state_store import Native, agent_with, identity, node, store
from article_units import format_memory, split_article
from author_delivery import accept_delivery, check_batch, file_sha, open_bundle, pack
from author_study import _reflection_rows
from author_work import initialize, next_task
from native_genagents import digest, parse_model_json
from persona_product import restore_profile, source_passage


class AuthorPipelineTests(unittest.TestCase):
    def setUp(self):
        temporary = TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        self.filename = "0001_2023-10-27_合成样本.md"
        self.raw = "\ufeff例子中的原句。\r\n\r\n第二段。\r\n".encode()
        self.units = split_article(self.raw, article_id="0001", filename=self.filename, max_chars=14)
        self.rows = [{"id": "0001", "filename": self.filename, "sha256": digest(self.raw),
                      "unit_count": len(self.units)}]
        self.identity = identity("sample", articles={"0001": digest(self.raw)})

    def observation_nodes(self):
        return [node(i, format_memory(u), created=u["global_time"]) for i, u in enumerate(self.units)]

    def test_partial_state_cannot_become_a_completed_batch(self):
        state = store.commit_state(agent_with(*self.observation_nodes()[:1]), Native, self.root / "state", self.identity)
        with self.assertRaisesRegex(ValueError, "Missing original units"):
            check_batch(state, {}, self.rows, mode="test")

    def test_profile_restores_original_bytes_and_rejects_changed_delivery(self):
        rows = self.observation_nodes()
        rows.append(node(len(rows), "[study profile]\n合成认识。", kind="reflection", pointers=[0], created=100200))
        state = store.commit_state(agent_with(*rows), Native, self.root / "state", self.identity)
        package = self.root / "profile.zip"
        pack(package, state, {"kind": "profile", "articles": self.rows, "snapshot_sha256": store.snapshot_sha(state)})
        target = self.root / "restored"
        restore_profile(package, target)
        self.assertEqual((target / "sources" / self.filename).read_bytes(), self.raw)
        u = self.units[-1]
        ref = {**u, "file": f"sources/{self.filename}"}
        self.assertEqual(source_passage(target, ref), u["text"])
        received = self.root / "downloaded.zip"
        received.write_bytes(package.read_bytes() + b"x")
        with self.assertRaisesRegex(ValueError, "match the sealed bytes"):
            accept_delivery(package, self.root / "delivery.json", received=received)
        received.write_bytes(package.read_bytes())
        result = accept_delivery(package, self.root / "delivery.json", received=received)
        self.assertEqual(result["package_sha256"], file_sha(package))
        with ZipFile(package, "a") as bundle:
            bundle.writestr("../untrusted", "unexpected")
        with self.assertRaisesRegex(ValueError, "Unexpected package member"):
            open_bundle(package, self.root / "wrong")

    def test_schedule_emits_assignment_and_command_for_exact_articles(self):
        archive = self.root / "articles.zip"
        with ZipFile(archive, "w") as bundle:
            bundle.writestr(self.filename, self.raw)
        run = self.root / "run"
        result = initialize(SimpleNamespace(run=run, archive=archive, mode="formal", batch_chars=60000,
                                            unit_chars=800, restore_plan=None))
        plan = json.loads(Path(result["plan"]).read_text())
        task = next_task(run, plan, None, 150000)
        self.assertEqual(task["article_ids"], ["0001"])
        self.assertEqual(task["spawn_config"], {"model": "gpt-6-astra", "reasoning_effort": "max"})
        self.assertIn("--agent-receipt", task["command"])

    def test_model_json_preserves_punctuation_and_requires_precise_coverage(self):
        data = parse_model_json('{"reflection":[{"text":"这就叫“原句”{例子}","evidence":[1]}]}')
        nodes = [SimpleNamespace(node_id=2), SimpleNamespace(node_id=4)]
        labels = {2: "0001", 4: "0002"}
        self.assertEqual(_reflection_rows(data, nodes, {"0001"}, labels, 5), [('这就叫“原句”{例子}', [2])])
        with self.assertRaisesRegex(ValueError, "every complete article"):
            _reflection_rows(data, nodes, {"0001", "0002"}, labels, 5)


if __name__ == "__main__":
    unittest.main()
