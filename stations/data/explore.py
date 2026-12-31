"""One selected local file, DuckDB SQL and the original Graphic Walker interface."""
import argparse
import hashlib
import sys
from pathlib import Path
import os

for key in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[key] = '2'
for key in ('PYGWALKER_ENABLE_ASKVIZ', 'PYGWALKER_ENABLE_VLCHAT'):
    os.environ[key] = 'false'

import duckdb

SAMPLE = Path(__file__).with_name('study.csv')
DEFAULT = '''SELECT 学科, SUM(练习分钟) AS 分钟, SUM(正确次数) AS 正确, SUM(尝试次数) AS 尝试,
    ROUND(100.0 * SUM(正确次数)/NULLIF(SUM(尝试次数),0), 1) AS 正确率
    FROM data GROUP BY 学科 ORDER BY 学科'''


def read(source: Path, sql: str, limit: int):
    """Only the given data file is readable. Lock other external paths before evaluating SQL."""
    path = str(source.resolve(strict=True))
    if any(c in path for c in '*?[]') or not source.is_file():
        raise ValueError('请选择单个本地文件，文件路径不能含通配符或中括号。')
    if source.suffix.lower() == '.csv':
        fn = 'read_csv_auto'
    elif source.suffix.lower() == '.parquet':
        fn = 'read_parquet'
    else:
        raise ValueError('可读取 UTF-8 CSV 或 Parquet。')
    options = dict(threads=2, memory_limit='512MB', autoload_known_extensions=False,
                   autoinstall_known_extensions=False)
    with duckdb.connect(config=options) as db:
        # Whitelist the one input path in DuckDB before resolving user-supplied SQL.
        db.execute('SET allowed_paths = ?', [[path]])
        db.execute('SET enable_external_access = false')
        db.execute('SET lock_configuration = true')
        if fn == 'read_parquet':
            db.read_parquet(path).create_view('data')
        else:
            db.read_csv(path).create_view('data')
        statements = db.extract_statements(sql)
        if len(statements) != 1 or statements[0].type != duckdb.StatementType.SELECT:
            raise ValueError('一次只执行一条 SELECT 查询，表名为 data。')
        rel = db.sql(sql).limit(limit + 1)
        frame = rel.df()
        if len(frame) > limit:
            raise ValueError(f'查询结果超过 {limit} 行。请用 WHERE、GROUP BY 或 LIMIT 明确选取探索范围。')
        if frame.empty:
            raise ValueError('没有符合条件的行，请核对筛选条件。')
        if frame.memory_usage(index=True, deep=True).sum() > 80 * 1024 * 1024:
            raise ValueError('结果超过 80 MiB，请减少选择的列或先聚合。')
        return frame


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('source', nargs='?', type=Path, default=SAMPLE)
    parser.add_argument('--home', type=Path)
    parser.add_argument('--ready-file', type=Path)
    parser.add_argument('--sql')
    parser.add_argument('--query', action='store_true', help='print CSV without starting a server')
    args = parser.parse_args()
    sample = args.source.resolve() == SAMPLE.resolve()
    sql = args.sql or (DEFAULT if args.query and sample else 'SELECT * FROM data')
    frame = read(args.source, sql, 100000)
    if args.query:
        print(frame.to_csv(index=False, lineterminator='\n'), end='')
        return
    if not args.home:
        parser.error('请指定 --home 学习目录')
    import pygwalker as pyg
    # The 0.5.0.5 offline flag still fetches external badges and a map stylesheet.
    # Block these requests for the in-process renderer, keeping upstream wheels unmodified.
    from pygwalker.api import webserver
    from pygwalker.services import render
    webserver._MAX_HEALTH_TIMEOUT_SECONDS = 60
    if args.ready_file:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'learning'))
        from ready import publish
        # The upstream callback runs after the local server binds. Keep its auth cookie flow.
        def announce(address):
            publish(args.ready_file, address.replace('http://localhost:', 'http://127.0.0.1:', 1))
        webserver._open_browser = announce
    class LocalHandler(webserver._PygWalkerHandler):
        def end_headers(self):
            self.send_header('Content-Security-Policy',
                "default-src 'self'; connect-src 'self' data: blob:; img-src 'self' data: blob:; "
                "style-src 'self' 'unsafe-inline'; font-src 'self' data:; "
                "script-src 'self' 'unsafe-inline' 'unsafe-eval' blob:; worker-src 'self' blob:; "
                "object-src 'none'; frame-ancestors 'self'; base-uri 'self'")
            super().end_headers()
    webserver._PygWalkerHandler = LocalHandler
    js = render.GWALKER_SCRIPT
    # These three optional network elements have no public flag in this release.
    js = js.replace('w=[u,d,y];if(A.env', 'w=[d,y];if(A.env')
    js = js.replace('src:"https://imagedelivery.net/tSvh1MGEu9IgUanmf58srQ/b6bc899f-a129-4c3a-d08f-d406166d0c00/public",fallbackSrc:qVe', 'src:qVe,fallbackSrc:qVe')
    js = js.replace('b.createElement("link",{rel:"stylesheet",href:"https://unpkg.com/leaflet@1.9.4/dist/leaflet.css",integrity:"sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY=",crossOrigin:""})','null')
    render.GWALKER_SCRIPT_BASE64 = render.compress_data(js)
    pyg.GlobalVarManager.set_privacy('offline')
    pyg.GlobalVarManager.set_kanaries_api_key('')
    name = hashlib.sha256((str(args.source.resolve()) + '\0' + sql).encode()).hexdigest()[:16]
    folder = args.home / 'PyGWalker'
    folder.mkdir(parents=True, exist_ok=True)
    spec = folder / f'{name}.json'
    print('演示使用合成数据。' if sample else f'当前文件 {args.source.name}', flush=True)
    print(f'{len(frame)} 行。图表配置保存在 {spec}。关闭浏览器页面即可退出。', flush=True)
    webserver.walk(frame, spec=str(spec), kernel_computation=True, show_cloud_tool=False,
                   cloud_computation=False, i18nLang='zh-CN', auto_open=True, auto_shutdown=True)


if __name__ == '__main__':
    main()
