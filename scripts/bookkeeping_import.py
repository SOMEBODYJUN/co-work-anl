"""Replay-safe CSV import for the pinned Bookkeeping app. Preview by default."""
from __future__ import annotations

import argparse
from contextlib import closing
import csv
from decimal import Decimal
import hashlib
import io
import json
from pathlib import Path
import re
import sqlite3
import sys
from types import ModuleType

sys.path.insert(0, str(Path(__file__).resolve().parent))
from inbox import digest, fingerprint
from workstation import Problem, check, check_private_output, no_links

# scripts/bookkeeping.py at bingchuH/Bookkeeping 138d0f1. Update with the lock
# and integration tests. Execute only the verified bytes, ignoring local pyc.
APP_SHA256 = "3b7f2bd8e46b97efa4fd242fa82e48a453f2e5dc16626a32c4bbf665d2eb65a7"
DEBT_TYPES = ("借入", "借出", "收款", "还款")
# Pinned upstream SKILL.md, standard CSV section. Reject aliases so a second
# date or destination field cannot silently override the canonical one.
STANDARD_COLUMNS = {
    "transaction_time", "type", "category_level1", "category_level2", "category",
    "amount", "currency", "transaction_object", "account", "target_account", "participant", "note",
}


def load_app(script):
    script = Path(script).expanduser().absolute()
    no_links(script)
    no_links(script.with_name("config.yaml"))
    code = script.read_bytes().replace(b"\r\n", b"\n")
    check(hashlib.sha256(code).hexdigest() == APP_SHA256, "Bookkeeping 脚本与锁定版本不一致")
    app = ModuleType("pp_bookkeeping_upstream")
    app.__file__ = str(script)
    exec(compile(code, str(script), "exec"), app.__dict__)
    return app


def read_rows(path):
    check(path.suffix.lower() == ".csv", "请选择标准 CSV")
    snapshot = io.BytesIO()
    identity = digest(path, snapshot)
    raw = snapshot.getvalue()
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        text = raw.decode("gb18030")
    reader = csv.DictReader(io.StringIO(text, newline=""), strict=True)
    headers = reader.fieldnames or []
    check({"transaction_time", "account", "type", "amount"} <= set(headers)
          and len(headers) == len(set(headers)) and all(k and k == k.strip() for k in headers),
          "请使用标准 CSV，必需列为 transaction_time、account、type、amount，不能有重复表头")
    check(set(headers) <= STANDARD_COLUMNS, "请仅使用标准列名，不接受别名。交易号可保存在 note 列")
    rows = list(reader)
    check(rows and all(None not in row and None not in row.values() for row in rows),
          "账单为空或字段数量与表头不一致")
    return identity, rows


def insert_row(app, db, row, number):
    check(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}:[0-9]{2}",
                       row["transaction_time"].strip()), f"第 {number} 行时间请使用 YYYY-MM-DD HH:MM:SS")
    record = app.normalize_import_record(row, number)
    kind, amount = record["type"], record["amount"]
    check(kind in app.ENTRY_TYPES and kind != "余额修正", f"第 {number} 行类型无效，余额修正需独立处理")
    check(re.fullmatch(r"[0-9]{1,17}(?:\.[0-9]{1,2})?", amount)
          and 0 < Decimal(amount) * 100 == app.cents(amount) < 2**63,
          f"第 {number} 行需可精确换算为分的正数金额")
    normalized = app.normalize_record(db, record)
    check(normalized["type"] == kind, f"第 {number} 行与已有分类规则的类型冲突")
    # The pinned app aggregates debts by counterparty and always labels them CNY.
    check(kind not in DEBT_TYPES or normalized["currency"] == "CNY",
          f"第 {number} 行涉及非 CNY 借贷，上游无法分币种核算往来款")
    accounts = [normalized["account"]]
    if kind == "转账":
        accounts.append(normalized.get("target_account"))
    for account in accounts:
        found = db.execute("SELECT currency FROM accounts WHERE name=?", (account,)).fetchone()
        check(not found or found[0] == normalized["currency"], f"第 {number} 行币种与账户不一致")
    added = app.insert_entry_with_conn(db, record, raw_payload=record)
    status = added["status"]
    table = "unconfirmed_entries" if status == "unconfirmed" else "entries"
    saved = db.execute(f"SELECT type, amount_cents, status FROM {table} WHERE id=?", (added["id"],)).fetchone()
    expected = "pending" if status == "unconfirmed" else status
    check(saved and tuple(saved) == (kind, app.cents(amount), expected), f"第 {number} 行未正确写入，已撤回")
    return status


def row_counts(db):
    return tuple(db.execute(f"SELECT count(*) FROM {table}").fetchone()[0]
                 for table in ("entries", "unconfirmed_entries"))


