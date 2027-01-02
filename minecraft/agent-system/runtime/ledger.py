"""Publish one checked change against the tip. No stash, reset, merge commit or force push."""
from __future__ import annotations

from contextlib import contextmanager
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import subprocess
from tempfile import TemporaryDirectory
import time
import uuid

ROOT = Path(__file__).resolve().parents[3]
SYSTEM = Path("minecraft/agent-system")
DATA = SYSTEM / "runtime"
PRIVATE = Path(".state/production")
BRANCH = "work/ai-workstation"
REF = "refs/heads/" + BRANCH
ORIGIN = "https://github.com/SOMEBODYJUN/co-work-anl.git"
CA = Path("/opt/codex/browser-runtime/acs-proxy-ca-bundle.pem")
SECRET = re.compile(r"github_pat_|gh[pousr]_[A-Za-z0-9_]{12,}|sk-[A-Za-z0-9_-]{20,}|"
                    r"-----BEGIN [\w ]*PRIVATE KEY|https?://[^/\s]+@|"
                    r"(?:AKIA|ASIA)[A-Z0-9]{16}|(?:GIT_ASKPASS|WCG_CHECKPOINT_TOKEN_FILE)=|"
                    r"/(?:workspace|mnt/data|home|tmp|root)/|\.state/(?:production/(?:bindings|work|identity)|studio-v1/pages)|file://|"
                    r"(?i:authorization:\s*(?:basic|bearer)|chatgpt-export|private[_ -]?(?:note|marker))")


def require(condition, message):
    if not condition:
        raise ValueError(message)


def public(text):
    require(isinstance(text, str) and text.strip() and not SECRET.search(text),
            "公开内容为空或可能含私有信息，请在本机清理后再提交")
    return text.strip()


def identifier(value):
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]{0,63}", public(value)), "编号须用小写 ASCII、数字、- 或 _")
    return value


