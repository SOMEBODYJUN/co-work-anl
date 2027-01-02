"""Offline regression tests. Run python3 -B -m unittest discover -s minecraft/tests."""
import copy
import hashlib
import http.server
import io
import json
import os
from pathlib import Path
import select
import stat
import subprocess
import sys
import tarfile
import tempfile
import threading
import unittest
from unittest import mock
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import workstation as ws


def tar_bytes(entries):
    output = io.BytesIO()
    with tarfile.open(fileobj=output, mode="w") as archive:
        for name, value in entries.items():
            member = tarfile.TarInfo(name)
            if isinstance(value, str):
                member.type = tarfile.SYMTYPE
                member.linkname = value
                archive.addfile(member)
            else:
                member.mode, member.size = 0o755, len(value)
                archive.addfile(member, io.BytesIO(value))
    return output.getvalue()


class Scratch(unittest.TestCase):
    def setUp(self):
        parent = ws.REPO / ".state"
        parent.mkdir(exist_ok=True)
        tmp = tempfile.TemporaryDirectory(prefix="mc-test-", dir=parent)
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.station = ws.Workstation(self.root / "会话 A", offline=True)
        self.saves = self.station.run / "saves"

    def make_world(self):
        world = self.saves / "菠萝 小屋"
        (world / "region").mkdir(parents=True)
        (world / "level.dat").write_bytes(b"progress")
        (world / "region/r.0.0.mca").write_bytes(b"terrain")
        (world / "session.lock").touch()
        return world


class Downloads(Scratch):
    data = b"verified offline tool" * 50

    def setUp(self):
        super().setUp()
        self.ranges = []
        ranges, data = self.ranges, self.data

        class Handler(http.server.BaseHTTPRequestHandler):
            def do_GET(self):
                header = self.headers.get("Range")
                ranges.append(header)
                offset = int(header[6:-1]) if header else 0
                if offset >= len(data):
                    self.send_response(416)
                    self.send_header("Content-Range", f"bytes */{len(data)}")
                    self.end_headers()
                    return
                self.send_response(206 if offset else 200)
                if offset:
                    self.send_header("Content-Range", f"bytes {offset}-{len(data)-1}/{len(data)}")
                self.send_header("Content-Length", str(len(data) - offset))
                self.end_headers()
                self.wfile.write(data[offset:])

            def log_message(self, *args):
                pass

        server = http.server.HTTPServer(("127.0.0.1", 0), Handler)
        thread = threading.Thread(target=server.serve_forever, args=(0.02,), daemon=True)
        thread.start()
        self.addCleanup(server.server_close)
        self.addCleanup(thread.join, 3)
        self.addCleanup(server.shutdown)
        self.enterContext(mock.patch.dict(os.environ, {"NO_PROXY": "127.0.0.1", "no_proxy": "127.0.0.1"}))
        self.spec = {"filename": "tool", "sha256": hashlib.sha256(self.data).hexdigest(),
                     "url": f"http://127.0.0.1:{server.server_port}/tool"}
        self.part = self.root / "tool.part"

    def test_resume_then_reuse_offline(self):
        self.part.write_bytes(self.data[:39])
        result = ws.fetch(self.spec, self.root)
        self.assertEqual(result.read_bytes(), self.data)
        self.assertFalse(self.part.exists())
        self.assertEqual(ws.fetch(self.spec, self.root, offline=True), result)
        self.assertEqual(self.ranges, ["bytes=39-"])

    def test_416_or_corrupt_prefix_restarts_at_zero(self):
        for prefix in [b"x" * len(self.data), b"bad-prefix"]:
            with self.subTest(size=len(prefix)):
                self.ranges.clear()
                self.part.write_bytes(prefix)
                result = ws.fetch(self.spec, self.root)
                self.assertEqual(self.ranges, [f"bytes={len(prefix)}-", None])
                self.assertEqual(result.read_bytes(), self.data)
                result.unlink()

    def test_invalid_cache_cannot_pass_offline_and_repairs_online(self):
        (self.root / "tool").write_bytes(b"corrupt")
        with self.assertRaises(RuntimeError):
            ws.fetch(self.spec, self.root, offline=True)
        self.assertEqual(self.ranges, [])
        self.assertEqual(ws.fetch(self.spec, self.root).read_bytes(), self.data)
        self.assertEqual(self.ranges, [None])


