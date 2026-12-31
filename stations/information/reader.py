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
    return ['docker', 'compose', '-f', str(COMPOSE)]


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