def digest(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def load(path, default=None):
    return json.loads(path.read_bytes()) if path.is_file() else default


def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + "." + uuid.uuid4().hex + ".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)


@contextmanager
def locked():
    PRIVATE.mkdir(mode=0o700, parents=True, exist_ok=True)
    with (PRIVATE / "writer.lock").open("ab") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def git(*args, env=None, data=None, check=True):
    proc = subprocess.run(["git", *map(str, args)], env=env, input=data,
                          capture_output=True, timeout=300)
    if check and proc.returncode:
        message = proc.stderr.decode(errors="replace").strip()
        raise ValueError(f"git {args[0]} 失败，改动已保留 " +
                         ("（私有路径或凭据已省略）" if SECRET.search(message) else message[:380]))
    return proc


def value(*args, **kwargs):
    return git(*args, **kwargs).stdout.decode().strip()


def environment():
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0")
    token_path = value("config", "--local", "--get", "wcg.tokenFile", check=False)
    if token_path:
        # Use the caller's uploaded helper. Never put the PAT on the command line,
        # in a URL, a commit, or a published receipt.
        require(all(value("remote", "get-url", *opts, "--all", "origin") == ORIGIN
                    for opts in ([], ["--push"])), "凭据仅可用于本项目 origin，核对 work.py open 参数")
        require(not Path(token_path).resolve().is_relative_to(ROOT), "凭据必须在仓库外")
        helper = Path(os.environ.get("AGENT_WORK_PY", "")).resolve()
        require(helper.is_file() and not helper.is_relative_to(ROOT),
                "将 AGENT_WORK_PY 设为本次上传、执行 open 的 work.py 仓库外路径")
        try:
            env = runpy.run_path(str(helper))["environment"](token_path)
        except Exception as exc:
            raise ValueError("work.py 临时认证准备失败，请核对本次上传的凭据路径") from exc
    if CA.is_file():
        env["GIT_SSL_CAINFO"] = str(CA)
    return env


def revision():
    return value("rev-parse", "HEAD")


class Ledger:
    """Each reducer reads current files, returns paths -> bytes + a public response.

    In synchronized mode reducers never mutate tracked files. Git builds a sibling
    candidate with a private index. Until the remote accepts it the checked out
    branch stays at its original head. Retrying re-runs the business checks.
    """

    def __init__(self, local):
        self.local = local
        require(value("branch", "--show-current") == BRANCH, f"仅在 {BRANCH} 操作")
        self.env = None if local else environment()
        self.pending = PRIVATE / "pending.json"
        self.tools = self.tool_version()

    @staticmethod
    def tool_version():
        paths = [Path("agent_work.py"), Path("minecraft/tools/studio_sources.py")]
        return {str(path): digest(path.read_bytes()) for path in paths + sorted(DATA.glob("*.py"))}

    def sync(self):
        require(not value("status", "--porcelain", "--untracked-files=no") and
                not value("ls-files", "--others", "--exclude-standard", "--", str(DATA)),
                "存在本地改动，先独立保存。不会自动 stash、重置或一起推送")
        git("fetch", "--quiet", "--no-tags", "origin", REF, env=self.env)
        tip = value("rev-parse", "FETCH_HEAD")
        if revision() != tip:
            require(not git("merge-base", "--is-ancestor", "HEAD", tip, check=False).returncode,
                    "本地有未推送提交或分支已分叉，需先核对提交，不能合并派工")
            git("merge", "--ff-only", "--quiet", tip, env=self.env)
        if self.pending.is_file():
            pending = load(self.pending)
            accepted = git("merge-base", "--is-ancestor", pending["commit"], tip, check=False)
            if accepted.returncode == 0:
                self.pending.unlink()
                return pending
            require(accepted.returncode == 1, "前次推送结果未明，先核对远端")
            self.pending.unlink()
        require(self.tools == self.tool_version(), "运行器已随分支更新，请重新运行原命令")

    def commit(self, base, changes, action):
        with TemporaryDirectory(dir=PRIVATE) as tmp:
            env = dict(self.env, GIT_INDEX_FILE=str(Path(tmp).resolve() / "index"))
            git("read-tree", base, env=env)
            for path, data in sorted(changes.items()):
                oid = value("hash-object", "-w", "--stdin", data=data, env=env)
                git("update-index", "--add", "--cacheinfo", f"100644,{oid},{path}", env=env)
            # The unchanged excluded blobs remain promised by origin. Asking
            # write-tree to verify every blob turns a sparse blob:none checkout
            # into a full download; new/changed payloads were hashed above.
            tree = value("write-tree", "--missing-ok", env=env)
            env.setdefault("GIT_AUTHOR_NAME", "Minecraft production")
            env.setdefault("GIT_AUTHOR_EMAIL", "production@localhost")
            env.setdefault("GIT_COMMITTER_NAME", env["GIT_AUTHOR_NAME"])
            env.setdefault("GIT_COMMITTER_EMAIL", env["GIT_AUTHOR_EMAIL"])
            return value("commit-tree", tree, "-p", base, "-m", "Minecraft production " + action, env=env)

    def run(self, action, reducer):
        if self.local:
            require(not self.pending.exists(), "先执行联网 start 对账上次写入")
            changes, result = reducer()
            # --local is only for one supervised checkout. Publish the receipt
            # last, so a missing payload can never look like a valid delivery.
            for path, data in changes.items():
                write(path, data)
            return dict(mode="local", public_files=list(map(str, changes)), **result)
        # A newly drafted plan must not silently adopt a changed goal during
        # fetch or during a retry after another checkout won the push race.
        focus = DATA / "focus.json"
        initial_goal = load(focus)
        recovered = self.sync()
        if recovered and action != "start":
            raise ValueError("上次推送已确认 " + recovered["commit"] + "。先用 start 核对结果再继续")
        for attempt in range(8):
            if action not in {"start", "context", "impact", "audit", "search", "coverage"}:
                require(load(focus) == initial_goal, "目标已更新。请先 start 核对后再决定是否继续")
            base = revision()
            changes, result = reducer()
            if not changes:
                return dict(mode="synced", tip=base, recovered=recovered, **result)
            commit = self.commit(base, changes, action)
            write(self.pending, encode(dict(commit=commit, action=action)))
            # A broken response alone never tells whether the remote advanced.
            push = git("push", "--quiet", "origin", f"{commit}:{REF}", env=self.env, check=False)
            accepted = self.sync()
            if accepted:
                return dict(mode="pushed", commit=commit, retries=attempt, **result)
            require(push.returncode and revision() != base,
                    "推送未被接受，核对 origin 权限和分支。没有放行本次写入")
            time.sleep(0.04 * (attempt + 1))
        raise ValueError("多次并发更新，重新 start 后再试。草稿仍在本机")
