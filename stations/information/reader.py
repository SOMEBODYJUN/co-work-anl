"""Use TrendRadar's own configuration format, one-shot collector and stdio server."""
import json
import os
from pathlib import Path
import sqlite3
import subprocess as sp

COMPOSE = Path(__file__).with_name('compose.yml')
DEFAULT = {'id': 'hackernews', 'name': '技术 · Hacker News', 'url': 'http://rsshub:1200/hackernews/best'}


def configure(path, feeds):
    # Deliberately opt in only to a chosen feed. Upstream fills defaults for all other settings.
    value = {
        'app': {'timezone': 'Asia/Shanghai', 'show_version_update': False},
        'schedule': {'enabled': False},
        'platforms': {'enabled': False, 'sources': []},
        'rss': {'enabled': True, 'freshness_filter': {'enabled': False, 'max_age_days': 0},
                'feeds': feeds},
        'web_search': {'enabled': False},
        'report': {'mode': 'current', 'display_mode': 'platform'},
        'filter': {'method': 'keyword'},
        'notification': {'enabled': False},
        'storage': {'backend': 'local', 'local': {'data_dir': 'output', 'retention_days': 0},
                    'formats': {'sqlite': True, 'html': True, 'txt': False}},
        'ai_analysis': {'enabled': False}, 'ai_translation': {'enabled': False},
    }
    # JSON is valid YAML, and remains editable in the native editor. Preserve the user's files.
    path.mkdir(parents=True, exist_ok=True)
    if not (path / 'config.yaml').exists():
        (path / 'config.yaml').write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n',
                                         encoding='utf-8')
    if not (path / 'frequency_words.txt').exists():
        (path / 'frequency_words.txt').write_text('[GLOBAL_FILTER]\n\n[WORD_GROUPS]\n', encoding='utf-8')


def command(data):
    os.environ['STATION_DATA'] = str(data.resolve())
    if hasattr(os, 'getuid'):
        os.environ['COLLECT_USER'] = f'{os.getuid()}:{os.getgid()}'
    return [os.environ.get('PP_DOCKER_EXE', 'docker'), 'compose', '-f', str(COMPOSE)]


def latest(output):
    history = sorted((output / 'rss').glob('????-??-??.db'))
    if not history:
        raise RuntimeError('尚无采集记录，请检查网络与订阅地址')
    with sqlite3.connect(history[-1].resolve().as_uri() + '?mode=ro', uri=True) as db:
        rows = db.execute('''SELECT c.crawl_time, s.feed_id, s.status, f.name,
                (SELECT count(*) FROM rss_items i WHERE i.feed_id=s.feed_id) AS today
                FROM rss_crawl_status s JOIN rss_crawl_records c ON c.id=s.crawl_record_id
                LEFT JOIN rss_feeds f ON f.id=s.feed_id
                WHERE c.crawl_time=(SELECT max(crawl_time) FROM rss_crawl_records)
                ORDER BY s.feed_id''').fetchall()
    return history[-1], rows


def collect(data):
    output = data / 'output'
    (output / '.root-index.html').touch(exist_ok=True)
    report = output / 'index.html'
    previous = report.stat().st_mtime_ns if report.is_file() else None
    cmd = command(data)
    try:
        sp.run(cmd + ['up', '--wait', '--wait-timeout', '155', 'rsshub'], check=True)
        sp.run(cmd + ['run', '--no-deps', '--rm', '-T', 'collect'], check=True)
    finally:
        # No idle Docker service between reads. stdio sessions have no network.
        sp.run(cmd + ['stop', 'rsshub'], check=True)
    history, rows = latest(output)
    print(history.stem, rows)
    if not any(row[2] == 'success' for row in rows):
        raise RuntimeError('订阅均未成功。历史报告保留在 output/html。')
    if not report.exists() or previous == report.stat().st_mtime_ns:
        raise RuntimeError('本轮没有新报告。请查看抓取状态和关键词筛选。')
    return report


def mcp(data):
    return command(data) + ['run', '--rm', '--no-deps', '-T', 'query']


def import_subscriptions(data, app, path):
    """Accept only the editor's feed and keyword choices, never its .env or delivery credentials."""
    import re
    import sys
    import zipfile
    import urllib.parse
    sys.path.insert(0, str(app / 'lib'))
    import yaml
    frequency = None
    if path.suffix.lower() == '.zip':
        with zipfile.ZipFile(path) as archive:
            name = 'config/config.yaml'
            words = 'config/frequency_words.txt'
            if archive.namelist().count(name) != 1 or archive.getinfo(name).file_size > 1_000_000:
                raise ValueError('请选择原版编辑器导出的 config.zip')
            content = archive.read(name)
            if words in archive.namelist():
                if archive.getinfo(words).file_size > 1_000_000:
                    raise ValueError('词表过大')
                frequency = archive.read(words).decode('utf-8-sig')
    elif path.suffix.lower() in ('.yaml', '.yml') and path.stat().st_size <= 1_000_000:
        content = path.read_bytes()
    else:
        raise ValueError('请选择原版编辑器导出的 config.zip 或 config.yaml')
    rss = yaml.safe_load(content)['rss']
    selected, identifiers = [], set()
    for feed in rss['feeds']:
        key = feed['id']
        if not re.fullmatch(r'[a-zA-Z0-9_-]{1,100}', key) or key in identifiers:
            raise ValueError('订阅 ID 需唯一，只支持英文、数字、短横线和下划线')
        identifiers.add(key)
        url = urllib.parse.urlsplit(feed['url'])
        if (url.username or url.password or not url.hostname or
                (url.scheme != 'https' and (url.scheme, url.netloc) != ('http', 'rsshub:1200'))):
            raise ValueError('请使用无凭证的 HTTPS 订阅，或 http://rsshub:1200/ 开头的本机路由')
        if not isinstance(feed.get('enabled', True), bool) or not str(feed['name']).strip():
            raise ValueError('订阅名或启用状态无效')
        selected.append({k: feed[k] for k in ('id', 'name', 'url', 'enabled', 'max_age_days', 'max_items') if k in feed})
    if not rss.get('enabled') or not any(f.get('enabled', True) for f in selected):
        raise ValueError('至少选择一个启用的 RSS 订阅源')
    active = data / 'config/config.yaml'
    current = yaml.safe_load(active.read_bytes())
    current['rss']['feeds'] = selected
    if 'freshness_filter' in rss:
        current['rss']['freshness_filter'] = rss['freshness_filter']
    update = {active: yaml.safe_dump(current, allow_unicode=True, sort_keys=False)}
    if frequency is not None:
        update[active.with_name('frequency_words.txt')] = frequency
    for filename, text in update.items():
        temp = filename.with_suffix('.next')
        temp.write_text(text, encoding='utf-8')
        filename.with_suffix(filename.suffix + '.previous').write_bytes(filename.read_bytes())
        temp.replace(filename)
    print(f'已更新 {len(selected)} 个订阅源。保持原有通知、AI 和存储设置。')