class Archives(Scratch):
    def test_tar_escape_and_external_link_are_rejected(self):
        archive = self.root / "bad.tar"
        for name, member in [("../outside", b"bad"), (str(self.root / "outside"), b"bad"),
                             ("link", "../outside"),
                             ("absolute-link", str(self.root / "outside"))]:
            with self.subTest(entry=name):
                archive.write_bytes(tar_bytes({name: member}))
                with self.assertRaises((RuntimeError, ValueError, tarfile.TarError)):
                    ws.extract_tar(archive, self.root / "unpacked")
                self.assertFalse((self.root / "outside").exists())

    def test_zip_escape_and_symlinks_are_rejected(self):
        path = self.root / "bad.zip"
        for name in ["../outside", str(self.root / "outside"), "link"]:
            with self.subTest(entry=name):
                entry = zipfile.ZipInfo(name)
                if name == "link":
                    entry.external_attr = (stat.S_IFLNK | 0o777) << 16
                with zipfile.ZipFile(path, "w") as archive:
                    archive.writestr(entry, b"../outside")
                with self.assertRaises((RuntimeError, ValueError)):
                    ws.extract_zip(path, self.root / "unpacked")
                self.assertFalse((self.root / "outside").exists())


class SoundEffects(Scratch):
    def test_virtual_assets_only_advertise_profile_files_and_keep_aliases(self):
        assets = self.station.root / 'assets'

        def put(data):
            sha = hashlib.sha1(data).hexdigest()
            dest = assets / 'objects' / sha[:2] / sha
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            return {'hash': sha, 'size': len(data)}

        local = {'name': 'minecraft:step/stone1', 'weight': 2, 'pitch': .9}
        alias = {'type': 'event', 'name': 'block.stone.step'}
        events = {
            'block.stone.step': {'sounds': [local, 'step/stone2', 'random/unavailable'],
                                 'subtitle': 'subtitles.block.generic.footsteps'},
            'ref': {'sounds': [alias]},
        }
        sound_path = 'minecraft/sounds.json'
        allowed = {'minecraft/sounds/step/stone1.ogg': put(b'first'),
                   'minecraft/sounds/step/stone2.ogg': put(b'second')}
        shared = put(b'one object with two paths')
        other = {sound_path: put(ws.json_bytes(events)), 'test/one': shared, 'test/two': shared}
        missing = {'minecraft/sounds/random/unavailable.ogg': {'hash': '0' * 40, 'size': 23}}
        source = {'objects': {**other, **allowed, **missing}}
        upstream = self.station.cache / 'assets-index-17.json'
        ws.write_json(upstream, source)
        index = {'id': '17', 'sha1': ws.digest(upstream, 'sha1'), 'url': 'unused'}
        locks = self.root / 'locks'
        ws.write_json(locks / 'assets.lock.json', {'index': index, 'excludeExtensions': ['.ogg']})
        ws.write_json(locks / 'effects.lock.json', {'objects': allowed, 'indexSHA1': index['sha1']})
        ws.write_json(locks / 'mods.lock.json', {'mods': []})

        def read(obj):
            sha = obj['hash']
            path = assets / 'objects' / sha[:2] / sha
            self.assertEqual(ws.digest(path, 'sha1'), sha)
            self.assertEqual(path.stat().st_size, obj['size'])
            return json.loads(path.read_bytes())

        with mock.patch.object(ws, 'PROJECT', self.root):
            for effects in (False, True, False):  # cached effects must also disappear on return
                self.station.game_resources(effects=effects)
                props = self.station.build_dir / 'moddev/minecraft_assets.properties'
                active = props.read_text().split('asset_index=')[1].strip()
                self.assertNotEqual(active, '17')
                visible = json.loads((assets / 'indexes' / (active + '.json')).read_bytes())['objects']
                self.assertEqual(set(visible), set(other) | (set(allowed) if effects else set()))
                filtered = read(visible[sound_path])
                self.assertEqual(filtered['block.stone.step']['sounds'], [local, 'step/stone2'] if effects else [])
                self.assertEqual(filtered['block.stone.step']['subtitle'], events['block.stone.step']['subtitle'])
                self.assertEqual(filtered['ref'], events['ref'])
                self.assertEqual(read(other[sound_path]), events)
                self.assertEqual(ws.digest(upstream, 'sha1'), index['sha1'])

    def test_effect_subset_checks_index_bytes_and_rejects_music(self):
        original = json.loads((ws.PROJECT / 'locks/effects.lock.json').read_text())
        assets = copy.deepcopy(original['objects'])
        self.assertTrue(any('/step/' in k for k in assets))
        self.assertEqual(ws.effect_objects(assets, original['indexSHA1']), assets)
        with self.assertRaisesRegex(RuntimeError, 'pinned asset index'):
            ws.effect_objects(assets, '0' * 40)
        changed = copy.deepcopy(assets)
        changed[next(iter(changed))]['hash'] = '0' * 40
        with self.assertRaisesRegex(RuntimeError, 'differs'):
            ws.effect_objects(changed, original['indexSHA1'])
        lock = self.root / 'locks/effects.lock.json'
        for forbidden in ('minecraft/sounds/music/game/test.ogg',
                          'minecraft/sounds/records/test.ogg',
                          'minecraft/sounds/step/../music.ogg'):
            data = copy.deepcopy(original)
            data['objects'][forbidden] = dict(hash='a' * 40, size=42)
            ws.write_json(lock, data)
            with self.subTest(name=forbidden), mock.patch.object(ws, 'PROJECT', self.root):
                with self.assertRaisesRegex(RuntimeError, 'differs'):
                    ws.effect_objects(data['objects'], data['indexSHA1'])


