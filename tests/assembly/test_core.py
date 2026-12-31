"""Verify a real extracted runtime and exercise failure and upgrade semantics."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scripts'))
import build_core
import deploy


class Release(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='安装 回归-')
        self.addCleanup(tmp.cleanup)
        self.work = Path(tmp.name)
        self.src = self.work / '发行 目录'
        self.dst = self.work / '本机 应用'

    def test_core(self):
        # The build operates on a staging tree, not on the checkout.
        sources = build_core.catalog(ROOT)['files']
        for name in sources:
            path = self.src / name
            path.parent.mkdir(exist_ok=True, parents=True)
            shutil.copyfile(ROOT / name, path)
        for name in ('.git/config', 'scripts/dev.py', 'native/new.cpp', 'docs/handbook/token.md',
                     'stations/cloud/secret.json', 'stations/data/__pycache__/demo.pyc'):
            path = self.src / name
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text('excluded')
        zip_path = self.work / 'core.zip'
        build_core.build(self.src, zip_path)
        before = deploy.digest(zip_path)
        build_core.build(self.src, zip_path)
        self.assertEqual(deploy.digest(zip_path), before)
        with zipfile.ZipFile(zip_path) as package:
            self.assertEqual(set(package.namelist()), set(sources) | {build_core.INDEX})
            self.assertTrue({'stations/learning/methods/antv-g2-chart/SKILL.md',
                             'native/install-webview.ps1', 'stations/learning/ready.py',
                             'native/install-dock.ps1', 'scripts/launch.ps1'} <= sources.keys())
            self.assertFalse(any('pineapple' in n or 'maodie' in n for n in sources))
            source = self.work / '临时 解压'
            package.extractall(source)
        deploy.core(source, self.dst)
        deploy.core(source, self.dst)
        deploy.core(self.dst, self.dst)
        edited = self.dst / 'scripts/launch.ps1'
        changed = b'edited'
        edited.write_bytes(changed)
        (source / 'pp.cmd').write_bytes(b'new version')
        build_core.build(source)
        with self.assertRaisesRegex(ValueError, 'user-edited'):
            deploy.core(source, self.dst)
        self.assertEqual(edited.read_bytes(), changed)
        self.assertEqual(deploy.digest(self.dst / 'pp.cmd'), sources['pp.cmd'])
        edited.unlink()
        deploy.core(source, self.dst)
        self.assertEqual(deploy.digest(edited), sources['scripts/launch.ps1'])
        self.assertEqual((self.dst / 'pp.cmd').read_bytes(), b'new version')
        (source / 'pp.cmd').write_bytes(b'corrupted')
        with self.assertRaisesRegex(ValueError, 'Release file differs'):
            deploy.core(source, self.dst)
        self.assertEqual((self.dst / 'pp.cmd').read_bytes(), b'new version')

    def test_paths(self):
        for path in ('../x', 'C:/Windows', '/absolute', './a./x', 'con.txt', 'foo:x', 'a\\..\\c'):
            with self.assertRaises(ValueError):
                deploy.safe_path(self.work, path)

    def test_mcp(self):
        path = self.work / 'mcp_config.json'
        old = {'mcpServers': {'user': {'command': 'user'}}, 'preserve': 42}
        deploy.atomic_json(path, old)
        spec = {'command': sys.executable, 'args': ['-I', str(self.work)], 'env': {}}
        deploy.configure_ag(self.work, spec)
        obj = deploy.read_json(path)
        self.assertEqual(obj['mcpServers']['user'], old['mcpServers']['user'])
        self.assertTrue(obj['mcpServers']['trendradar']['disabled'])
        obj['mcpServers']['trendradar']['disabled'] = False
        deploy.atomic_json(path, obj)
        deploy.configure_ag(self.work, spec)
        self.assertEqual(deploy.read_json(path), obj)
        with self.assertRaises(ValueError):
            deploy.configure_ag(self.work, {**spec, 'command': 'other'})
        self.assertEqual(deploy.read_json(path), obj)
        self.assertEqual(deploy.read_json(path.with_name(path.name + '.before-personal-proxy')), old)

    def test_desktop(self):
        path = self.work / 'delivery/native-ui.json'
        def update(version):
            archive = self.work / 'fixture.zip'
            with zipfile.ZipFile(archive, 'w') as z:
                z.writestr('HarnessKit.exe', version.encode())
                z.writestr('NOTICE.md', version.encode())
            deploy.atomic_json(path, {'files': [{'file': archive.name, 'id': 'harnesskit',
                'bytes': archive.stat().st_size, 'sha256': deploy.digest(archive)}]})
        update('v1')
        desktop = deploy.desktop(self.work, self.work, self.dst)
        deploy.desktop(self.work, self.work, self.dst)
        desktop.parent.rename(desktop.parent.with_name('harnesskit.pp-replacing'))
        deploy.desktop(self.work, self.work, self.dst)
        update('v2')
        deploy.desktop(self.work, self.work, self.dst)
        self.assertEqual(desktop.read_bytes(), b'v2')
        (desktop.parent / 'user.txt').write_text('user')
        with self.assertRaisesRegex(ValueError, 'Unmanaged'):
            deploy.desktop(self.work, self.work, self.dst)
        self.assertEqual((desktop.parent / 'user.txt').read_text(), 'user')


if __name__ == '__main__':
    unittest.main(verbosity=2)
