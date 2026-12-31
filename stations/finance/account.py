"""Host Bookkeeping's original Handler on loopback with origin checks and authenticated shutdown."""
import hashlib
import json
import os
import secrets
import shutil
import subprocess as sp
import sys
import threading
import time
import urllib.error
import urllib.request

ADDRESS = ('127.0.0.1', 18066)
URL = 'http://%s:%s' % ADDRESS
HTTP = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def protect(app, data):
    # Establish a single data location for installed skill, CLI and native UI.
    module = app / 'scripts/bookkeeping.py'
    code = module.read_text(encoding='utf-8')
    config = data / 'config.yaml'
    if not config.exists():
        shutil.copyfile(app / 'scripts/config.yaml', config)
    substitutions = {
        'DB_PATH = Path(os.environ.get("BOOKKEEPING_DB_PATH", DEFAULT_DATA_DIR / "bookkeeping.db")).expanduser()':
            f"DB_PATH = Path({str(data / 'bookkeeping.db')!r})",
        'CONFIG_PATH = ROOT / "scripts" / "config.yaml"': f'CONFIG_PATH = Path({str(config)!r})',
        'def import_file_with_options(path, default_account=None, duplicate_account_map=None):':
            'def import_file_with_options(path, default_account=None, duplicate_account_map=None):\n'
            '    raise ValueError("请用工作站账单预览和审批入口导入，避免按秒误删")',
        '    if rule:\n        record["category"] = rule["category"]':
            '    if rule and (not rule["type"] or rule["type"] == record.get("type")):\n'
            '        record["category"] = rule["category"]',
        '            if rule:\n                pending_matches.append((row, rule))':
            '            if rule and (not rule["type"] or rule["type"] == row["type"]):\n'
            '                pending_matches.append((row, rule))',
        '            if match_rule_in_text(candidates, row["transaction_object"]) or match_rule_in_text(candidates, row["note"])\n        ]\n        rows = [':
            '            if (not tx_type or tx_type == row["type"]) and (match_rule_in_text(candidates, row["transaction_object"]) or match_rule_in_text(candidates, row["note"]))\n        ]\n        rows = [',
        '        server = ThreadingHTTPServer((args.host, args.port), Handler)':
            '        raise ValueError("请从工作站打开受保护的原版看板")',
    }
    for function in ['ensure_account(conn, name, currency="CNY")', 'set_account(name, balance, currency="CNY", note=None)']:
        header = f'def {function}:'
        substitutions[header] = header + '\n    if currency != "CNY":\n        raise ValueError("此账本仅支持 CNY")'
    for before, after in substitutions.items():
        if code.count(before) != 1:
            raise RuntimeError(f'上游版本与适配不一致 {before[:40]}')
        code = code.replace(before, after)
    compile(code, str(module), 'exec')
    module.write_text(code, encoding='utf-8')
    # Empty accounts leave only '+ 新增账户'. A select with one option never emits
    # change, so trigger the same upstream account dialog at save on first use.
    js = app / 'scripts/bookkeeping_app/static/dashboard.js'
    marker = "$('saveEntry').onclick = async () => {"
    body = js.read_text(encoding='utf-8')
    if body.count(marker) != 1:
        raise RuntimeError('上游快速记账处理器已变化')
    js.write_text(body.replace(marker, marker + "\n      if (!accountOptions.length) await addAccountFromQuick('fAccount');"), encoding='utf-8')
    skill = app / 'SKILL.md'
    directive = (
        '\n## 本机适配（优先于下方同名上游步骤）\n\n'
        f'本机使用工作站原生看板，账本与分类由 {data} 维护。'
        '仅在本地操作授权的账单，禁止将源数据、凭证或个人身份发往云端。'
        '人工和 AI 使用同一本人民币账本。原版按秒去重可能误删，直接 import 已停用。'
        '请按工作站手册 life.md 使用 bookkeeping preview、核对候选、本人确认后 apply。'
        '不要把导出的外币擅自当人民币，不把退款误算为支出，不以手工写库替代审批。'
        '预览阶段禁止调用原版初始化、学习规则或写入。未经授权不得修改账户或历史记录。\n'
    )
    skill.write_text(skill.read_text(encoding='utf-8').replace('# Bookkeeping\n', '# Bookkeeping\n' + directive, 1),
                     encoding='utf-8')


