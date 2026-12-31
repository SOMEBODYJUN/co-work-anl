"""Retain Bookkeeping classification/balances. Add external IDs, review and atomic import."""
from collections import Counter
import csv
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import tempfile
import zipfile

SOURCE = {
    'alipay': ('交易订单号', '交易状态'),
    'wechat': ('交易单号', '当前状态'),
}
CHINA = timezone(timedelta(hours=8))
CREATE = '''CREATE TABLE IF NOT EXISTS statement_links (
    source TEXT NOT NULL, external_id TEXT NOT NULL, statement_row_hash TEXT NOT NULL,
    entry_id INTEGER NOT NULL, file_hash TEXT NOT NULL, imported_at TEXT NOT NULL,
    PRIMARY KEY(source, external_id), UNIQUE(source, entry_id))'''


def hash_value(data):
    return hashlib.sha256(json.dumps(data, sort_keys=True, ensure_ascii=False,
                                     separators=(',', ':')).encode()).hexdigest()


def amount(value):
    text = str(value).strip().removeprefix('¥').removeprefix('￥')
    if not re.fullmatch(r'(?:[0-9]{1,10}|[0-9]{1,3}(?:,[0-9]{3}){1,3})(?:\.[0-9]{1,2})?', text):
        raise ValueError('金额无效，必须为正数且精确到分')
    number = int(Decimal(text.replace(',', '')) * 100)
    if not 0 < number <= 999_999_999_999:
        raise ValueError('金额超出范围')
    return number


def fields(row):
    if None in row or any(v is None for v in row.values()):
        raise ValueError('列数与表头不一致')
    return {k.strip(): v.strip() for k, v in row.items()}


def csv_rows(raw, fmt):
    try:
        text = raw.decode('utf-8-sig')
    except UnicodeDecodeError:
        if fmt != 'alipay':
            raise
        text = raw.decode('gb18030')
    lines = io.StringIO(text, newline='')
    if fmt == 'alipay':
        # Official exports have a preamble. Preserve quoted line breaks in the table.
        for line in lines:
            if line.lstrip('"').startswith('交易时间'):
                lines.seek(lines.tell() - len(line))
                break
    reader = csv.DictReader(lines)
    header = [s.strip() for s in reader.fieldnames or []]
    if not header or len(set(header)) != len(header):
        raise ValueError('缺少表头或存在重复列')
    if fmt == 'alipay' and header[0] != '交易时间':
        raise ValueError('不是支持的支付宝交易明细')
    for row in reader:
        yield reader.line_num, fields(row)


def wechat_rows(raw):
    from openpyxl import load_workbook
    book = load_workbook(io.BytesIO(raw), read_only=True, data_only=False)
    header = None
    try:
        for n, values in enumerate(book.active.iter_rows(values_only=True), 1):
            if not any(v is not None for v in values):
                continue
            if header is None:
                if values[0] == '交易时间' and '金额(元)' in values:
                    header = [str(v).strip() for v in values if v]
                    if len(set(header)) != len(header):
                        raise ValueError('微信列名重复')
                continue
            if any(v is not None for v in values[len(header):]):
                raise ValueError('微信账单存在未知列')
            yield n, dict(zip(header, values))
        if header is None:
            raise ValueError('未找到微信账单表头')
    finally:
        book.close()


def currency(value):
    value = str(value).strip()
    if value.startswith('{'):
        value = json.loads(value)['code']
    if value != 'CNY':
        raise ValueError('仅接收明确 CNY，外币、空币种和混合币种需另行核算')


def auto_rows(raw, skipped):
    # Official 4.0.1 BackupFileManager packs auto.index, auto.db and unrelated preferences.
    # Only read the index and a narrow selection of bill columns; never restore preferences.
    with zipfile.ZipFile(io.BytesIO(raw)) as backup:
        if backup.namelist().count('auto.index') != 1 or backup.namelist().count('auto.db') != 1:
            raise ValueError('不是支持的 AutoAccounting 本地备份')
        if backup.getinfo('auto.index').file_size > 65536 or backup.getinfo('auto.db').file_size > 128 * 2**20:
            raise ValueError('备份超出可安全检查的大小')
        index = json.loads(backup.read('auto.index'))
        if index.get('packageName') != 'net.ankio.auto' or index.get('version') != 202:
            raise ValueError('AutoAccounting 备份版本不兼容')
        content = backup.read('auto.db')
    # Read a detached copy. No original WALs, settings or phone service access.
    with sqlite3.connect(':memory:') as conn:
        conn.deserialize(content)
        conn.row_factory = sqlite3.Row
        conn.execute('PRAGMA trusted_schema=OFF')
        conn.execute('PRAGMA query_only=ON')
        if not conn.execute("SELECT 1 FROM sqlite_schema WHERE name='BillInfoModel' AND type='table'").fetchone():
            raise ValueError('没有 AutoAccounting 账单表')
        for row in conn.execute('''SELECT id,type,currency,money,fee,time,shopName,shopItem,cateName,
                accountNameFrom,accountNameTo,groupId,state,flag,bookName FROM BillInfoModel ORDER BY id'''):
            if row['groupId'] != -1 or row['flag'] & 1:
                skipped['合并子账或不计入统计'] += 1
                continue
            if row['state'] not in ('Synced', 'Edited'):
                skipped['手机待编辑'] += 1
                continue
            if row['type'] not in ('Expend', 'Income') or row['fee'] != 0:
                skipped['含手续费、转账或其他需手工核算项目'] += 1
                continue
            currency(row['currency'])
            if row['time'] < 1_000_000_000_000:
                raise ValueError('账单毫秒时间格式异常')
            yield row['id'], str(row['id']), dict(
                transaction_time=datetime.fromtimestamp(row['time']/1000, CHINA).strftime('%Y-%m-%d %H:%M:%S'),
                type={'Expend': '支出', 'Income': '收入'}[row['type']], amount=row['money'], currency='CNY',
                transaction_object=row['shopName'], account=row['accountNameFrom'],
                note=' / '.join(filter(None, [row['shopItem'], row['bookName'], row['cateName']])))


