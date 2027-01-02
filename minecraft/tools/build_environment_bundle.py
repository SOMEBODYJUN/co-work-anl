#!/usr/bin/env python3
"""Maintainer: assemble redistributable SDK/display archives, never game caches."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import tarfile
import tempfile

from workstation import LOCK, REPO, PROJECT, digest, write_json

p = argparse.ArgumentParser()
p.add_argument('--download-cache', required=True, type=Path)
p.add_argument('--display-root', required=True, type=Path)
p.add_argument('--jdk-source', required=True, type=Path)
p.add_argument('--jcifs-sources', required=True, type=Path)
p.add_argument('--output', required=True, type=Path)
args = p.parse_args()
args.output.mkdir(parents=True, exist_ok=True)
with tempfile.TemporaryDirectory(prefix='bundle-', dir=args.output) as temp:
    stage = Path(temp)
    archives = stage / 'archives'
    archives.mkdir()
    for item in LOCK['toolchain'].values():
        source = args.download_cache / item['filename']
        if digest(source) != item['sha256']:
            raise RuntimeError('Tool archive mismatch: ' + item['filename'])
        shutil.copy2(source, archives / source.name)
    shutil.copytree(args.display_root, stage / 'display', symlinks=True)
    shutil.copytree(args.jcifs_sources, stage / 'sources/jcifs')
    write_json(stage / 'BUNDLE.json', {'schema': 1, 'platform': LOCK['supportedHost'],
                                     'toolchain': LOCK['toolchain'], 'sources': LOCK['sources'],
                                     'contents': 'Original SDK archives, prebuilt private display, licenses and corresponding display/jcifs sources.'})
    for relative in ['archives', 'display', 'sources']:
        for path in (stage / relative).rglob('*'):
            if path.is_symlink() and not path.resolve().is_relative_to(stage):
                raise RuntimeError('External bundle symlink: ' + str(path))
    target = args.output / 'MinecraftWorkstation-linux-x64-v1.tar.gz'
    with tarfile.open(target, 'w:gz', compresslevel=1) as archive:
        for path in sorted(stage.iterdir()):
            archive.add(path, arcname=path.name)
    source = LOCK.get('sourceDistribution', LOCK['sources']['jdk'])
    if digest(args.jdk_source) != source['sha256']:
        raise RuntimeError('Full JDK corresponding source checksum mismatch')
    source_target = args.output / source['filename']
    if args.jdk_source.resolve() != source_target.resolve():
        shutil.copy2(args.jdk_source, source_target)
    release_url = 'https://github.com/SOMEBODYJUN/co-work-anl/releases/download/' + LOCK['releaseTag'] + '/'
    manifest = {'schema': 1, 'releaseTag': LOCK['releaseTag'], 'assets': []}
    for path in [target, source_target]:
        if path.stat().st_size > 500_000_000:
            raise RuntimeError('Split the asset before publishing: ' + path.name)
        manifest['assets'].append({'filename': path.name, 'size': path.stat().st_size,
                                   'sha256': digest(path), 'url': release_url + path.name})
    write_json(args.output / 'environment-assets.json', manifest)
    print(json.dumps(manifest, indent=2))
