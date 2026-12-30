"""Run offline or set PP_BOOKKEEPING_SCRIPT to the pinned scripts/bookkeeping.py."""
from contextlib import closing
from decimal import Decimal
import hashlib
import os
from pathlib import Path
import sqlite3
import sys
import unittest
from unittest.mock import patch

from pp_test_paths import private_temp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import bookkeeping_import as importer

HEADER = "transaction_time,type,amount,account,target_account,transaction_object,category,note\n"
EXPENSE = "2026-01-01 12:00:00,支出,12,A,,售货机,餐饮,合成测试\n"
INCOME = "2026-01-02 12:00:00,收入,100,A,,收入,工资,合成测试\n"
TRANSFER = "2026-01-03 12:00:00,转账,20,A,B,,转账,合成测试\n"


class FixtureApp:
    """Small DB test double for offline transaction tests. No upstream code bundled."""
    ENTRY_TYPES = {"支出", "收入", "转账", *importer.DEBT_TYPES}
    ENTRY_COLUMNS = UNCONFIRMED_COLUMNS = ["id", "type", "amount_cents", "status", "currency"]
    normalize_import_record = staticmethod(lambda row, number: row)
    normalize_record = staticmethod(lambda db, row: {"currency": "CNY", **row})
    cents = staticmethod(lambda amount: int(Decimal(amount) * 100))
    account_computed_balances = staticmethod(lambda db: [])

    def __init__(self, path):
        with closing(sqlite3.connect(path)) as db:
            db.execute("CREATE TABLE accounts(name TEXT PRIMARY KEY, currency TEXT, current_balance_cents INTEGER)")
            for table in ("entries", "unconfirmed_entries"):
                db.execute(f"CREATE TABLE {table}(id INTEGER PRIMARY KEY, type TEXT, amount_cents INTEGER, status TEXT, currency TEXT)")

    def insert_entry_with_conn(self, db, row, raw_payload):
        kind, amount = row["type"], self.cents(row["amount"])
        unknown = kind == "转账" and not db.execute("SELECT 1 FROM accounts WHERE name='B'").fetchone()
        table = "unconfirmed_entries" if unknown else "entries"
        if not unknown:
            db.execute("INSERT OR IGNORE INTO accounts VALUES(?, 'CNY', 0)", (row["account"],))
            db.execute("UPDATE accounts SET current_balance_cents=current_balance_cents+? WHERE name=?",
                       (amount if kind == "收入" else -amount, row["account"]))
            if kind == "转账":
                db.execute("UPDATE accounts SET current_balance_cents=current_balance_cents+? WHERE name='B'", (amount,))
        status = "confirmed" if row["category"] == "餐饮/饮料" else "pending"
        cur = db.execute(f"INSERT INTO {table}(type,amount_cents,status,currency) VALUES(?,?,?,?)",
                         (kind, amount, status, row.get("currency", "CNY")))
        return {"status": "unconfirmed" if unknown else status, "id": cur.lastrowid}


