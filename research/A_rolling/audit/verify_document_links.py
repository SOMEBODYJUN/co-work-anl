"""Check local Markdown links in the current handoff documents."""
from pathlib import Path
from datetime import datetime, timezone
from urllib.parse import unquote
import json
import re

ROOT = Path(__file__).resolve().parents[3]
MODULE = ROOT / 'research/A_rolling'
files = list(ROOT.glob('*.md')) + list(MODULE.glob('*.md'))
files += list((MODULE / 'prompts').glob('*.md'))
checks = []
missing = []
outside = []
for path in sorted(set(files)):
    content = re.sub(r'```[^\n]*\n.*?```', '', path.read_text(), flags=re.S)
    for target in re.findall(r'\[[^\]\n]+\]\(([^)\n]+)\)', content):
        target = target.strip().split(' "', 1)[0]
        if target.startswith(('#', 'https://', 'http://', 'mailto:')):
            continue
        if target.startswith('sandbox:'):
            resolved = Path(target.removeprefix('sandbox:').split('#', 1)[0]).resolve()
        else:
            resolved = (path.parent / unquote(target.split('#', 1)[0])).resolve()
        item = {'file': str(path.relative_to(ROOT)), 'target': target}
        checks.append(item)
        if not resolved.is_relative_to(ROOT.resolve()):
            outside.append(item)
        elif not resolved.exists():
            missing.append(item)
print(json.dumps({
    'checked_utc': datetime.now(timezone.utc).isoformat(),
    'documents': len(set(files)), 'local_links': len(checks),
    'missing': missing, 'outside_package': outside,
    'scope': 'Current root/module/prompt Markdown links outside fenced examples; archived historical documents are not current instructions.',
}, ensure_ascii=False, indent=2))
