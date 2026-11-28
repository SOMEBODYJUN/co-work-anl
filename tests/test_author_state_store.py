"""Storage contract tests using a small upstream-shaped serializer."""
import copy
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools" / "author_clone"))
import state_store as store


class Node:
    def __init__(self, data):
        self.data = copy.deepcopy(data)

    def package(self):
        return copy.deepcopy(self.data)


class Stream:
    def __init__(self, nodes, embeddings):
        self.seq_nodes = [Node(n) for n in nodes]
        self.embeddings = copy.deepcopy(embeddings)


class Native:
    def __init__(self, folder=None):
        if folder is None:
            self.scratch = {"first_name": "窥市", "task": "learn"}
            self.memory_stream = Stream([], {})
        else:
            path = Path(folder)
            self.scratch = json.loads((path / "scratch.json").read_text())
            self.memory_stream = Stream(
                json.loads((path / "memory_stream/nodes.json").read_text()),
                json.loads((path / "memory_stream/embeddings.json").read_text()))

    def save(self, folder):
        path = Path(folder)
        (path / "memory_stream").mkdir(parents=True, exist_ok=True)
        for name, data in (("meta.json", {}), ("scratch.json", self.scratch),
                           ("memory_stream/nodes.json", [n.package() for n in self.memory_stream.seq_nodes]),
                           ("memory_stream/embeddings.json", self.memory_stream.embeddings)):
            (path / name).write_text(json.dumps(data, ensure_ascii=False))


def identity(run, *, mode="test", model="gpt-6-sol", articles=None,
             embedding="encoder-v1", time_basis="archive_article_order"):
    return store.build_identity(
        run_id=run, mode=mode, model=model,
        agent_config={"agent_id": "real-worker-123", "model": model,
                      "reasoning_effort": "max" if mode == "formal" else "medium",
                      "time_basis": time_basis,
                      "article_hashes": articles or {"0001": "a" * 64}},
        input_sha256="b" * 64, source_versions={"genagents": "pinned-commit"},
        embedding_fingerprint=embedding)


def node(node_id, content, *, created=100, importance=60, pointers=None, kind="observation"):
    return {"node_id": node_id, "node_type": kind, "content": content,
            "importance": importance, "created": created,
            "last_retrieved": created, "pointer_id": pointers}


def unit(article_id, index, body="正文", sha=None):
    sha = sha or "a" * 64
    return (f"[source={article_id} unit={index} date=2020-01-01 "
            f"time={int(article_id) * 100000 + index} sha256={sha} "
            f"chars=0:2 bytes=0:6]\n{body}")


def agent_with(*rows):
    agent = Native()
    agent.memory_stream = Stream(rows, {r["content"]: [0.3, 0.4] for r in rows})
    return agent


class StateStoreTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def test_commit_restores_four_files_and_moves_current(self):
        ident = identity("run-1")
        agent = agent_with(node(0, "[原文 0001 | a.md]\n正文"))
        first = store.commit_state(agent, Native, self.root, ident)
        self.assertEqual(store.load_current(self.root, Native, expected_identity=ident).memory_stream.seq_nodes[0].package(), agent.memory_stream.seq_nodes[0].package())
        self.assertEqual(len(store.validate_state(first)), 4)
        agent.memory_stream = Stream([node(0, "[原文 0001 | a.md]\n正文"),
                                      node(1, "反思", kind="reflection", pointers=[0], created=101)],
                                     {"[原文 0001 | a.md]\n正文": [0.3, 0.4], "反思": [0.2, 0.5]})
        second = store.commit_state(agent, Native, self.root, ident)
        self.assertNotEqual(first, second)
        self.assertEqual(len(store.load_current(self.root, Native).memory_stream.seq_nodes), 2)

    def test_failed_commit_keeps_current(self):
        ident = identity("run-1")
        original = store.commit_state(agent_with(node(0, "original")), Native, self.root, ident)
        broken = agent_with(node(0, "dangling", pointers=[9]))
        with self.assertRaisesRegex(ValueError, "pointer"):
            store.commit_state(broken, Native, self.root, ident)
        self.assertEqual(store._current(self.root), original)
        with self.assertRaisesRegex(ValueError, "different run"):
            store.commit_state(agent_with(node(0, "new")), Native, self.root, identity("run-2"))

    def test_native_save_failure_keeps_current(self):
        ident = identity("run-1")
        original = store.commit_state(agent_with(node(0, "original")), Native, self.root, ident)

        class InterruptedNative(Native):
            def save(self, folder):
                super().save(folder)
                (Path(folder) / "memory_stream/nodes.json").write_text("[")
                raise OSError("interrupted halfway through native save")

        broken = InterruptedNative()
        broken.memory_stream = Stream([node(0, "new")], {"new": [0.3, 0.4]})
        with self.assertRaisesRegex(OSError, "interrupted halfway"):
            store.commit_state(broken, Native, self.root, ident)
        self.assertEqual(store._current(self.root), original)
        self.assertEqual(store.load_current(self.root, Native).memory_stream.seq_nodes[0].package()["content"], "original")

    def test_corrupt_vector_and_version_refused(self):
        state = store.commit_state(agent_with(node(0, "memory")), Native, self.root, identity("run-1"))
        vector_file = state / "memory_stream/embeddings.json"
        vector_file.write_text('{"memory": [NaN, 0.4]}')
        with self.assertRaises(ValueError):
            store.load_current(self.root, Native)
        vector_file.write_text('{"memory": [0.4, 0.3]}')
        with self.assertRaisesRegex(ValueError, "same committed version"):
            store.validate_state(state)

    def test_formal_cannot_promote_test_or_mix_encoders(self):
        source = self.root / "test"
        store.commit_state(agent_with(node(0, "memory")), Native, source, identity("test"))
        with self.assertRaisesRegex(ValueError, "Test and formal"):
            store.merge_states([source], Native, self.root / "formal",
                               identity("formal", mode="formal", model="gpt-6-astra"))
        with self.assertRaisesRegex(ValueError, "embedding version"):
            store.merge_states([source], Native, self.root / "other",
                               identity("other", embedding="encoder-v2"))
        with self.assertRaisesRegex(ValueError, "Formal requires"):
            store.build_identity(run_id="bad", mode="formal", model="gpt-6-sol",
                                 agent_config={"agent_id": "x", "model": "gpt-6-sol"},
                                 input_sha256="a" * 64, source_versions={"x": "y"},
                                 embedding_fingerprint="x")

    def test_merge_deduplicates_full_state_and_remaps_pointers(self):
        obs = node(0, unit("0001", 0), created=100000)
        obs2 = node(1, unit("0001", 1), created=100001)
        reflection = node(2, "反思", kind="reflection", pointers=[0, 1], created=100002)
        one = self.root / "one"
        two = self.root / "two"
        store.commit_state(agent_with(obs, obs2, reflection), Native, one, identity("one"))
        # Identical observation from cumulative state is reused; fresh reflection points to it.
        other_reflection = node(2, "又一反思", kind="reflection", pointers=[0, 1], created=100003)
        store.commit_state(agent_with(obs, obs2, other_reflection), Native, two, identity("two"))
        merged, origins = store.merge_states([one, two], Native, self.root / "joined", identity("joined"))
        rows = store.validate_state(merged)["memory_stream/nodes.json"]
        self.assertEqual([r["node_id"] for r in rows], [0, 1, 2, 3])
        self.assertEqual([r["pointer_id"] for r in rows], [None, None, [0, 1], [0, 1]])
        self.assertEqual([r["created"] for r in rows], [100000, 100001, 100002, 100003])
        self.assertEqual(len(origins["0"]), 2)

    def test_same_article_different_state_and_local_time_refused(self):
        first = self.root / "one"
        second = self.root / "two"
        content = unit("0001", 0)
        store.commit_state(agent_with(node(0, content, created=100000)), Native, first, identity("one"))
        store.commit_state(agent_with(node(0, content, importance=61, created=100000)), Native, second, identity("two"))
        with self.assertRaisesRegex(ValueError, "different immutable learned state"):
            store.merge_states([first, second], Native, self.root / "joined", identity("joined"))
        old = self.root / "old"
        store.commit_state(agent_with(node(0, content, created=100000)), Native, old,
                           identity("old", time_basis="local"))
        with self.assertRaisesRegex(ValueError, "global time basis"):
            store.merge_states([old], Native, self.root / "joined", identity("joined"))

    def test_merge_requires_exact_target_article_union_and_unit_provenance(self):
        one, two = self.root / "one", self.root / "two"
        store.commit_state(agent_with(node(0, unit("0001", 0), created=100000)), Native,
                           one, identity("one"))
        store.commit_state(agent_with(node(0, unit("0002", 0, sha="c" * 64), created=200000)),
                           Native, two, identity("two", articles={"0002": "c" * 64}))
        with self.assertRaisesRegex(ValueError, "exactly the merged article"):
            store.merge_states([one, two], Native, self.root / "joined", identity("joined"))
        merged, _ = store.merge_states(
            [one, two], Native, self.root / "complete",
            identity("complete", articles={"0001": "a" * 64, "0002": "c" * 64}))
        self.assertEqual(len(store.validate_state(merged)["memory_stream/nodes.json"]), 2)
        wrong = self.root / "wrong"
        store.commit_state(agent_with(node(0, unit("0001", 0, sha="d" * 64), created=100000)),
                           Native, wrong, identity("wrong"))
        with self.assertRaisesRegex(ValueError, "article SHA-256 differs"):
            store.merge_states([wrong], Native, self.root / "bad", identity("bad"))


if __name__ == "__main__":
    unittest.main()
