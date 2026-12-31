"""No personal files. Verify packaged local article extraction and daily-record minimization."""
from pathlib import Path
import argparse
import json
import subprocess as sp
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from health import summarize


def check(payloads, node):
    with tempfile.TemporaryDirectory(prefix='素材 样例 ') as temp:
        root = Path(temp)
        runner = Path(__file__).resolve().parents[1] / 'monica/station.py'
        sp.run([sys.executable, '-I', '-X', 'utf8', str(runner), 'trendradar', 'prepare',
                '--packages', str(root / '工具'), '--life', str(root / '生活'), '--payloads', str(payloads)], check=True)
        source = root / '已分享.html'
        source.write_text('''<html><head><title>展览安排</title></head><body>
        <p>无关导航</p><h1 id="activity-name">校史展来信</h1><span id="js_name">图书馆</span>
        <div id="js_content"><p>校史展将于星期五闭馆。</p><p>讲解在下午两点开始。</p>
        <script>mockNeverExecute()</script><p>![[不应嵌入]]</p></div></body></html>''', encoding='utf-8')
        target = root / '阅读.md'
        cmd = [node, str(Path(__file__).with_name('read.cjs')), str(source), str(target),
               str(root / '工具/ArticleReader')]
        sp.run(cmd, check=True)
        draft = target.read_text(encoding='utf-8')
        assert all(t in draft for t in ('校史展来信', '图书馆', '> 校史展将于星期五闭馆。', '## 我的想法'))
        assert all(t not in draft for t in ('无关导航', 'mockNeverExecute', '![[不应嵌入]]'))
        assert sp.run(cmd, capture_output=True).returncode and target.read_text(encoding='utf-8') == draft
        source.write_text('<html><body><article><h1>测试页</h1><p>由通用阅读器提取的正文。</p></article></body></html>',
                          encoding='utf-8')
        cmd[-2] = str(root / '普通文章.md')
        sp.run(cmd, check=True)
        assert '由通用阅读器提取的正文。' in Path(cmd[-2]).read_text(encoding='utf-8')
        files = []
        for i, steps in enumerate([4100, 5700, None], 1):
            record = dict(date=f'2026-06-0{i}', metadata={'timezone': 'Asia/Shanghai', 'source_device': 'PRIVATE'})
            if steps is not None:
                record['steps'] = dict(total_steps=steps, records_count=12)
            if i == 1:
                record['sleep'] = dict(total_duration_minutes=420, records_count=1, sleep_stages={})
            f = root / (record['date'] + '.json')
            f.write_text(json.dumps(record), encoding='utf-8')
            files.append(f)
        result = summarize(files + [files[0]])
        assert result['total_steps'] == {'observed_days': 2, 'missing_days': 1, 'mean': 4900}
        assert result['total_duration_minutes']['mean'] == 420
        assert 'PRIVATE' not in str(result)
        print('Shared article, generic Readability, no overwrite, missing days and health minimization passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('payloads', type=Path)
    parser.add_argument('--node', default='node')
    args = parser.parse_args()
    check(args.payloads.resolve(), args.node)