class Toolchain(Scratch):
    def test_profile_owner_blocks_another_process_before_gradle_and_releases_on_error(self):
        script = '''
import pathlib,sys
sys.path.insert(0,sys.argv[1])
from workstation import Workstation
try:
    Workstation(pathlib.Path(sys.argv[2]), offline=True).build()
except RuntimeError as exc:
    print(exc)
    sys.exit(3)
'''
        args = [sys.executable, '-B', '-c', script,
                str(Path(ws.__file__).parent), str(self.station.root)]
        with self.assertRaisesRegex(ValueError, 'interrupted'):
            with self.station.operation():
                with self.station.operation():  # the launcher and client share one owner
                    result = subprocess.run(args, capture_output=True, text=True, timeout=5)
                    self.assertEqual(result.returncode, 3)
                    self.assertIn('workstation is in use', result.stdout)
                    self.assertFalse((self.station.root / 'machine').exists())
                raise ValueError('interrupted')
        with ws.Workstation(self.station.root, offline=True).operation():
            pass

    def test_existing_unicode_state_keeps_one_world_and_one_runtime(self):
        requested = self.root / "工作 目录" / "会话 B"
        ws.write_json(requested / "toolchain/READY.json", {"schema": 1})
        level = Path("run/saves/菠萝 小屋/level.dat")
        (requested / level).parent.mkdir(parents=True)
        (requested / level).write_bytes(b"before")
        identity = (requested / level).stat().st_ino

        station = ws.Workstation(requested, offline=True)
        self.assertTrue(requested.is_symlink())
        self.assertEqual(requested.resolve(), station.root)
        self.assertTrue(str(station.root).isascii())
        self.assertNotRegex(str(station.root), r"\s")
        self.assertEqual((station.root / level).stat().st_ino, identity)
        self.assertEqual((station.root / level).read_bytes(), b"before")
        (requested / level).write_bytes(b"after")
        for entry in (requested, station.root, requested):
            reopened = ws.Workstation(entry, offline=True)
            self.assertEqual(reopened.root, station.root)
            self.assertEqual((reopened.root / level).read_bytes(), b"after")
            self.assertNotIn(str(requested), " ".join(reopened.gradle_args(["runClient"])))
            self.assertNotEqual(reopened.env()["GRADLE_USER_HOME"], self.station.env()["GRADLE_USER_HOME"])

    def test_gradle_offline_and_state_paths(self):
        other = ws.Workstation(self.root / "会话 B")
        for station in [self.station, other]:
            for task in ("build", "runClient"):
                args = station.gradle_args([task])
                self.assertEqual("--offline" in args, station.offline)
                cache = Path(args[args.index("--project-cache-dir") + 1])
                self.assertTrue(cache.is_relative_to(station.root))
                self.assertIn("-PworkstationBuildDir=" + str(station.build_dir), args)
                self.assertIn("-PworkstationGameDir=" + str(station.run), args)
            home = Path(station.env()["GRADLE_USER_HOME"])
            self.assertTrue(home.is_relative_to(station.root))

    def test_repair_uses_bundle_preserves_world_and_jdk_license_link(self):
        station = self.station
        world = self.make_world()
        tools = copy.deepcopy(ws.LOCK["toolchain"])
        jdk = tools["jdk"]["directory"]
        java = tar_bytes({jdk + "/bin/java": b"java", jdk + "/bin/javac": b"javac",
                          jdk + "/lib/server/libjvm.so": b"jvm", jdk + "/lib/modules": b"modules",
                          jdk + "/legal/base/LICENSE": b"license",
                          jdk + "/legal/other/LICENSE": "../base/LICENSE"})
        buffer = io.BytesIO()
        with zipfile.ZipFile(buffer, "w") as gradle:
            entry = zipfile.ZipInfo(tools["gradle"]["directory"] + "/bin/gradle")
            entry.external_attr = (stat.S_IFREG | 0o755) << 16
            gradle.writestr(entry, b"gradle")
            spec = tools["gradle"]
            gradle.writestr(f"{spec['directory']}/lib/gradle-launcher-{spec['version']}.jar", b"launcher")
        members = {"display/bin/" + name: name.encode() for name in ("Xvfb", "xauth", "xclip", "glxinfo")}
        for name, data in [("jdk", java), ("gradle", buffer.getvalue())]:
            tools[name].update(sha256=hashlib.sha256(data).hexdigest(), size=len(data))
            members["archives/" + tools[name]["filename"]] = data
        bundle = self.root / "tools.tar"
        bundle.write_bytes(tar_bytes(members))
        self.enterContext(mock.patch.dict(ws.LOCK, toolchain=tools, bundle={"sha256": ws.digest(bundle)}))
        self.enterContext(mock.patch.object(station, "configure_machine"))
        station.restore_tools(bundle)
        ready = station.runtime / "READY.json"
        server = station.runtime / "display/bin/Xvfb"
        pristine = ready.read_bytes()
        self.assertEqual(len(json.loads(pristine)["files"]), 10)
        with mock.patch.object(ws, "extract_tar", side_effect=AssertionError("unexpected reinstall")):
            station.restore_tools(bundle)
        for damage in ["invalid-json", "invalid-structure", "omitted", "extra", "missing", "corrupt"]:
            with self.subTest(damage=damage):
                ready.write_bytes(pristine)
                server.write_bytes(b"Xvfb")
                server.chmod(0o755)
                if damage == "invalid-json":
                    ready.write_text("{")
                elif damage == "invalid-structure":
                    ready.write_text("[]")
                elif damage in ("omitted", "extra"):
                    marker = json.loads(pristine)
                    if damage == "omitted":
                        del marker["files"]["display/bin/Xvfb"]
                    else:
                        marker["files"]["unexpected"] = "0" * 64
                    ready.write_text(json.dumps(marker))
                elif damage == "missing":
                    server.unlink()
                else:
                    server.write_bytes(b"broken")
                station.restore_tools(bundle)
                self.assertEqual(json.loads(ready.read_text()), json.loads(pristine))
                self.assertEqual(server.read_bytes(), b"Xvfb")
                self.assertTrue(os.access(server, os.X_OK))
                self.assertEqual((station.jdk / "legal/other/LICENSE").read_bytes(), b"license")
                self.assertEqual((world / "level.dat").read_bytes(), b"progress")
        for name in ("Xvfb", "xauth", "glxinfo", "xclip"):
            with self.subTest(lost_execute_permission=name):
                path = station.runtime / "display/bin" / name
                path.chmod(0o644)
                station.restore_tools(bundle)
                self.assertTrue(os.access(path, os.X_OK))
        del members["display/bin/xclip"]
        bundle.write_bytes(tar_bytes(members))
        with mock.patch.dict(ws.LOCK, bundle={"sha256": ws.digest(bundle)}):
            with self.assertRaises(RuntimeError):
                station.restore_tools(bundle)
        self.assertEqual(ready.read_bytes(), pristine)
        self.assertEqual((station.runtime / "display/bin/xclip").read_bytes(), b"xclip")
        self.assertEqual((world / "level.dat").read_bytes(), b"progress")