class ImportTests(unittest.TestCase):
    def setUp(self):
        tmp = private_temp()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "临时 账本.db"
        self.csv = Path(tmp.name) / "输入.csv"
        self.write(EXPENSE + INCOME + TRANSFER)
        if script := os.environ.get("PP_BOOKKEEPING_SCRIPT"):
            self.app = importer.load_app(Path(script).absolute())
            self.app.set_database_path(self.db)
            self.app.init_db()  # Only initialize this test's fresh disposable fixture.
            self.app.init_db = lambda: self.fail("Adapter must never call init_db")
        else:
            self.app = FixtureApp(self.db)

    def write(self, contents):
        self.csv.write_text(HEADER + contents, encoding="utf-8")

    def load(self, apply=True, **kwargs):
        if apply and "expected" not in kwargs:
            kwargs["expected"] = hashlib.sha256(self.csv.read_bytes()).hexdigest()
        return importer.process(self.app, self.db, self.csv, apply=apply, **kwargs)

    def query(self, sql):
        with closing(sqlite3.connect(self.db.as_uri() + "?mode=ro", uri=True)) as db:
            return db.execute(sql).fetchall()

    def test_preview_and_replay_with_unknown_transfer(self):
        before = self.db.read_bytes()
        preview = self.load(False)
        self.assertEqual((preview["status"], preview["written"], preview["unconfirmed"]), ("preview", 0, 1))
        self.assertEqual(before, self.db.read_bytes())
        self.assertEqual(self.load(expected=preview["sha256"])["written"], 3)
        self.assertEqual(self.query("SELECT current_balance_cents FROM accounts"), [(8800,)])
        self.assertEqual(self.query("SELECT type,amount_cents FROM unconfirmed_entries"), [("转账", 2000)])
        self.assertEqual(self.query("SELECT row_count FROM pp_import_files_v1"), [(3,)])
        self.csv = self.csv.rename(self.csv.with_name("改了文件名.csv"))
        before = self.db.read_bytes()
        self.assertEqual(self.load()["status"], "duplicate")
        self.assertEqual(before, self.db.read_bytes())

    def test_keep_similar_rows_and_distinct_files(self):
        self.write((EXPENSE + EXPENSE.replace("售货机", "商店")).replace("餐饮", "餐饮/饮料"))
        result = self.load()
        self.assertEqual((result["written"], result["confirmed"]), (2, 2))
        self.write(EXPENSE)
        self.assertEqual(self.load()["written"], 1)
        self.assertEqual(self.query("SELECT count(*) FROM entries"), [(3,)])
        self.assertEqual(self.query("SELECT current_balance_cents FROM accounts"), [(-3600,)])

    def test_internal_transfer_conserves_balance(self):
        self.write(INCOME + INCOME.replace(",A,", ",B,") + TRANSFER)
        self.assertEqual(self.load()["unconfirmed"], 0)
        self.assertEqual(self.query("SELECT name,current_balance_cents FROM accounts ORDER BY name"),
                         [("A", 8000), ("B", 12000)])

    def test_transaction_rolls_back_after_partial_insert(self):
        self.write(EXPENSE + TRANSFER + INCOME.replace("100", "0.004"))
        before = self.db.read_bytes()
        with self.assertRaises(importer.Problem):
            self.load()
        self.assertEqual(before, self.db.read_bytes())
        self.assertEqual(self.query("SELECT count(*) FROM accounts"), [(0,)])

    def test_legacy_data_without_receipts_blocks_import(self):
        with closing(sqlite3.connect(self.db)) as db:
            db.row_factory = sqlite3.Row
            importer.insert_row(self.app, db, importer.read_rows(self.csv)[1][0], 2)
            db.commit()
        before = self.db.read_bytes()
        for apply in (False, True):
            with self.assertRaisesRegex(importer.Problem, "回执"):
                self.load(apply)
        self.assertEqual(before, self.db.read_bytes())

    def test_bad_result_and_changed_input_refused(self):
        before = self.db.read_bytes()
        expected = self.load(False)["sha256"]
        self.write(EXPENSE)
        with self.assertRaises(importer.Problem):
            self.load(expected=expected)
        with patch.object(self.app, "insert_entry_with_conn", return_value={"id": 999, "status": "pending"}):
            with self.assertRaises(importer.Problem):
                self.load()
        self.assertEqual(before, self.db.read_bytes())

    def test_unverified_app_is_never_executed(self):
        fake = self.db.with_name("fake.py")
        fake.write_text("raise AssertionError('executed')", encoding="utf-8")
        with self.assertRaises(importer.Problem):
            importer.load_app(fake)

    def test_apply_requires_digest_and_detects_change_during_insertion(self):
        before = self.db.read_bytes()
        with self.assertRaisesRegex(importer.Problem, "expect-sha256"):
            self.load(expected=None)
        original = self.app.insert_entry_with_conn

        def change_after_insert(*args, **kwargs):
            result = original(*args, **kwargs)
            self.write(INCOME)
            return result

        with patch.object(self.app, "insert_entry_with_conn", change_after_insert):
            with self.assertRaisesRegex(importer.Problem, "CSV"):
                self.load()
        self.assertEqual(before, self.db.read_bytes())

    def test_reject_ambiguous_headers_and_unformatted_dates(self):
        before = self.db.read_bytes()
        for alias, value in (("date", "2026-03-01"), ("to_account", "C"), ("merchant", "其他")):
            with self.subTest(alias=alias):
                self.csv.write_text(alias + "," + HEADER + value + "," + TRANSFER, encoding="utf-8")
                with self.assertRaisesRegex(importer.Problem, "标准列名"):
                    self.load()
        self.write(INCOME.replace("2026-01-02 12:00:00", "46000"))
        with self.assertRaisesRegex(importer.Problem, "时间"):
            self.load()
        self.assertEqual(before, self.db.read_bytes())

    def test_old_accounts_without_entries_are_preserved(self):
        with closing(sqlite3.connect(self.db)) as db:
            if isinstance(self.app, FixtureApp):
                db.execute("INSERT INTO accounts VALUES ('A', 'CNY', 1234)")
            else:
                self.app.ensure_account(db, "A")
                db.execute("UPDATE accounts SET initial_balance_cents=1234, current_balance_cents=1234")
            db.commit()
        before = self.db.read_bytes()
        for apply in (False, True):
            with self.assertRaisesRegex(importer.Problem, "回执"):
                self.load(apply)
        self.assertEqual(before, self.db.read_bytes())

    def test_preview_wal_does_not_create_sidecars_or_block_apply(self):
        self.db = self.db.rename(self.db.with_name("测试 #2 100%.db"))
        with closing(sqlite3.connect(self.db)) as db:
            self.assertEqual(db.execute("PRAGMA journal_mode=WAL").fetchone(), ("wal",))
        before = {p.name: p.read_bytes() for p in self.db.parent.iterdir()}
        preview = self.load(False)
        self.assertEqual({p.name: p.read_bytes() for p in self.db.parent.iterdir()}, before)
        self.assertEqual(self.load(expected=preview["sha256"])["written"], 3)
        self.assertEqual(self.load(False)["status"], "duplicate")

    def test_foreign_currency_debt_in_input_never_converted_to_cny(self):
        before = self.db.read_bytes()
        for kind in importer.DEBT_TYPES:
            with self.subTest(kind=kind):
                self.csv.write_text("currency," + HEADER + "USD," + INCOME.replace("收入", kind),
                                    encoding="utf-8")
                with self.assertRaisesRegex(importer.Problem, "非 CNY"):
                    self.load()
        self.assertEqual(before, self.db.read_bytes())

    def test_previous_foreign_debt_blocks_whole_ledger_recalculation(self):
        self.load()
        with closing(sqlite3.connect(self.db)) as db:
            db.row_factory = sqlite3.Row
            row = {"type": "借入", "amount": "50", "account": "U", "currency": "USD",
                   "category": "", "transaction_object": "外币演练"}
            self.app.insert_entry_with_conn(db, row, raw_payload=row)
            db.commit()
        self.write(INCOME.replace("收入", "借入"))
        before = self.db.read_bytes()
        for apply in (False, True):
            with self.assertRaisesRegex(importer.Problem, "非 CNY"):
                self.load(apply)
        self.assertEqual(before, self.db.read_bytes())
