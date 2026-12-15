"""Check desktop portal response size after a sequence of ordinary exports."""

import errno
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import time
from types import SimpleNamespace


PROJECT = Path(__file__).resolve().parents[4]


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, PROJECT / 'internal' / 'cage' / filename)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def portal_reply(handler, broker):
    # Exercise the production handler and serialization with an in-memory sink.
    request = object.__new__(handler)
    request.command = 'GET'
    request.path = '/requests'
    request.server = SimpleNamespace(broker=broker)
    request.wfile = io.BytesIO()
    headers = {}
    status = []
    request.send_response = status.append
    request.send_header = headers.__setitem__
    request.end_headers = lambda: None
    request.do_GET()
    body = request.wfile.getvalue()
    if status != [200] or int(headers['Content-Length']) != len(body):
        raise RuntimeError('Fixture could not obtain a complete portal response.')
    return body


def verify_exports(root, expected):
    entries = list(root.iterdir())
    if set(entry.name for entry in entries) != expected.keys():
        raise RuntimeError('Export directory has unexpected or missing files.')
    return sum(hashlib.sha256(entry.read_bytes()).hexdigest() == expected[entry.name] for entry in entries)


def export(manager, name, payload):
    staged = Path(manager.begin(name))
    staged.write_bytes(payload)
    deadline = time.monotonic() + 5
    while time.monotonic() < deadline:
        item = manager.snapshot()[0]
        if item['state'] == 'saved':
            return
        if item['state'] == 'failed':
            raise RuntimeError(item['error'])
        time.sleep(0.01)
    raise RuntimeError('Download observer did not reach a terminal state.')


def check_downloads():
    receiver = load_module('audit_receipts_portal', 'desktop-files.py')
    downloads = load_module('audit_receipts_downloads', 'desktop-downloads.py')
    copy = load_module('audit_receipts_copy', 'save-download.py')
    bridge = (PROJECT / 'internal' / 'workbench' / 'file_input.go').read_text(encoding='utf-8')
    # Fail setup if the production bridge expression changes, so the evidence
    # cannot silently keep relying on an obsolete response limit.
    rejection = re.search(r'case len\(data\) > (\d+):', bridge)
    if not rejection:
        raise RuntimeError('The file bridge limit changed. Recheck the actual acceptance path.')
    limit = int(rejection[1])
    results = []
    with tempfile.TemporaryDirectory(prefix='.receipts-downloads-', dir=Path.cwd()) as directory:
        root = Path(directory)
        workspace = root / 'project'
        for stage in ('plans', 'design', 'review', 'validation', 'release', 'findings', 'reruns', 'archive'):
            workspace /= stage + '-reviewed-project-acceptance-and-deliverable-history'
        workspace.mkdir(parents=True)
        manager = downloads.Downloads(root / 'downloads', str(workspace), copy.copy_to_workspace)
        expected = {}
        for index in range(50):
            name = f'{index:02d}-' + '生产审查和项目节点归档-' * 5 + '周报.txt'
            payload = f'Export {index}: completed project review.\n'.encode()
            export(manager, name, payload)
            expected[name] = hashlib.sha256(payload).hexdigest()
            if index not in (0, 49):
                continue
            restored = downloads.Downloads(manager.directory, str(workspace), copy.copy_to_workspace)
            broker = receiver.Broker(root / 'incoming', downloads=restored)
            chooser = broker.start('chooser', title='Select a project report')
            body = portal_reply(receiver.Handler, broker)
            state = json.loads(body)
            matches = verify_exports(workspace / 'Downloads', expected)
            chooser_present = [item['id'] for item in state['uploads']] == [chooser['id']]
            passed = chooser_present and len(body) <= limit and matches == len(expected)
            results.append({
                'id': 'F-02.control' if index == 0 else 'F-02',
                'status': 'PASS' if passed else 'FAIL',
                'expected': 'With intact exports retained, the pending file picker fits in the host file-bridge response.',
                'observed': {
                    'downloadsInReply': len(state['downloads']),
                    'filesVerifiedBySHA256': matches,
                    'pickerInGuestReply': chooser_present,
                    'replyBytes': len(body),
                    'hostLimitBytes': limit,
                },
            })
    return results


def main():
    try:
        if sys.platform != 'linux':
            raise OSError(errno.ENOSYS, 'Linux inotify is required.')
        observations = check_downloads()
    except OSError as error:
        if error.errno not in (errno.ENOSYS, errno.EPERM, errno.EACCES):
            raise
        observations = [{
            'id': 'F-02',
            'status': 'BLOCKED',
            'expected': 'The Linux download observer can monitor and publish fixtures.',
            'observed': str(error),
        }]
    print(json.dumps(observations, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except Exception as error:
        print(f'Download audit could not run: {error}', file=sys.stderr)
        raise SystemExit(2) from error