class Worlds(Scratch):
    def test_backup_restore_and_refuse_overwrite(self):
        world = self.make_world()
        backup = self.station.backup(world.name)
        self.assertEqual(json.loads(backup.with_suffix(".json").read_text())["sha256"], ws.digest(backup))
        with zipfile.ZipFile(backup) as archive:
            self.assertEqual(set(archive.namelist()), {"level.dat", "region/r.0.0.mca"})
        (world / "level.dat").write_bytes(b"newer")
        with self.assertRaises(RuntimeError):
            self.station.restore_world(backup, world.name)
        self.assertEqual((world / "level.dat").read_bytes(), b"newer")
        self.station.restore_world(backup, "副本")
        self.assertEqual((self.saves / "副本/level.dat").read_bytes(), b"progress")
        with zipfile.ZipFile(backup, "w") as archive:
            archive.writestr("level.dat", b"different but valid ZIP")
        with self.assertRaises(RuntimeError):
            self.station.restore_world(backup, "tampered")
        self.assertFalse((self.saves / "tampered").exists())

    def test_running_world_cannot_be_backed_up(self):
        world = self.make_world()
        # POSIX record locks are per process. A second process models the live client.
        program = ("import fcntl,sys; f=open(sys.argv[1], 'r+b'); "
                   "fcntl.lockf(f,fcntl.LOCK_EX); print('locked',flush=True); sys.stdin.read()")
        with subprocess.Popen([sys.executable, "-I", "-c", program, world / "session.lock"],
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE) as owner:
            try:
                self.assertTrue(select.select([owner.stdout], [], [], 5)[0])
                self.assertEqual(owner.stdout.readline(), b"locked\n")
                with self.assertRaises(RuntimeError):
                    self.station.backup(world.name)
            finally:
                owner.stdin.close()
        self.assertTrue(self.station.backup(world.name).is_file())

    def test_failed_backup_is_never_published(self):
        world = self.make_world()
        (world / "z-link").symlink_to(world / "level.dat")
        with self.assertRaises(RuntimeError):
            self.station.backup(world.name)
        self.assertEqual(list((self.station.root / "world-backups").glob("*")), [])

    def test_world_paths_stay_in_saves(self):
        world = self.make_world()
        backup = self.station.backup(world.name)
        (self.saves / "alias").symlink_to(world)
        (self.saves / "missing").symlink_to(self.saves / "other")
        for name in [".", "..", "alias", "missing", "../saves/" + world.name, str(world)]:
            with self.subTest(name=name):
                with self.assertRaises((RuntimeError, ValueError)):
                    self.station.backup(name)
                with self.assertRaises((RuntimeError, ValueError)):
                    self.station.restore_world(backup, name)
        self.assertFalse((self.saves / "other").exists())

    def test_demo_failed_extraction_then_retry_preserves_progress(self):
        world = self.saves / "Pineapple Cloud Probe"
        def interrupted(source, stage):
            incomplete = stage / "overrides/saves" / world.name
            incomplete.mkdir(parents=True)
            (incomplete / "level.dat").write_bytes(b"partial")
            raise OSError("interrupted unpack")

        with mock.patch.object(ws, "extract_zip", side_effect=interrupted):
            with self.assertRaises(OSError):
                self.station.demo()
        self.assertFalse(world.exists())
        self.assertEqual(list(self.station.root.glob("demo-*")), [])
        options = self.station.run / "options.txt"
        options.parent.mkdir(exist_ok=True)
        options.write_text("renderDistance:3\n")
        self.station.demo()
        self.assertTrue((world / "level.dat").is_file())
        self.assertIn("file/PineappleProbe", options.read_text())
        self.assertIn("renderDistance:3", options.read_text())
        (world / "level.dat").write_bytes(b"player-progress")
        self.station.demo()
        self.assertEqual(options.read_text().count("resourcePacks:"), 1)
        self.assertEqual((world / "level.dat").read_bytes(), b"player-progress")


if __name__ == "__main__":
    unittest.main()
