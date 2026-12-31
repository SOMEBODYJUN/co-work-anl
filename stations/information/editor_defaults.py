from pathlib import Path
import re
root=Path.cwd()
if not (root/'editor/package.json').is_file():
 raise SystemExit('Run in unpacked TrendRadar 93c400e source directory')
for suffix in ('', '.en'):
 path=root/'config'/f'config{suffix}.yaml'
 raw=path.read_text()
 for section in ('platforms','notification','ai_analysis','ai_translation'):
  raw=re.sub(r'(?m)(^'+section+r':\n(?:^\s*#[^\n]*\n|^\n)*  enabled:) true',r'\1 false',raw)
 raw=re.sub(r'show_version_update: true','show_version_update: false',raw)
 raw=re.sub(r'(?m)(^    enabled:) true',r'\1 false',raw,count=1)
 raw=re.sub(r'(?s)(\n  feeds:\n).*?\nweb_search:',r'''\1    - id: "hackernews"
      name: "技术 · Hacker News"
      url: "http://rsshub:1200/hackernews/best"

web_search:''',raw)
 raw=raw.replace('backend: "auto"','backend: "local"').replace('display_mode: "keyword"','display_mode: "platform"')
 path.write_text(raw)
 (root/'config'/f'frequency_words{suffix}.txt').write_text('[GLOBAL_FILTER]\n\n[WORD_GROUPS]\n')
