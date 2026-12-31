"""Render the Chinese manual with the same pinned Pandoc shipped to Windows."""
import argparse
from pathlib import Path
import re
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs/handbook'


def render(program):
    version = subprocess.check_output([program, '--version'], text=True).splitlines()[0]
    if version != 'pandoc 3.15':
        raise ValueError('Use the release-pinned Pandoc 3.15')
    sources = sorted(DOCS.glob('*.md'))
    known = {p.name for p in sources}

    def links(match):
        target = match.group(1)
        if target.split('#', 1)[0] in known:
            target = target.replace('.md', '.html', 1)
        return '](' + target + ')'

    with tempfile.TemporaryDirectory(prefix='pp-handbook-') as folder:
        header = Path(folder) / 'header.html'
        header.write_text('<nav class="book-nav"><a href="index.html">Personal Handbook</a>'
                          '<span>PERSONAL PROXY · 3.3</span><a href="day.html">一天的使用导览</a></nav>', encoding='utf-8')
        footer = Path(folder) / 'footer.html'
        footer.write_text('<footer class="book-footer">Personal Proxy · 原生工具，按需使用'
                          '　<a href="index.html">回到目录</a></footer>', encoding='utf-8')
        for source in sources:
            content = source.read_text(encoding='utf-8-sig')
            first, _, rest = content.partition('\n')
            title = first.removeprefix('# ').strip()
            text = re.sub(r'\]\(([^)\s]+)\)', links, rest)
            subprocess.run([str(program), '--from=gfm+tex_math_dollars', '--to=html5', '--standalone',
                            '--math-method=mathml', '--embed-resources', '--resource-path=' + str(DOCS),
                            '--metadata=lang:zh-CN', '--metadata=title:' + title,
                            '--css=' + str(DOCS / 'book.css'), '--toc', '--toc-depth=2',
                            '--include-before-body=' + str(header), '--include-after-body=' + str(footer),
                            '--output=' + str(source.with_suffix('.html'))],
                           input=text, text=True, encoding='utf-8', check=True, cwd=DOCS)
            rendered = source.with_suffix('.html')
            rendered.write_text('\n'.join(line.rstrip() for line in rendered.read_text(encoding='utf-8').splitlines()) + '\n', encoding='utf-8')
    print(f'{len(sources)} offline handbook pages rendered with {version}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pandoc', type=Path, required=True)
    render(parser.parse_args().pandoc.resolve())