def records(fmt, raw, skipped):
    if fmt == 'autoaccounting':
        yield from auto_rows(raw, skipped)
        return
    if fmt == 'wechat':
        import import_wechat_bill as upstream
        rows = wechat_rows(raw)
    else:
        import import_alipay_bill as upstream
        rows = csv_rows(raw, fmt)
    for n, row in rows:
        if fmt == 'standard':
            # Require bank-supplied transaction ID in addition to native standard columns.
            if set(row) - (set(upstream.STANDARD_FIELDS) | {'external_id'}) or row.get('target_account'):
                raise ValueError(f'第 {n} 行含其他业务列。仅接收普通收支')
            currency(row['currency'])
            yield n, row.pop('external_id'), row
            continue
        for field in row:
            if any(k in field.lower() for k in ('币种', '币别', 'currency')):
                currency(row[field])
        id_key, status_key = SOURCE[fmt]
        status = str(row[status_key]).strip()
        if status in ('交易关闭', '已关闭', '支付失败'):
            skipped[status] += 1
            continue
        if status not in ('交易成功', '支付成功', '退款成功', '已存入零钱', '已收钱', '对方已收钱', '已转账'):
            raise ValueError(f'第 {n} 行交易状态需要人工核对')
        if fmt == 'alipay' and '&' in row['收/付款方式']:
            raise ValueError(f'第 {n} 行组合支付需手工分账')
        record, reason = upstream.classify(row, {})
        if not record:
            skipped['上游判定不计收支或不可映射'] += 1
            continue
        if record['type'] != str(row['收/支']).strip() and record['category'] != '退款':
            raise ValueError(f'第 {n} 行收支方向存在冲突')
        yield n, row[id_key], record


def normalized(book, raw, fmt, skipped):
    unique = {}
    for n, ident, record in records(fmt, raw, skipped):
        if not isinstance(ident, str) or not re.fullmatch(r'[A-Za-z0-9._:-]{1,160}', ident.strip()):
            raise ValueError(f'第 {n} 行需原始文本流水号，拒绝空值、数字单元格或格式损坏')
        key = ident.strip()
        if key in ('-', '0') or re.search(r'\d[Ee][+-]?\d+$', key):
            raise ValueError(f'第 {n} 行流水号不可靠')
        currency(record['currency'])
        value = amount(record['amount'])
        record['amount'] = f'{value // 100}.{value % 100:02}'
        when = str(record['transaction_time'])
        if not re.fullmatch(r'\d{4}-\d\d-\d\d \d\d:\d\d:\d\d', when):
            raise ValueError(f'第 {n} 行需完整本地交易时间并精确至秒')
        datetime.strptime(when, '%Y-%m-%d %H:%M:%S')
        if record['type'] not in ('收入', '支出') or not str(record['account'] or '').strip():
            raise ValueError(f'第 {n} 行缺少账户或不是普通收支')
        if record.get('category') and record['category'] not in book.categories_for_type(book.category_tree(), record['type']):
            raise ValueError(f'第 {n} 行分类与收支类型不匹配')
        if key in unique:
            if unique[key] != record:
                raise ValueError(f'第 {n} 行同一流水号对应不同内容，整批暂停')
            skipped['文件内同一流水号'] += 1
        unique[key] = record
    if not unique and not skipped:
        raise ValueError('没有账单明细')
    return unique


