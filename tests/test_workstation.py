"""Offline bootstrap tests. No account, network access or user state required."""
import importlib.util
import io
import json
import os
import shutil
import subprocess
import sys
from pp_test_paths import private_temp
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/workstation.py"
SPEC = importlib.util.spec_from_file_location("pp_installer", SCRIPT)
pp = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(pp)


class WorkstationTests(unittest.TestCase):
    def setUp(self):
        tmp = private_temp(prefix="pp test 中文 ")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.state = self.root / "安装 状态"
        self.src = self.root / "package"
        self.skill = self.src / "skills/pp-demo/SKILL.md"
        self.skill.parent.mkdir(parents=True)
        self.skill.write_text("original", encoding="utf-8")
        (self.src / "scripts").mkdir()
        shutil.copy(SCRIPT, self.src / "scripts")
        shutil.copy(SCRIPT.with_name("registry.py"), self.src / "scripts")
        shutil.copy(SCRIPT.with_name("bootstrap.ps1"), self.src / "scripts")
        self.tables = {
            "sources": [{"id": "demo", "repo": "https://github.com/example/test", "name": "Demo",
                         "license": "MIT", "revision": "a" * 40, "proof_urls": ["https://example.org/"]}],
            "stations": [{"id": "demo", "name": "学习", "category": "个人", "profile": "core",
                          "source_ids": ["demo"], "status": "pending-local", "local_acceptance": ["预览"],
                          "entrypoints": {"human": "界面", "agent": "命令"}}],
            "recipes": [{"id": "check", "source_id": "demo", "platforms": [pp.HOST],
                         "cwd": ".", "commands": [["$" + "{PYTHON}", "-I", "verify.py",
                              "$" + "{STATION_DATA}", "a b && echo other"]], "requires": []}],
        }
        self.save()
        (self.src / "catalogs/capabilities.json").write_text(
            json.dumps({"schema_version": 1, "capabilities": []}), encoding="utf-8")
        current = patch.object(pp, "ROOT", self.src)
        current.start()
        self.addCleanup(current.stop)
        self.roots = pp.roots_for(self.args("init"))

    def save(self):
        for key, name in pp.TABLES.items():
            path = self.src / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"schema_version": 1, key: self.tables[key]}), encoding="utf-8")

    def args(self, *args):
        return pp.parser().parse_args([*args, "--state-root", str(self.state), "--json"])

    def call(self, *args):
        return pp.execute(self.args(*args))

    def test_preview_without_writes(self):
        self.assertEqual(self.call("validate")["sources"], 1)
        self.assertEqual(self.call("search", "学习", "DEMO")["count"], 1)
        self.assertEqual(self.call("search", "missing")["count"], 0)
        self.assertEqual(self.call("plan", "--profile", "all")["count"], 1)
        self.assertEqual(self.call("doctor")["tools"]["python"], sys.executable)
        self.assertEqual(self.call("run-recipe", "check")["status"], "preview")
        self.assertFalse(self.state.exists())


    def test_install_repeat_upgrade_and_preserve(self):
        (self.src / "scripts/token.txt").write_text("outside")
        (self.src / "scripts/.env").write_text("outside")
        (self.src / "integrations").mkdir()
        (self.src / "integrations/cards.d.mts").write_text("type")
        result = self.call("init")
        self.assertEqual(result["status"], "ready")
        self.assertGreater(result["written"], 0)
        self.assertEqual(self.call("init")["written"], 0)
        installed = self.roots["aios"] / "workstation"
        self.assertTrue((installed / "integrations/cards.d.mts").is_file())
        self.assertFalse((installed / "scripts/token.txt").exists())
        self.assertFalse((installed / "scripts/.env").exists())
        self.assertTrue((self.roots["personal"] / "Life/Health").is_dir())
        self.assertEqual(result["argv"][1:4], ["-I", "-X", "utf8"])
        cmd = [*result["argv"], "doctor", "--json"]
        with patch.dict(os.environ, {"PYTHONIOENCODING": "cp1252"}):
            reply = json.loads(subprocess.check_output(cmd))
        self.assertEqual(reply["roots"]["tools"]["path"],
                         str(self.roots["tools"]))
        if os.name != "nt":
            cmd = [self.roots["tools"] / "bin/pp", "validate", "--json"]
            self.assertEqual(json.loads(subprocess.check_output(cmd))["status"], "valid")
        self.skill.write_text("new version")
        self.assertEqual(self.call("init")["written"], 2)
        local = self.roots["aios"] / "skills/pp-demo/SKILL.md"
        self.assertEqual(local.read_text(), "new version")
        local.write_text("personal edits")
        self.skill.write_text("later version")
        info = self.call("init")
        self.assertEqual(info["status"], "conflict")
        self.assertIn("aios/skills/pp-demo/SKILL.md", info["preserved"])
        self.assertEqual(local.read_text(), "personal edits")
        self.assertEqual(self.call("init")["written"], 0)

    def test_missing_catalogue_stops_before_deployment(self):
        (self.src / "catalogs/capabilities.json").unlink()
        with self.assertRaises(pp.Problem):
            self.call("validate")
        self.assertEqual(self.call("init")["missing"], ["catalogs/capabilities.json"])
        self.assertFalse(self.state.exists())

    def test_checkout_blocks_publishable_state(self):
        (self.src / ".git").mkdir()
        args = pp.parser().parse_args(["init", "--state-root", str(self.src / "export")])
        with self.assertRaises(pp.Problem):
            pp.execute(args)
        self.assertFalse((self.src / "export").exists())
        args.state_root = str(self.src / ".state" / "demo")
        self.assertEqual(pp.execute(args)["status"], "ready")

    @unittest.skipUnless(os.name == "nt", "Windows PowerShell 5.1 and cmd.exe")
    def test_powershell_and_cmd_with_custom_unicode_roots(self):
        roots = {k: self.root / f"中文 分盘 {k}" for k in pp.ROOT_NAMES}
        shell = [str(Path(os.environ["SystemRoot"]) / "System32/WindowsPowerShell/v1.0/powershell.exe"),
                 "-NoProfile", "-NonInteractive", "-ExecutionPolicy", "RemoteSigned"]
        custom = [f"--{k}-root={v}" for k, v in roots.items()]
        result = subprocess.run([*shell, "-File", self.src / "scripts/bootstrap.ps1", "init", "--json", *custom],
                                check=True, timeout=30, stdout=subprocess.PIPE)
        self.assertEqual(json.loads(result.stdout)["roots"], {k: str(v) for k, v in roots.items()})
        for name in ("pp.cmd", "pp.ps1"):
            wrapper = roots["tools"] / "bin" / name
            env = dict(os.environ, PP_WRAPPER=str(wrapper), PYTHONIOENCODING="cp1252")
            for command, code in (("doctor", 0), ("fetch invalid-id", 1)):
                with self.subTest(wrapper=name, command=command):
                    result = subprocess.run(
                        [*shell, "-Command", f"& $env:PP_WRAPPER {command} --json; exit $LASTEXITCODE"],
                        env=env, timeout=30, stdout=subprocess.PIPE)
                    self.assertEqual(result.returncode, code)
                    if code == 0:
                        report = json.loads(result.stdout)["roots"]
                        self.assertEqual({k: v["path"] for k, v in report.items()}, {k: str(v) for k, v in roots.items()})
        override = str(self.root / "另 一 根") + "\\"
        result = subprocess.check_output([*shell, "-File", roots["tools"] / "bin/pp.ps1", "doctor",
                                          "--json", "--state-root=" + override], timeout=30)
        self.assertEqual(json.loads(result)["roots"]["tools"]["path"], str(Path(override) / "Tools"))

    def test_windows_launcher_handles_non_ascii_paths_without_console(self):
        entry = self.src / "scripts" / "workstation.py"
        launchers = {name: body for _, name, body in pp.windows_launchers("C:/Python/python.exe", entry)}
        self.assertTrue(launchers["bin/pp.cmd"].isascii())
        self.assertIn(b"%~dp0pp-entry.py", launchers["bin/pp.cmd"])
        self.assertTrue(launchers["bin/pp.ps1"].startswith(b"\xef\xbb\xbf"))
        relay = self.root / "pp-entry.py"
        relay.write_bytes(launchers["bin/pp-entry.py"])
        output = subprocess.check_output([sys.executable, "-I", "-X", "utf8", relay, "validate", "--json"])
        self.assertEqual(json.loads(output)["status"], "valid")


    def test_conflicts_before_install_are_not_owned(self):
        target = self.roots["aios"] / "skills/pp-demo/SKILL.md"
        target.parent.mkdir(parents=True)
        target.write_text("manual")
        for _ in range(2):
            self.assertEqual(self.call("init")["status"], "conflict")
            self.assertEqual(target.read_text(), "manual")

    def test_links_blocked_before_install(self):
        aios = self.roots["aios"]
        aios.mkdir(parents=True)
        try:
            (aios / "skills").symlink_to(self.root, target_is_directory=True)
        except OSError as exc:
            self.skipTest(str(exc))
        with self.assertRaises(pp.Problem):
            self.call("init")
        self.assertFalse((self.root / "pp-demo").exists())
        self.assertFalse(self.roots["personal"].exists())

    def test_bad_catalog_rejected(self):
        for name, field, value in [
                ("sources", "revision", "main"), ("sources", "id", "../../user"),
                ("sources", "repo", "https://github.com@elsewhere.invalid/x/y"),
                ("sources", "repo", "file:///tmp/test"), ("stations", "source_ids", ["missing"]),
                ("recipes", "cwd", "../other"), ("recipes", "cwd", r"..\other"),
                ("recipes", "commands", ["npm i"]), ("recipes", "commands", [["$" + "{UNKNOWN}"]])]:
            row = self.tables[name][0]
            with self.subTest(field=field, value=value), patch.dict(row, {field: value}):
                self.save()
                with self.assertRaises(pp.Problem):
                    self.call("validate")

    def test_explicit_roots_and_no_nested_targets(self):
        custom = [f"--{k}-root={v}" for k, v in self.roots.items()]
        args = pp.parser().parse_args(["init", *custom])
        self.assertEqual(pp.roots_for(args), self.roots)
        args.tools_root = str(self.roots["personal"] / "Tools")
        with self.assertRaises(pp.Problem):
            pp.roots_for(args)


    def use_local_git(self):
        """Only the remote fetch transport is substituted. Checkouts, SHA and dirty checks are real."""
        upstream = self.root / "fixture"
        upstream.mkdir()
        (upstream / "verify.py").write_text(
            "from pathlib import Path\nimport os, sys\n"
            "assert 'PP_DEMO_TOKEN' not in os.environ\n"
            "Path(sys.argv[1], 'result.txt').write_text(sys.argv[2])\n", encoding="utf-8")
        pp.git(upstream, "init", "-q")
        pp.git(upstream, "add", "verify.py")
        pp.git(upstream, "-c", "user.name=Demo", "-c", "user.email=test@example.org", "commit", "-qm", "demo")
        self.tables["sources"][0]["revision"] = pp.git(upstream, "rev-parse", "HEAD")
        self.save()
        real_git = pp.git

        def fixture(path, *args):
            if args[0] == "fetch":
                subprocess.run(["git", *args[:-2], upstream.as_uri(), args[-1]], cwd=path, check=True,
                               capture_output=True, env=dict(pp.environment(), GIT_ALLOW_PROTOCOL="file"))
                return ""
            return real_git(path, *args)

        mock = patch.object(pp, "git", fixture)
        mock.start()
        self.addCleanup(mock.stop)

    def test_fetch_recipe_and_dirty_checkout(self):
        self.use_local_git()
        result = self.call("fetch", "demo")
        self.assertEqual(result["status"], "fetched")
        self.assertEqual(self.call("fetch", "demo")["status"], "verified")
        with patch.dict(os.environ, {"PP_DEMO_TOKEN": "private"}):
            recipe = self.call("run-recipe", "check", "--apply")
        self.assertEqual(recipe["status"], "executed")
        self.assertEqual((recipe["data"] / "result.txt").read_text(), "a b && echo other")
        modified = result["path"] / "verify.py"
        modified.write_text("personal edits")
        for args in (["fetch", "demo"], ["run-recipe", "check", "--apply"]):
            with self.assertRaises(pp.Problem):
                self.call(*args)
        self.assertEqual(modified.read_text(), "personal edits")


    def test_wrong_revision_or_remote_rejected(self):
        self.use_local_git()
        checkout = self.call("fetch", "demo")["path"]
        for change in ({"revision": "f" * 40}, {"repo": "https://github.com/other/demo"}):
            with patch.dict(self.tables["sources"][0], change):
                self.save()
                with self.assertRaises(pp.Problem):
                    self.call("fetch", "demo")
        self.assertTrue((checkout / "verify.py").is_file())

    def test_platform_and_requirements_before_fetch(self):
        for change in ({"platforms": ["linux"] if pp.HOST == "windows" else ["windows"]},
                       {"requires": ["pp-nonexistent-binary"]}):
            with patch.dict(self.tables["recipes"][0], change):
                self.save()
                with self.assertRaises(pp.Problem):
                    self.call("run-recipe", "check", "--apply")
        self.assertFalse(self.state.exists())

    def test_failure_censors_output_and_stops_later_steps(self):
        self.use_local_git()
        self.tables["recipes"][0]["commands"].insert(0, ["python", "-c", "raise SystemExit('do not log')"])
        self.save()
        out = io.StringIO()
        argv = ["pp", "run-recipe", "check", "--apply", "--state-root", str(self.state), "--json"]
        with patch.object(sys, "argv", argv), redirect_stdout(out):
            self.assertEqual(pp.main(), 1)
        self.assertEqual(json.loads(out.getvalue())["status"], "error")
        self.assertNotIn("do not log", out.getvalue())
        self.assertFalse((self.roots["aios"] / "state/demo/result.txt").exists())


if __name__ == "__main__":
    unittest.main()
