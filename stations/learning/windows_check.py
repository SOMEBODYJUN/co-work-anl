"""Exercise the same archives and interpreter used by the workstation."""
from pathlib import Path
import json
import os
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[2]
HERE = ROOT / 'stations/learning'
node = next(ROOT.glob('node-v*-win-x64/node.exe'))
# PDF4QT's Windows distribution ships qwindows.dll only.
os.environ['QT_QPA_PLATFORM'] = 'windows'
os.environ['OPENBLAS_NUM_THREADS'] = '2'

with tempfile.TemporaryDirectory(prefix='学习 空格-') as folder:
    base = Path(folder)
    config = base / 'host'
    config.mkdir()
    (config / 'skills.json').write_text('{"untouched":42}', encoding='utf-8')
    def action(*arguments):
        cmd = [sys.executable, '-I', '-X', 'utf8', HERE / 'entry.py', '--home', base / 'study',
               '--assets', ROOT / 'payloads', '--packages', base / 'pkg',
               '--config-root', config, '--node', node, '--no-obsidian', *arguments]
        print('Running', *arguments, flush=True)
        timeout = 480 if arguments[0] in ('install', 'qlib') else 200 if arguments[0] == 'ocr' else 90
        output = subprocess.check_output(cmd, timeout=timeout).decode('utf-8', 'replace')
        print(*arguments, output[:1500], flush=True)
        return output
    action('check')
    action('install')
    action('install')
    skills = json.loads((config / 'skills.json').read_text(encoding='utf-8'))
    assert skills['untouched'] == 42 and len(skills['inherits']) == 1
    catalog = json.loads(Path(skills['inherits'][0]['path']).read_text(encoding='utf-8'))
    assert len(catalog['entries']) == 6
    assert all((Path(e['path']) / 'SKILL.md').is_file() for e in catalog['entries'])
    assert '65.9' in action('query')
    assert '1.0.169' in action('officecli', '--version')
    report = base / 'written.docx'
    action('pandoc', HERE / 'report.md', '--resource-path', HERE, '-o', report)
    assert 'four-observation' in action('officecli', 'view', report, 'text')
    action('officecli', 'validate', report)
    examples = ROOT / 'stations/ocr/examples'
    info = action('pdftool', 'info', examples / 'examples.pdf')
    assert '3' in info and 'Page count' in info
    subprocess.run([sys.executable, '-I', '-X', 'utf8', examples.parent / 'document_ai.py',
                    examples / 'examples.pdf', '--page', '2'], check=True)
    assert 'frac' in action('ocr', examples / 'formula-1.png')
    assert 'int_' in action('ocr', examples / 'examples.pdf', '--page', '3')
    assert '1.050486' in action('qlib')
