#!/usr/bin/env python3
"""Maintainer-only: publish immutable environment assets to this project Release."""
import argparse
import json
from pathlib import Path
import re
import urllib.error
import urllib.parse
import urllib.request

from workstation import LOCK, REPO, context, digest, write_json

p = argparse.ArgumentParser()
p.add_argument('--token-file', type=Path, required=True)
p.add_argument('--directory', type=Path, required=True)
p.add_argument('--target', required=True, help='Exact pushed Git commit')
p.add_argument('--publish', action='store_true')
a = p.parse_args()
if a.token_file.resolve().is_relative_to(REPO):
    raise SystemExit('Keep the token file outside the repository')
tokens = set(re.findall(rb'(?:github_pat_|ghp_)[A-Za-z0-9_]{12,}', a.token_file.read_bytes()))
if len(tokens) != 1:
    raise SystemExit('Expected one GitHub token in the external file')
token = tokens.pop().decode()
base = 'https://api.github.com/repos/SOMEBODYJUN/co-work-anl'


def api(url, method='GET', payload=None, body=None, size=None):
    if urllib.parse.urlsplit(url).hostname not in ('api.github.com', 'uploads.github.com'):
        raise RuntimeError('Unexpected GitHub API host')
    headers = {'Authorization': 'Bearer ' + token, 'Accept': 'application/vnd.github+json',
               'X-GitHub-Api-Version': '2022-11-28', 'User-Agent': 'PineappleWorkstation/0.1'}
    if payload is not None:
        body = json.dumps(payload).encode()
        headers['Content-Type'] = 'application/json'
    elif body is not None:
        headers['Content-Type'] = 'application/octet-stream'
        headers['Content-Length'] = str(size)
    request = urllib.request.Request(url, data=body, method=method, headers=headers)
    with urllib.request.urlopen(request, context=context(), timeout=60) as response:
        return json.load(response)


release = None
receipt_path = a.directory / 'release-receipt.json'
if receipt_path.exists():
    receipt = json.loads(receipt_path.read_text())
    try:
        candidate = api(base + '/releases/' + str(receipt['releaseId']))
        if candidate['name'] == 'Minecraft Java cloud workstation environment v1':
            release = candidate
    except urllib.error.HTTPError as exc:
        if exc.code != 404: raise
if not release:
    try:
        release = api(base + '/releases/tags/' + LOCK['releaseTag'])
    except urllib.error.HTTPError as exc:
        if exc.code != 404: raise
        candidates = api(base + '/releases?per_page=100')
        release = next((r for r in candidates if r['tag_name'] == LOCK['releaseTag']), None)
if not release:
    release = api(base + '/releases', 'POST', {
        'tag_name': LOCK['releaseTag'], 'target_commitish': a.target,
        'name': 'Minecraft Java cloud workstation environment v1', 'draft': True,
        'make_latest': 'false', 'body':
        'Pinned Linux x86_64 / Debian 13 cloud development environment for the Pineapple Minecraft project.\n\n'
        'The SDK bundle includes original Temurin JDK21 and Gradle9.2.1 archives, a relocatable prebuilt private X display, '
        'licenses and display/jCIFS sources. The accompanying JDK build-source archive preserves all build source and license files; '
        'two MIDI test resources unrelated to building the JDK are omitted and documented.\n\n'
        'No Minecraft base game, game asset cache, account, token, local certificate store, proxy settings or personal saves are included. '
        'Use workstation.py on branch work/ai-workstation; its lock file verifies the bundle before restoring. '
        'This is a development environment, not the finished game world.'})
if not release['draft'] and release['tag_name'] != LOCK['releaseTag']:
    raise RuntimeError('An existing published release cannot be retagged')
write_json(receipt_path, {'releaseId': release['id'], 'url': release['html_url'], 'draft': release['draft']})
manifest = json.loads((a.directory / 'environment-assets.json').read_text())
assets = {x['name']: x for x in api(base + '/releases/' + str(release['id']) + '/assets?per_page=100')}
receipts = []
for entry in manifest['assets']:
    path = a.directory / entry['filename']
    if digest(path) != entry['sha256']:
        raise RuntimeError('Asset changed after manifest creation: ' + path.name)
    asset = assets.get(path.name)
    if asset is None:
        url = release['upload_url'].split('{', 1)[0] + '?' + urllib.parse.urlencode({'name': path.name})
        print('Uploading', path.name, path.stat().st_size, flush=True)
        with path.open('rb') as f:
            asset = api(url, 'POST', body=f, size=path.stat().st_size)
    if asset.get('size') != entry['size'] or asset.get('digest') != 'sha256:' + entry['sha256']:
        raise RuntimeError('Remote asset checksum differs; do not overwrite this release asset')
    receipts.append({'id': asset['id'], 'name': asset['name'], 'bytes': asset['size'],
                     'sha256': entry['sha256'], 'url': asset['browser_download_url']})
changes = {'tag_name': LOCK['releaseTag'], 'draft': release['draft'] and not a.publish, 'make_latest': 'false'}
if release['draft']:
    changes['target_commitish'] = a.target
release = api(base + '/releases/' + str(release['id']), 'PATCH', changes)
write_json(a.directory / 'release-receipt.json', {'releaseId': release['id'], 'url': release['html_url'],
           'draft': release['draft'], 'target': release.get('target_commitish', a.target), 'assets': receipts})
print('Environment release:', 'draft' if release['draft'] else 'published', release['html_url'])
