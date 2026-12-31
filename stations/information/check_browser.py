"""Test native RSSHub fixture against TrendRadar HTML, SQLite and real MCP calls."""
import io
import json
import os
from pathlib import Path
import sqlite3
import subprocess as sp
import sys
import tempfile

from playwright.sync_api import sync_playwright
from reader import collect, command, configure, latest, mcp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'monica'))
from oci import images


def check_mcp(data, title, url):
    with sp.Popen(mcp(data), stdin=sp.PIPE, stdout=sp.PIPE, text=True, encoding='utf-8') as proc:
        def rpc(method, params, number=None):
            doc = dict(jsonrpc='2.0', method=method, params=params)
            if number is not None:
                doc['id'] = number
            proc.stdin.write(json.dumps(doc) + '\n')
            proc.stdin.flush()
            if number is None:
                return
            for line in proc.stdout:
                reply = json.loads(line)
                if reply.get('id') == number:
                    assert 'error' not in reply, reply
                    return reply['result']
            raise RuntimeError('MCP session closed')

        result = rpc('initialize', {'protocolVersion': '2025-06-18', 'capabilities': {},
                     'clientInfo': {'name': 'station-test', 'version': '1.0'}}, 1)
        print(result['serverInfo'])
        rpc('notifications/initialized', {})
        names = {t['name'] for t in rpc('tools/list', {}, 2)['tools']}
        assert {'get_latest_rss', 'search_rss', 'get_rss_feeds_status'} <= names
        for i, (tool, args) in enumerate([('get_rss_feeds_status', {}),
                                         ('get_latest_rss', {'feeds': ['selected'], 'days': 2}),
                                         ('search_rss', {'keyword': title, 'feeds': ['selected']})], 3):
            result = rpc('tools/call', {'name': tool, 'arguments': args}, i)
            assert not result.get('isError'), result
            content = result['content'][0]['text']
            print(tool, content[:700])
            if tool == 'get_rss_feeds_status':
                assert 'selected' in content
            else:
                assert title in content and url in content
        proc.stdin.close()
        assert proc.wait(35) == 0


def check(data):
    configure(data / 'config', [{'id': 'selected', 'name': '测试 · RSSHub', 'url': 'http://rsshub:1200/test/filter'}])
    (data / 'output').mkdir()
    path = collect(data)
    db, rows = latest(data / 'output')
    assert rows[0][1:3] == ('selected', 'success')
    expected = ('Filter Title2', 'https://github.com/DIYgod/RSSHub/issues/0')
    with sqlite3.connect(db.as_uri() + '?mode=ro', uri=True) as conn:
        saved = conn.execute('SELECT title,url FROM rss_items WHERE feed_id="selected"').fetchall()
        print(saved)
        assert expected in saved
    snapshots = list((data / 'output/html' / db.stem).glob('*.html'))
    assert any(expected[0] in p.read_text(encoding='utf-8') for p in snapshots)
    with sync_playwright() as driver:
        browser = driver.chromium.launch()
        page = browser.new_page(viewport={'width': 1440, 'height': 1000})
        page.goto(path.as_uri(), wait_until='domcontentloaded')
        page.screenshot(path='evidence/trendradar.png', full_page=True)
        item = page.locator('a').filter(has_text=expected[0]).first
        item.wait_for(state='visible', timeout=10000)
        assert item.get_attribute('href') == expected[1]
        browser.close()
    check_mcp(data, *expected)
    print('Native RSSHub → TrendRadar SQLite + HTML + MCP query passed.')


if __name__ == '__main__':
    assert os.getenv('GITHUB_ACTIONS') == 'true'
    Path('evidence').mkdir(exist_ok=True)
    images(['rsshub', 'trendradar-mcp'])
    with tempfile.TemporaryDirectory(prefix='RSS 订阅 ') as tmp:
        data = Path(tmp)
        try:
            check(data)
        finally:
            sp.run(command(data) + ['down'], check=True)
