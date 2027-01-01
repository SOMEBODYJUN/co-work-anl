#!/usr/bin/env python3
"""Compile authored rectangle/anchor manifests without drawing or resampling art."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ART = ROOT / 'artwork/pineapple/neighborhood-0.4.0'
OUT = ROOT / 'integrations/pineapple-neighborhood/assets'

def compile_art(partial=False):
    atlas = {'version': 2, 'frames': {}, 'clips': {}, 'scenes': {}, 'contacts': {}, 'sheets': {}}
    candidates = {}
    if partial:
        baseline = ROOT / '.state/legacy-neighborhood-atlas.json'
        if not baseline.exists():
            baseline.parent.mkdir(exist_ok=True)
            shutil.copyfile(OUT / 'atlas.json', baseline)
        old = json.loads(baseline.read_text())
        atlas['frames'].update(old['frames']); atlas['clips'].update(old['clips'])
        for file in old['sheets']:
            candidates[file] = OUT / file
    for name in ('characters', 'environments'):
        folder = ART / name
        data = json.loads((folder / 'manifest.json').read_text())
        # A newly authored complete frame must never inherit a near rim from
        # the old reduced atlas. That would paint the old furniture over it.
        for key in data.get('frames', {}):
            for suffix in ('.back', '.front'):
                old_key = key + suffix
                if old_key not in data['frames']:
                    atlas['frames'].pop(old_key, None)
        for section in ('frames', 'clips', 'scenes', 'contacts'):
            atlas[section].update(data.get(section, {}))
        for key, target in data.get('aliases', {}).items():
            if key not in data.get('frames', {}) and target in atlas['frames']:
                atlas['frames'][key] = dict(atlas['frames'][target])
        files = {f['file'] for f in data.get('frames', {}).values()}
        files.update(p['file'] for scene in data.get('scenes', {}).values() for p in scene)
        for file in files:
            locations = [folder/'generated'/file, folder/file, folder/'sources'/file]
            path = next((p for p in locations if p.is_file()), None)
            if path is None:
                raise ValueError(f'Missing authored image {file}')
            if file in candidates and candidates[file].read_bytes() != path.read_bytes():
                raise ValueError(f'Conflicting image {file}')
            candidates[file] = path
    referenced = {f['file'] for f in atlas['frames'].values()}
    referenced.update(p['file'] for scene in atlas['scenes'].values() for p in scene)
    for file in sorted(referenced):
        path = candidates[file]; raw = path.read_bytes()
        if raw[:8] != b'\x89PNG\r\n\x1a\n' or raw[24:29] != bytes.fromhex('0806000000'):
            raise ValueError(f'Expected 8-bit RGBA original PNG: {file}')
        width, height = int.from_bytes(raw[16:20], 'big'), int.from_bytes(raw[20:24], 'big')
        count = sum(f['file'] == file for f in atlas['frames'].values())
        atlas['sheets'][file] = {'width': width, 'height': height, 'sha256': hashlib.sha256(raw).hexdigest(), 'count': count}
        if path.resolve() != (OUT/file).resolve():
            shutil.copyfile(path, OUT/file)
    legacy = sorted(k for k, f in atlas['frames'].items() if 'worldScale' not in f)
    atlas['build'] = {'partial': partial, 'legacyFrames': legacy,
                      'method': 'source rectangles, anchors and physical scale; no image resampling or palette reduction'}
    if not partial:
        for scene in ('W001', 'W002', 'W004', 'W005', 'S6-001'):
            if not atlas['scenes'].get(scene):
                raise ValueError(f'Missing generated scene {scene}')
        if legacy:
            raise ValueError('Unscaled legacy art in final atlas: '+', '.join(legacy[:10]))
        for actor in ('owner', 'dog'):
            for direction in ('N', 'NE', 'E', 'SE', 'S', 'SW', 'W', 'NW'):
                key = f'{actor}.walk.{direction}'
                if len(atlas['clips'][key]['frames']) < 8:
                    raise ValueError(f'Missing eight-frame locomotion: {key}')
    for key, clip in atlas['clips'].items():
        if not clip['frames'] or any(f not in atlas['frames'] for f in clip['frames']):
            raise ValueError(f'Incomplete animation {key}')
    (OUT/'atlas.json').write_text(json.dumps(atlas, ensure_ascii=False, indent=2)+'\n')
    if not partial:
        for path in OUT.glob('*.png'):
            if path.name not in referenced:
                path.unlink()
    print(json.dumps({'partial': partial, 'sheets': len(referenced), 'frames': len(atlas['frames']),
                      'clips': len(atlas['clips']), 'legacyFrames': len(legacy)}, ensure_ascii=False))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--partial', action='store_true', help='Development preview only; never package as a release')
    compile_art(parser.parse_args().partial)
