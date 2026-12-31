"""Native editor → exported zip → original subscription file round trip."""
from pathlib import Path
import argparse
import tempfile
import sys
from types import SimpleNamespace
from playwright.sync_api import sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'monica'))
from station import install, reader


def test(payloads, browser, out):
    with tempfile.TemporaryDirectory(prefix='订阅 复核 ') as tmp:
        root = Path(tmp)
        data = root / '资料'
        app = install(SimpleNamespace(id='trendradar', payloads=payloads, packages=root / '应用'), data)
        target = root / 'trendradar-config.zip'
        with sync_playwright() as p:
            client = p.chromium.launch(**({'executable_path': browser} if browser else {}))
            page = client.new_page(viewport={'width': 1440, 'height': 980})
            page.set_default_timeout(12000)
            page.goto((app / 'editor/index.html').as_uri() + '?lang=zh&section=sources&tab=rss')
            page.get_by_text('添加自定义 RSS 源', exact=True).first.click()
            page.get_by_placeholder('例如：Hacker News 首页').fill('测试 · RSSHub')
            page.get_by_placeholder('https://example.com/feed.xml').fill('http://rsshub:1200/test/filter')
            page.get_by_placeholder('hacker-news', exact=True).fill('selected')
            page.get_by_text('添加到列表', exact=True).click()
            out.mkdir(exist_ok=True, parents=True)
            page.screenshot(path=out / 'reader-editor.png')
            page.get_by_text('配置', exact=True).first.click()
            page.get_by_role('button', name='导出全部配置').click()
            with page.expect_download() as pending:
                page.get_by_text('打包下载 config.zip', exact=True).click()
            pending.value.save_as(target)
            client.close()
        reader.import_subscriptions(data, app, target)
        import yaml
        settings = yaml.safe_load((data / 'config/config.yaml').read_bytes())
        assert {f['id'] for f in settings['rss']['feeds']} == {'selected', 'hackernews'}
        assert not any(settings[k]['enabled'] for k in ('notification', 'platforms', 'ai_analysis', 'ai_translation'))
        print('Native editor, RSS add, ZIP export, local selection and disabled external APIs passed.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('payloads', type=Path)
    parser.add_argument('--browser')
    parser.add_argument('--out', default=Path('evidence'), type=Path)
    args = parser.parse_args()
    test(args.payloads.resolve(), args.browser, args.out)
