"""Run against the packaged upstream, exclusively with disposable synthetic records."""
import argparse
from contextlib import closing
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import subprocess as sp
import sys
import tempfile
from types import SimpleNamespace
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'monica'))
from station import account, bills, install


def auto_zip(root):
    file = root / 'auto.db'
    with closing(sqlite3.connect(file)) as db, db:
        db.execute('''CREATE TABLE BillInfoModel(id,type,currency,money,fee,time,shopName,shopItem,
                     cateName,accountNameFrom,accountNameTo,groupId,state,flag,bookName)''')
        db.execute('''INSERT INTO BillInfoModel VALUES (17, 'Expend','{"code":"CNY","rate":1}',12.34,
                    0,1780286400000,'北门食堂','饭','餐饮','食堂卡','',-1,'Edited',0,'日常')''')
    body = io.BytesIO()
    with zipfile.ZipFile(body, 'w') as z:
        z.write(file, 'auto.db')
        z.writestr('auto.index', '{"version":202,"packageName":"net.ankio.auto"}')
    return body.getvalue()


def run(payloads, browser, output):
    with tempfile.TemporaryDirectory(prefix='试验 账本 ') as tmp:
        root = Path(tmp)
        data = root / '生活/Bookkeeping'
        args = SimpleNamespace(packages=root / '应用', payloads=payloads, id='bookkeeping')
        app = install(args, data)
        book = account.native(app)
        book.init_db()
        assert book.DB_PATH == data / 'bookkeeping.db'
        digest = lambda: hashlib.sha256(book.DB_PATH.read_bytes()).hexdigest()
        start = digest()
        base = 'transaction_time,type,amount,currency,transaction_object,account,category,external_id\n'
        row = '2026-06-01 12:00:00,支出,12.34,CNY,北门食堂,食堂卡,餐饮/早午晚餐,'
        raw = (base + row + 'A001\n' + row + 'A002\n').encode()
        def preview(raw, fmt='standard', **options):
            return bills.reconcile(book, 'daily', raw, fmt, **options)
        def apply(raw, fmt='standard', **options):
            key = preview(raw, fmt, **options)['approval']
            return preview(raw, fmt, approve=key, **options)
        def rejected(raw):
            try:
                preview(raw)
            except ValueError:
                return
            raise AssertionError('Unsafe transaction accepted')
        assert preview(raw)['new_count'] == 2
        for invalid in (raw.replace(b'CNY', b'USD', 1), raw.replace(b'12.34', b'-12.34'),
                        raw.replace(b'A001', b''), raw.replace(b'12.34', b'0.0001')):
            rejected(invalid)
        assert digest() == start
        assert apply(raw)['expense_cents'] == 2468
        before = digest()
        assert apply(raw)['replay'] == 2
        assert digest() == before
        rejected(raw.replace(b'12.34', b'12.00'))
        mobile = auto_zip(root)
        matches = preview(mobile, 'autoaccounting')
        assert len(matches['review'][0]['candidates']) == 2
        assert 'approval' not in matches
        assert apply(mobile, 'autoaccounting', decisions={'17': 1})['matched'] == 1
        assert preview(mobile, 'autoaccounting')['replay'] == 1
        from openpyxl import Workbook
        workbook = Workbook()
        workbook.active.append(['交易时间','交易类型','交易对方','商品','收/支','金额(元)','支付方式','当前状态','交易单号'])
        workbook.active.append(['2026-06-02 09:00:00','商户消费','书店','教材','支出','¥58.00','零钱','支付成功','W001'])
        stream = io.BytesIO()
        workbook.save(stream)
        assert apply(stream.getvalue(), 'wechat')['expense_cents'] == 5800
        alipay = ('对账样本\r\n交易时间,交易分类,交易对方,商品说明,收/支,金额,收/付款方式,交易状态,交易订单号,备注\r\n'
                  '2026-06-04 13:59:59,退款,商店,退款,收入,18.80,余额,退款成功,Z999,\r\n').encode('gb18030')
        assert apply(alipay, 'alipay')['income_cents'] == 1880
        with closing(book.connect()) as conn:
            assert conn.execute('select count(*) from entries').fetchone()[0] == 4
            assert conn.execute('select sum(current_balance_cents) from accounts').fetchone()[0] == -6388
            assert conn.execute("select category from entries where type='收入'").fetchone()[0] == '退款'
        assert install(args, data) == app
        print('Preview unchanged, CNY/precision rejection, same-second distinct IDs, replay, conflicts, '
              'mobile reconciliation, Alipay CSV, WeChat XLSX and native balances passed.')
        if browser:
            ui(root, args, browser, output)


def ui(root, args, browser, output):
    from playwright.sync_api import sync_playwright
    output.mkdir(parents=True, exist_ok=True)
    script = Path(__file__).resolve().parents[1] / 'monica/station.py'
    def launch(action):
        sp.run([sys.executable, '-I', '-X', 'utf8', str(script), 'bookkeeping', action, '--headless',
                '--life', str(root / '用户'), '--packages', str(root / '独立应用'),
                '--payloads', str(args.payloads)], check=True)
    launch('open')
    try:
        with sync_playwright() as engine:
            client = engine.chromium.launch(**({'executable_path': browser} if browser != 'auto' else {}))
            page = client.new_page(viewport={'width': 1440, 'height': 980})
            page.set_default_timeout(12000)
            page.goto(account.URL)
            page.click('#quickAdd')
            page.select_option('#fType', '支出')
            page.select_option('#fCategory', '餐饮/早午晚餐')
            page.fill('#fAmount', '16.50')
            page.click('#toggleQuickMore')
            page.fill('#fTransactionObject', '图书馆咖啡')
            page.fill('#fNote', '样例午餐')
            page.on('dialog', lambda d: d.accept('食堂卡'))
            with page.expect_response(lambda r: r.url.endswith('/api/add') and r.ok):
                page.click('#saveEntry')
            launch('stop')
            launch('open')
            page.goto(account.URL)
            page.click('button[data-view=entries]')
            page.get_by_text('图书馆咖啡', exact=True).first.wait_for()
            page.screenshot(path=output / 'finance-entries.png', full_page=True)
            page.click('button[data-view=home]')
            assert '16.50' in page.locator('body').inner_text()
            page.screenshot(path=output / 'finance-summary.png', full_page=True)
            client.close()
            print('Native UI first account, record, classified expense, restart and reports passed.')
    finally:
        launch('stop')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('payloads', type=Path)
    p.add_argument('--browser')
    p.add_argument('--out', type=Path, default=Path('evidence'))
    args = p.parse_args()
    run(args.payloads.resolve(), args.browser, args.out)
