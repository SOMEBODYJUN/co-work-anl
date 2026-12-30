"""Local-only checks for first-run defaults, repeat installs and dependency separation."""
import hashlib
import importlib.util
import json
import re
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "configs/stations"
spec = importlib.util.spec_from_file_location("station_prepare", HERE / "prepare.py")
setup = importlib.util.module_from_spec(spec)
spec.loader.exec_module(setup)


def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


class RecipeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.data = Path(tmp.name).resolve() / "带 空格"

    def test_user_settings_survive(self):
        for station, filename in (("information", "config/config.yaml"), ("genmedia", "storyboard.json"),
                                  ("remotion", "package.json")):
            setup.prepare(station, self.data)
            file = self.data / filename
            file.write_text("edited", encoding="utf-8")
            setup.prepare(station, self.data)
            self.assertEqual(file.read_text(encoding="utf-8"), "edited")
        self.assertTrue((self.data / "output").is_dir())
        self.assertTrue((self.data / "config/frequency_words.txt").is_file())

    def test_monica_new_key_only(self):
        setup.prepare("monica-init", self.data)
        key = self.data / "private/monica.key"
        first = key.read_bytes()
        self.assertTrue(first.startswith(b"base64:"))
        self.assertEqual(len(first), 51)
        setup.prepare("monica-init", self.data)
        self.assertEqual(key.read_bytes(), first)
        key.chmod(0o600)
        key.unlink()
        with self.assertRaises(ValueError):
            setup.prepare("monica-init", self.data)

    def test_monica_rejects_orphan_volume_or_invalid_secret(self):
        with patch.object(setup.subprocess, "run") as docker:
            docker.return_value.stdout = b"personal-monica_storage\r\n"
            with self.assertRaises(ValueError):
                setup.prepare("monica-init", self.data, check_volume=True)
            self.assertFalse((self.data / "private").exists())
            docker.return_value.stdout = b""
            setup.prepare("monica-init", self.data, check_volume=True)
        setup.prepare("monica-check", self.data)
        key = self.data / "private/monica.key"
        key.chmod(0o600)
        for content in [b"", b"base64:" + b"!" * 44]:
            key.write_bytes(content)
            with self.assertRaises(ValueError):
                setup.prepare("monica-check", self.data)
            self.assertEqual(key.read_bytes(), content)

    def test_bookkeeping_never_migrates_existing_data(self):
        def init(argv, **options):
            self.assertEqual(argv[-1], "init-db")
            staged = Path(argv[-2])
            self.assertNotEqual(staged.parent, self.data)
            staged.write_bytes(b"fixture")

        with patch.object(setup.subprocess, "run", side_effect=init) as run:
            setup.prepare("bookkeeping-init", self.data)
            db = self.data / "bookkeeping.db"
            self.assertEqual(db.read_bytes(), b"fixture")
            db.write_bytes(b"existing data")
            setup.prepare("bookkeeping-init", self.data)
            self.assertEqual(db.read_bytes(), b"existing data")
            db.unlink()
            (self.data / "bookkeeping.db-wal").touch()
            with self.assertRaises(ValueError):
                setup.prepare("bookkeeping-init", self.data)
            run.assert_called_once()

    def test_station_preconditions(self):
        recipes = {r["id"]: r for r in load("configs/recipes.json")["recipes"]}
        self.assertIn("monica-check", recipes["monica-up"]["commands"][0])
        self.assertIn("--check-volume", recipes["monica-init"]["commands"][0])
        self.assertIn("bookkeeping-init", recipes["bookkeeping-init"]["commands"][0])
        self.assertIn("tokenizers==0.22.2", recipes["paddleocr-env"]["commands"][1])
        for recipe in recipes.values():
            for cmd in recipe["commands"]:
                if cmd[:2] == ["docker", "compose"]:
                    expected = "personal-monica" if recipe["source_id"] == "monica" else "personal-information"
                    self.assertEqual(cmd[2:4], ["--project-name", expected])

    def test_managed_paths_reject_links(self):
        self.data.mkdir(parents=True)
        other = self.data / "other"
        other.mkdir()
        try:
            (self.data / "config").symlink_to(other, target_is_directory=True)
        except (NotImplementedError, OSError):
            self.skipTest("No symlink privilege")
        with self.assertRaises(ValueError):
            setup.prepare("information", self.data)
        self.assertFalse(list(other.iterdir()))

    def test_download_gate(self):
        self.data.mkdir(parents=True)
        package = self.data / "test.exe"
        package.write_bytes(b"fixture")
        asset = {"sha256": hashlib.sha256(b"fixture").hexdigest()}
        setup.verify(package, asset)
        package.write_bytes(b"other")
        with self.assertRaises(ValueError):
            setup.verify(package, asset)
        for key, meta in setup.INSTALLERS.items():
            if key != "hermes":
                self.assertRegex(meta["sha256"], r"^[0-9a-f]{64}$")
            else:
                self.assertTrue(meta["url"].endswith(".msixbundle"))
                self.assertIn("签名", meta["signature"])

    def test_conservative_defaults(self):
        info = (HERE / "trendradar.yaml").read_text(encoding="utf-8")
        self.assertIn("feeds: []", info)
        self.assertIn("sources: []", info)
        for name in ("schedule", "platforms", "web_search", "ai_analysis", "ai_translation", "notification"):
            self.assertIn(name + ":\n  enabled: false", info)
        stack = (HERE / "information.compose.yaml").read_text(encoding="utf-8")
        self.assertEqual(len(re.findall(r"@sha256:[a-f0-9]{64}", stack)), 2)
        self.assertIn('127.0.0.1:1200:1200', stack)
        self.assertIn('RUN_MODE: once', stack)
        self.assertNotIn('latest', stack)
        family = (HERE / "monica.compose.yaml").read_text(encoding="utf-8")
        self.assertIn("127.0.0.1:8065:80", family)
        self.assertIn("APP_KEY_FILE:", family)
        self.assertNotIn("DB_PASSWORD:", family)

    def test_command_scope(self):
        sources = {s["id"]: s for s in load("catalogs/sources.lock.json")["sources"]}
        recipes = load("configs/recipes.json")["recipes"]
        for recipe in recipes:
            self.assertIn(recipe["source_id"], sources)
            for argv in recipe["commands"]:
                self.assertNotIn(argv[0].lower(), {"sh", "bash", "cmd", "powershell", "pwsh", "gcloud", "pip"})
                if argv[0:2] == ["uv", "pip"]:
                    self.assertIn("${STATION_DATA}/venv", argv)
                if argv[0] == "winget":
                    self.assertIn("--version", argv)
                    self.assertIn("--no-upgrade", argv)
                if argv[0] == "docker":
                    self.assertNotIn("--privileged", argv)
                    self.assertNotIn("--volumes", argv)
                for arg in argv:
                    if arg.startswith("${REPO_ROOT}/"):
                        self.assertTrue((ROOT / arg.partition("/")[2]).is_file())

    def test_every_station_has_a_matching_skill(self):
        stations = load("catalogs/stations.json")["stations"]
        sources = {s["id"] for s in load("catalogs/sources.lock.json")["sources"]}
        cards = {c["id"]: c for c in load("catalogs/capabilities.json")["capabilities"]}
        for station in stations:
            self.assertIn("pp-" + station["id"], cards)
        for key, card in cards.items():
            if not key.startswith("pp-"):
                continue
            if card.get("source_id"):
                self.assertIn(card["source_id"], sources)
            doc = (ROOT / card["path"]).read_text(encoding="utf-8")
            self.assertIn("name: " + key + "\n", doc)
            self.assertGreaterEqual(len(set(a["prompt"] for a in card["actions"])), 2)
            for action in card["actions"]:
                self.assertIn(action["prompt"], doc)
            for workflow in re.findall(r"workflows/[a-z-]+\.json", doc):
                self.assertTrue((ROOT / workflow).is_file(), workflow)

    def test_report_timezone_is_local_and_overridable(self):
        stack = (HERE / "information.compose.yaml").read_text(encoding="utf-8")
        self.assertIn("${PP_REPORT_TZ:-America/Los_Angeles}", stack)
        info = (HERE / "trendradar.yaml").read_text(encoding="utf-8")
        self.assertIn("timezone: America/Los_Angeles", info)
