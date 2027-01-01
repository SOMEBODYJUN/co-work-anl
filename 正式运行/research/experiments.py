"""A fixed-input Python evaluation, stored together with its actual outcome."""
from __future__ import annotations

import json
import math
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
from tempfile import TemporaryDirectory

if __package__:
    from .catalog import one, require
else:
    from catalog import one, require


SCHEMA = """
CREATE TABLE IF NOT EXISTS trial(
 id INTEGER PRIMARY KEY, task INTEGER NOT NULL REFERENCES task, session TEXT NOT NULL,
 previous INTEGER REFERENCES trial, mode TEXT NOT NULL, hypothesis TEXT NOT NULL,
 candidate BLOB NOT NULL, dataset BLOB NOT NULL, evaluator BLOB NOT NULL,
 command TEXT NOT NULL, environment TEXT NOT NULL, timeout INTEGER NOT NULL,
 started TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP, finished TEXT, status TEXT NOT NULL,
 exit_code INTEGER, stdout BLOB, stderr BLOB, metrics TEXT
);
CREATE TABLE IF NOT EXISTS feedback(
 id INTEGER PRIMARY KEY, trial INTEGER NOT NULL REFERENCES trial,
 session TEXT NOT NULL, body TEXT NOT NULL, created TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""
COMMAND = [sys.executable, "-I", "evaluate.py", "candidate.json", "data.json"]
FILES = {"candidate": "candidate.json", "dataset": "data.json", "evaluator": "evaluate.py"}


def commands(sub):
    cmd = sub.add_parser("experiment", help="执行已核过的本地评价程序，归档输入、命令与真实输出")
    cmd.add_argument("task", type=int)
    cmd.add_argument("--session", required=True)
    cmd.add_argument("--hypothesis")
    cmd.add_argument("--candidate", type=Path)
    cmd.add_argument("--dataset", type=Path)
    cmd.add_argument("--evaluator", type=Path)
    cmd.add_argument("--timeout", type=int)
    group = cmd.add_mutually_exclusive_group()
    group.add_argument("--previous", type=int)
    group.add_argument("--replay", type=int)
    cmd = sub.add_parser("feedback")
    cmd.add_argument("task", type=int)
    cmd.add_argument("--session", required=True)
    cmd.add_argument("--id", type=int, required=True)
    cmd.add_argument("--file", type=Path, required=True)
    cmd = sub.add_parser("trial")
    cmd.add_argument("id", type=int)
    cmd.add_argument("--out", type=Path)


def index(db, task):
    return [dict(r) for r in db.execute(
        "SELECT id,mode,session,previous,hypothesis,status,exit_code,metrics FROM trial "
        "WHERE task=? ORDER BY id", (task,))]


def verified(db, trial):
    row = one(db, "SELECT status FROM trial WHERE id=?", (trial,))
    require(row["status"] == "measured", f"实验 {trial} 没有可引用的实测结果")


def view(db, trial, compact=False):
    result = one(db, "SELECT * FROM trial WHERE id=?", (trial,))
    for key in (*FILES, "stdout", "stderr"):
        if compact and key in FILES:
            del result[key]
        elif result[key] is not None:
            result[key] = result[key].decode("utf-8", errors="replace")
    for key in ("metrics", "command", "environment"):
        if result[key] is not None:
            result[key] = json.loads(result[key])
    result["language_feedback"] = [dict(row) for row in db.execute(
        "SELECT * FROM feedback WHERE trial=? ORDER BY id", (trial,))]
    return result


def export(db, trial, out):
    result = view(db, trial, compact=True)
    original = one(db, "SELECT * FROM trial WHERE id=?", (trial,))
    out.mkdir(parents=True, exist_ok=False)
    for key, name in {**FILES, "stdout": "stdout.bin", "stderr": "stderr.bin"}.items():
        if original[key] is not None:
            (out / name).write_bytes(original[key])
    (out / "result.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return {"path": str(out), "command": result["command"], "status": result["status"]}


def record(db, a):
    body = a.file.read_text(encoding="utf-8")
    require(body.strip(), "请解释实际结果和下一步")
    one(db, "SELECT id FROM trial WHERE id=? AND task=?", (a.id, a.task))
    db.execute("INSERT INTO feedback(trial, session, body) VALUES (?,?,?)", (a.id, a.session, body))
    return view(db, a.id, compact=True)


def prepare(db, a):
    previous = a.replay if a.replay is not None else a.previous
    if previous is not None:
        old = one(db, "SELECT * FROM trial WHERE id=? AND task=?", (previous, a.task))
    if a.replay is not None:
        require(all(getattr(a, k) is None for k in (*FILES, "hypothesis", "timeout")),
                "复跑沿用原命令与原输入，请用 --previous 保存新方案")
        files = {k: old[k] for k in FILES}
        mode, hypothesis, timeout = "replay", old["hypothesis"], old["timeout"]
    else:
        hypothesis = a.hypothesis
        require(hypothesis and hypothesis.strip() and a.candidate,
                "请给出 --hypothesis 和 --candidate")
        files = {"candidate": a.candidate.read_bytes()}
        for key in ("dataset", "evaluator"):
            path = getattr(a, key)
            if previous is None:
                require(path, "初次试验须提供 --dataset 和 --evaluator")
                files[key] = path.read_bytes()
            else:
                require(path is None or path.read_bytes() == old[key],
                        f"同组修订须使用原 {key}，改变测量口径请另开实验")
                files[key] = old[key]
        for key in ("candidate", "dataset"):
            json.loads(files[key].decode("utf-8"))
        files["evaluator"].decode("utf-8")
        mode = "initial" if previous is None else "revision"
        timeout = a.timeout if a.timeout is not None else (old["timeout"] if previous is not None else 60)
    require(1 <= timeout <= 600, "执行超时可设 1 到 600 秒")
    env = {"python": sys.version, "platform": platform.platform()}
    trial = db.execute("""INSERT INTO trial(task,session,previous,mode,hypothesis,candidate,dataset,
                        evaluator,command,environment,timeout,status) VALUES(?,?,?,?,?,?,?,?,?,?,?,'started')""",
                       (a.task, a.session, previous, mode, hypothesis, *files.values(),
                        json.dumps(COMMAND), json.dumps(env), timeout)).lastrowid
    return trial, files, timeout


def measures(raw):
    try:
        result = json.loads(raw)
        values = result.get("metrics") if isinstance(result, dict) else None
        if isinstance(values, dict) and values and all(
            k.strip() and type(v) in (int, float) and math.isfinite(v) for k, v in values.items()
        ):
            return json.dumps(values, ensure_ascii=False, allow_nan=False)
    except (OverflowError, ValueError):
        pass
    return None


def evaluate(tmp, env, timeout):
    posix = os.name == "posix"
    with subprocess.Popen(COMMAND, cwd=tmp, env=env, stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          start_new_session=posix) as process:
        try:
            stdout, stderr = process.communicate(timeout=timeout)
        except (subprocess.TimeoutExpired, KeyboardInterrupt) as exc:
            # The evaluator may delegate calculation. Stop its process group too.
            if posix:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
            else:
                try:
                    subprocess.run(["taskkill", "/T", "/F", "/PID", str(process.pid)],
                                   timeout=5, capture_output=True, check=False)
                except (OSError, subprocess.TimeoutExpired):
                    pass
            process.kill()
            try:
                stdout, stderr = process.communicate(timeout=3)
                exc.stdout, exc.stderr = stdout, stderr
                exc.returncode = process.returncode
            except subprocess.TimeoutExpired:
                pass
            raise
        return process.returncode, stdout, stderr


def run(a, state, current):
    with state(a.root, write=True) as db:
        current(db, a.task, a.session, ("author", "reviewer"))
        trial, files, timeout = prepare(db, a)
    # The immutable plan is committed before execution. No writer lock during evaluation.
    code, metrics, interrupted = None, None, False
    try:
        with TemporaryDirectory(dir=a.root / "research") as tmp:
            for key, name in FILES.items():
                (Path(tmp) / name).write_bytes(files[key])
            env = {k: os.environ[k] for k in ("PATH", "SYSTEMROOT", "LANG") if k in os.environ}
            code, stdout, stderr = evaluate(tmp, env, timeout)
            metrics = measures(stdout) if code == 0 else None
            status = "measured" if metrics else ("invalid_metrics" if code == 0 else "failed")
    except subprocess.TimeoutExpired as exc:
        status, stdout, stderr = "timeout", exc.stdout or b"", exc.stderr or b""
    except OSError as exc:
        status, stdout, stderr = "error", b"", str(exc).encode()
    except KeyboardInterrupt as exc:
        code = getattr(exc, "returncode", None)
        status = "interrupted"
        stdout = getattr(exc, "stdout", b"") or b""
        stderr = (getattr(exc, "stderr", b"") or b"") + b"\nInterrupted by host"
        interrupted = True
    with state(a.root, write=True) as db:
        db.execute("""UPDATE trial SET finished=CURRENT_TIMESTAMP,status=?,exit_code=?,
                      stdout=?,stderr=?,metrics=? WHERE id=?""",
                   (status, code, stdout, stderr, metrics, trial))
        result = view(db, trial, compact=True)
    if interrupted:
        raise KeyboardInterrupt
    return result