def import_rows(app, db, identity, rows, apply, source):
    # One writer at a time. The receipt, balances and both tables commit together.
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA trusted_schema=OFF")
    db.execute("BEGIN IMMEDIATE")
    for table, expected in (("entries", app.ENTRY_COLUMNS), ("unconfirmed_entries", app.UNCONFIRMED_COLUMNS)):
        columns = [c[1] for c in db.execute(f"PRAGMA table_info({table})")]
        check(columns == expected, "数据库结构不匹配，未迁移。请先在新账本验证")
    check(not db.execute("SELECT 1 FROM sqlite_master WHERE type='trigger'").fetchone(),
          "账本含自定义触发器，请在新账本验证")
    counts_before = row_counts(db)
    known = db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='pp_import_files_v1'").fetchone()
    if any(counts_before) or db.execute("SELECT 1 FROM accounts LIMIT 1").fetchone():
        check(known and db.execute("SELECT 1 FROM pp_import_files_v1 LIMIT 1").fetchone(),
              "已有账户或流水缺少导入回执。请保留旧库，在新隔离目录运行 bookkeeping-init，逐份导入已核对的 CSV")
    if not known:
        db.execute("CREATE TABLE pp_import_files_v1 (sha256 TEXT PRIMARY KEY, row_count INTEGER NOT NULL)")
    result = {"sha256": identity, "rows": len(rows)}
    if db.execute("SELECT 1 FROM pp_import_files_v1 WHERE sha256=?", (identity,)).fetchone():
        db.rollback()
        return {**result, "status": "duplicate", "written": 0}
    counts = {"confirmed": 0, "pending": 0, "unconfirmed": 0}
    for number, row in enumerate(rows, 2):
        counts[insert_row(app, db, row, number)] += 1
    check(row_counts(db) == (counts_before[0] + counts["confirmed"] + counts["pending"],
                              counts_before[1] + counts["unconfirmed"]), "写入笔数不符，已撤回")
    if any(r["type"].strip() in DEBT_TYPES for r in rows):
        check(not db.execute("SELECT 1 FROM entries WHERE type IN (?, ?, ?, ?) AND currency IS NOT 'CNY' LIMIT 1",
                             DEBT_TYPES).fetchone(), "存在非 CNY 借贷，无法合并核算往来款")
        app.sync_account_debts_from_entries(db)
    check(all(a["balance_diff_cents"] == 0 and isinstance(a["current_balance_cents"], int)
              for a in app.account_computed_balances(db)), "余额与流水存在差异，请核对历史余额修正，本批未写入")
    db.execute("INSERT INTO pp_import_files_v1 VALUES (?, ?)", (identity, len(rows)))
    check(digest(source) == identity, "处理期间 CSV 内容改变，请重新预检")
    db.commit()
    return {**result, **counts, "status": "imported" if apply else "preview", "written": len(rows) if apply else 0}


def closed_database(database):
    no_links(database)
    check_private_output(database)
    check(database.is_file() and database.stat().st_size, "请选择已初始化的本机账本")
    for suffix in ("-journal", "-wal", "-shm"):
        companion = database.with_name(database.name + suffix)
        no_links(companion)
        check(not companion.exists(), "发现账本事务文件，请先正常关闭其他读写账本的程序再重试")
    return fingerprint(database.lstat())


def process(app, database, source, apply=False, expected=None):
    check(not apply or expected, "写入必须提供本次预检的 --expect-sha256")
    database, source = [Path(p).expanduser().absolute() for p in (database, source)]
    identity, rows = read_rows(source)
    check(expected is None or identity == expected, "文件与预检时不同，请重新预检")
    before = closed_database(database)
    # SQLite's ordinary read-only mode can create -wal/-shm files. Treat the
    # closed database as immutable for backup only, then recheck its state.
    mode = "rw" if apply else "ro&immutable=1"
    # Closing a connection rolls back any unfinished transaction, including DDL.
    with closing(sqlite3.connect(database.as_uri() + "?mode=" + mode, uri=True)) as db:
        if apply:
            return import_rows(app, db, identity, rows, True, source)
        with closing(sqlite3.connect(":memory:")) as trial:
            db.backup(trial)
            check(closed_database(database) == before, "预检时账本发生变化，请关闭账本后重试")
            return import_rows(app, trial, identity, rows, False, source)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--db", required=True, type=Path)
    parser.add_argument("--script", required=True, type=Path, help="Locked upstream scripts/bookkeeping.py")
    parser.add_argument("--expect-sha256", help="Require the same file bytes as in the preview")
    parser.add_argument("--apply", action="store_true", help="Commit this file and its receipt in one transaction")
    args = parser.parse_args()
    try:
        result = process(load_app(args.script), args.db, args.csv, args.apply, args.expect_sha256)
    except Problem as exc:
        result = {"error": str(exc)}
    except (OSError, ValueError, ArithmeticError, sqlite3.Error, csv.Error, SystemExit):
        result = {"error": "处理失败，请检查数据库、文件编码、日期及金额，核对后重试"}
    print(json.dumps(result, ensure_ascii=False))
    return 2 if "error" in result else 0


if __name__ == "__main__":
    sys.exit(main())
