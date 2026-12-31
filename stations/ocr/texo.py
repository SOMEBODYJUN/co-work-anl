"""Serve the bundled Texo build on loopback. The server only sends application assets."""
from __future__ import annotations
import argparse
import http.server
import sys
from pathlib import Path
import subprocess
import threading
import time
from urllib.parse import urlsplit
import webbrowser


def serve(site):
    site = Path(site).resolve(strict=True)
    if not (site / 'index.html').is_file():
        raise ValueError('缺少 Texo 本地构建，请重新装配学习组件。')

    class Handler(http.server.SimpleHTTPRequestHandler):
        extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map,
                          '.mjs': 'text/javascript', '.js': 'text/javascript',
                          '.wasm': 'application/wasm', '.onnx': 'application/octet-stream'}
        def __init__(self, *args, **kwargs):
            super().__init__(*args, directory=str(site), **kwargs)

        def log_message(self, *args):
            pass

        def end_headers(self):
            self.send_header('Referrer-Policy', 'no-referrer')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Content-Security-Policy', "default-src 'self'; connect-src 'self' blob: data:; "
                             "script-src 'self' 'unsafe-inline' 'wasm-unsafe-eval' blob:; "
                             "worker-src 'self' blob:; img-src 'self' data: blob:; "
                             "font-src 'self' data:; style-src 'self' 'unsafe-inline'; "
                             "object-src 'none'; frame-ancestors 'none'; base-uri 'self'")
            super().end_headers()

        def send_head(self):
            if self.headers.get('Host') != f'127.0.0.1:{self.server.server_port}':
                return self.send_error(403)
            if urlsplit(self.path).path in ('/', '/ocr', '/ocr/'):
                self.path = '/index.html'
            path = Path(self.translate_path(self.path)).resolve()
            if not path.is_relative_to(site) or not path.is_file():
                return self.send_error(404)
            self.server.last_use = time.monotonic()
            return super().send_head()

    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    server.last_use = time.monotonic()
    return server, f'http://127.0.0.1:{server.server_port}/ocr'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dir', required=True, type=Path)
    parser.add_argument('--node', type=Path)
    parser.add_argument('--ready-file', type=Path)
    parser.add_argument('document', type=Path, nargs='?')
    parser.add_argument('--page', type=int, default=1, help='1-based PDF page containing one formula')
    parser.add_argument('--out', type=Path)
    args = parser.parse_args()
    server, url = serve(args.dir / 'public')
    with server:
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            if args.document:
                target = args.document.resolve(strict=True)
                if not args.node or not args.node.is_file() or args.page < 1:
                    parser.error('需要已装配的 node 和正整数页码')
                command = [args.node, Path(__file__).with_name('recognize.cjs'),
                           args.dir / 'playwright-core', url, target, str(args.page)]
                raw = subprocess.check_output(command, timeout=180).decode('utf-8').strip()
                if not raw:
                    raise ValueError('模型未输出有效公式')
                if args.out:
                    with args.out.open('x', encoding='utf-8') as handle:
                        handle.write(raw + '\n')
                print(raw)
            else:
                print(f'Texo 公式识别  {url}\n关闭此窗口即可停止。静态资源闲置 20 分钟后自动停止，已加载模型仍在浏览器内。', flush=True)
                if args.ready_file:
                    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'learning'))
                    from ready import publish
                    publish(args.ready_file, url)
                else:
                    webbrowser.open(url)
                while time.monotonic() - server.last_use < 1200:
                    time.sleep(3)
        except KeyboardInterrupt:
            pass
        finally:
            server.shutdown()


if __name__ == '__main__':
    main()