def reconcile(book, source, raw, fmt, *, decisions=None, approve=None):
    """Preview reads via SQLite mode=ro, before any DDL and without upstream init_db()."""
    if not re.fullmatch(r'[A-Za-z0-9_-]{1,40}', source):
        raise ValueError('来源代号应在每次导入时固定，使用字母、数字、短横线或下划线')
    source = fmt + '/' + source
    skipped = Counter()
    items = normalized(book, raw, fmt, skipped)
    decisions = decisions or {}
    file_hash = hashlib.sha256(raw).hexdigest()
    if decisions.keys() - items.keys():
        raise ValueError('决策含未知流水号')
    if not book.DB_PATH.is_file():
        raise ValueError('请先打开一次账本以创建原生数据库，预览不会建库')
    target = book.DB_PATH.resolve().as_uri() + ('?mode=rw' if approve else '?mode=ro')
    conn = sqlite3.connect(target, uri=True, timeout=15)
    conn.row_factory = sqlite3.Row
    try:
        conn.execute('BEGIN IMMEDIATE' if approve else 'BEGIN')
        for table in ('entries', 'accounts', 'unconfirmed_entries'):
            if conn.execute('SELECT 1 FROM ' + table + " WHERE currency!='CNY' LIMIT 1").fetchone():
                raise ValueError('本账簿已有外币，无法安全合并')
        links = conn.execute("SELECT 1 FROM sqlite_schema WHERE name='statement_links'").fetchone()
        entries, review, deferred, replay, new = [], [], [], 0, []
        seen_links = set()
        totals = Counter()
        for key, row in items.items():
            stamp = hash_value(row)
            cents = amount(row['amount'])
            if links:
                old = conn.execute('''SELECT l.statement_row_hash,l.entry_id,e.amount_cents,e.type,e.currency
                        FROM statement_links l LEFT JOIN entries e ON l.entry_id=e.id
                        WHERE l.source=? AND l.external_id=?''', (source, key)).fetchone()
                if old:
                    if (old['statement_row_hash'], old['amount_cents'], old['type'], old['currency']) != (
                            stamp, cents, row['type'], 'CNY'):
                        raise ValueError(f'流水 {key} 与导入历史或本地修改冲突，未自动覆盖或重建')
                    replay += 1
                    continue
            sql = '''SELECT id,transaction_time,transaction_object,account FROM entries
                     WHERE substr(transaction_time,1,10)=? AND amount_cents=? AND type=?'''
            params = [row['transaction_time'][:10], cents, row['type']]
            if links:
                sql += ' AND NOT EXISTS (SELECT 1 FROM statement_links l WHERE l.entry_id=entries.id AND l.source=?)'
                params.append(source)
            matches = [dict(o) for o in conn.execute(sql, params)]
            choice = decisions.get(key)
            if matches and choice is None:
                review.append(dict(external_id=key, transaction_time=row['transaction_time'],
                                   account=row['account'], amount_cents=cents, candidates=matches))
                continue
            if choice == 'hold':
                deferred.append(key)
                continue
            existing = None
            if choice not in (None, 'new'):
                if type(choice) is not int or choice not in {x['id'] for x in matches} or choice in seen_links:
                    raise ValueError('对账必须选择未关联过的原始候选记录')
                existing = choice
                seen_links.add(choice)
            checked = book.normalize_record(conn, row)
            if checked['type'] != row['type'] or checked['category'] and checked['category'] not in book.categories_for_type(
                    book.category_tree(), row['type']):
                raise ValueError('关键词规则与账单方向冲突，请先在原版设置中修正')
            if not existing:
                new.append({'external_id': key, 'category': checked['category'], 'account': row['account'],
                            'amount_cents': cents, 'type': row['type'], 'transaction_time': row['transaction_time']})
                totals[row['type']] += cents
            entries.append((key, row, stamp, existing))
        plan = dict(source=source, sha256=file_hash, proposed=new, new_count=len(new),
                    income_cents=totals['收入'], expense_cents=totals['支出'],
                    matched=len(seen_links), replay=replay, review=review, deferred=deferred,
                    skipped=dict(skipped), decisions=decisions)
        if not review:
            plan['approval'] = hash_value(plan)
        if approve:
            if review or approve != plan['approval']:
                raise ValueError('尚有待核对记录或预览已变化，请重新预览。没有写入')
            if entries:
                conn.execute(CREATE)
                for key, row, stamp, existing in entries:
                    if existing is None:
                        result = book.insert_entry_with_conn(conn, row)
                        if result['status'] not in ('confirmed', 'pending'):
                            raise ValueError('原生写入未成功，整批回滚')
                        existing = result['id']
                    conn.execute('INSERT INTO statement_links VALUES (?,?,?,?,?,?)', (
                        source, key, stamp, existing, file_hash, datetime.now().astimezone().isoformat()))
                book.sync_account_debts_from_entries(conn)
                book.sync_current_balances_from_entries(conn)
                conn.commit()
            plan['committed'] = True
        return plan
    finally:
        conn.close()