def native(app):
    sys.path.insert(0, str(app / 'scripts'))
    import bookkeeping
    return bookkeeping


def serve(book, data):
    ticket = secrets.token_hex(32)

    class Local(book.Handler):
        def log_message(self, *args):
            return

        def allowed(self):
            return (self.headers.get('Host') == URL[7:]
                    and self.headers.get('Origin', URL) == URL
                    and self.headers.get('Sec-Fetch-Site', 'none') in ('same-origin', 'none'))

        def end_headers(self):
            self.send_header('X-Frame-Options', 'DENY')
            self.send_header('X-Content-Type-Options', 'nosniff')
            self.send_header('Cache-Control', 'no-store')
            self.send_header('Content-Security-Policy', "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; frame-ancestors 'none'")
            super().end_headers()

        def do_GET(self):
            if not self.allowed():
                return self.send_error(403)
            if self.path == '/_instance':
                return self.send_json({'instance': hashlib.sha256(ticket.encode()).hexdigest()})
            return super().do_GET()

        def do_POST(self):
            if not self.allowed():
                return self.send_error(403)
            if self.path == '/_stop':
                if self.headers.get('Authorization') != 'Bearer ' + ticket:
                    return self.send_error(403)
                self.send_json({'ok': True})
                threading.Thread(target=self.server.shutdown, daemon=True).start()
                return
            if self.headers.get('Origin') != URL or self.headers.get_content_type() != 'application/json':
                return self.send_error(403)
            return super().do_POST()

        def read_json(self):
            value = super().read_json()
            if value.get('currency', 'CNY') != 'CNY':
                raise ValueError('仅支持 CNY')
            return value

    with book.ThreadingHTTPServer(ADDRESS, Local) as server:
        book.init_db()
        token_path = data / '.session'
        token_path.write_text(ticket, encoding='ascii')
        try:
            server.serve_forever(poll_interval=0.2)
        finally:
            if token_path.exists() and token_path.read_text() == ticket:
                token_path.unlink()


def running(data):
    try:
        with HTTP.open(URL + '/_instance', timeout=2) as response:
            actual = json.load(response)['instance']
    except urllib.error.HTTPError:
        raise RuntimeError('账本端口已被占用')
    except OSError:
        return None
    ticket = (data / '.session').read_text(encoding='ascii')
    if hashlib.sha256(ticket.encode()).hexdigest() != actual:
        raise RuntimeError('另一账本已在运行')
    return ticket


def dashboard(data, args, stop):
    ticket = running(data)
    if stop:
        if ticket:
            request = urllib.request.Request(URL + '/_stop', method='POST',
                                             headers={'Authorization': 'Bearer ' + ticket})
            with HTTP.open(request, timeout=3) as response:
                assert json.load(response)['ok']
            for _ in range(50):
                if not (data / '.session').exists() and not running(data):
                    return
                time.sleep(.1)
            raise RuntimeError('账本未停止')
        return
    if not ticket:
        kwargs = {'creationflags': sp.CREATE_NO_WINDOW} if os.name == 'nt' else {'start_new_session': True}
        proc = sp.Popen([sys.executable, '-I', '-X', 'utf8', *args], stdin=sp.DEVNULL,
                        stdout=sp.DEVNULL, stderr=sp.DEVNULL, **kwargs)
        for _ in range(100):
            if proc.poll() is not None:
                raise RuntimeError('无法启动本地账本。请检查 18066 端口和账本目录权限')
            if running(data):
                break
            time.sleep(.1)
        else:
            raise RuntimeError('本地账本启动超时')
    return URL
