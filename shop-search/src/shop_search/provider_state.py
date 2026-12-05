"""Private search-result cache and cooldowns shared between client processes."""

from contextlib import contextmanager
import fcntl
from hashlib import sha256
import json
import math
import os
from pathlib import Path
from tempfile import NamedTemporaryFile
import time


class ProviderStateError(RuntimeError):
    """Search cannot safely read or update provider pacing state."""

class ProviderStateBusy(RuntimeError):
    """The provider is busy past this caller's available time."""


def digest(value: str) -> str:
    return sha256(value.encode("utf-8")).hexdigest()


class ProviderState:
    _max_bytes = 4 * 1024 * 1024

    def __init__(self, state_dir: Path | None, scope: str):
        self._directory = state_dir
        self.key = digest(scope)
        self._memory = {"cache": {}}

    @contextmanager
    def access(self, *, deadline=None):
        if self._directory is None:
            yield self._memory
            return
        try:
            self._directory.mkdir(mode=0o700, parents=True, exist_ok=True)
            lock_path = self._directory / f"{self.key}.lock"
            lock = os.fdopen(os.open(lock_path, os.O_CREAT | os.O_RDWR, 0o600), "rb")
        except OSError as exc:
            raise ProviderStateError("Provider state is unavailable.") from exc
        with lock:
            try:
                self._lock(lock, deadline)
                path = self._directory / f"{self.key}.json"
                record, raw = self._read(path)
            except (OSError, ValueError) as exc:
                raise ProviderStateError("Provider state is unavailable.") from exc
            try:
                yield record
            finally:
                try:
                    self._save(path, record, raw)
                except (OSError, TypeError, ValueError) as exc:
                    raise ProviderStateError("Provider state is unavailable.") from exc

    @staticmethod
    def _lock(lock, deadline):
        if deadline is None:
            fcntl.flock(lock, fcntl.LOCK_EX)
            return
        while True:
            try:
                fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return
            except BlockingIOError:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    raise ProviderStateBusy("Provider state lock exceeded the caller's deadline.") from None
                time.sleep(min(0.05, remaining))

    def _read(self, path):
        try:
            with path.open("rb") as stream:
                raw = stream.read(self._max_bytes + 1)
        except FileNotFoundError:
            return {"cache": {}}, b'{"cache":{}}'
        if len(raw) > self._max_bytes:
            raise ValueError("Provider state exceeds size limit.")
        record = json.loads(raw)
        if not isinstance(record, dict) or not isinstance(record.get("cache"), dict):
            raise ValueError("Provider state has an unexpected format.")
        for key in ("access_until", "retry_at", "next_request_at"):
            value = record.get(key, 0)
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError("Provider state has malformed timing data.")
        return record, raw

    def _save(self, path, record, previous):
        while True:
            raw = json.dumps(record, ensure_ascii=False, separators=(",", ":"), allow_nan=False).encode("utf-8")
            if len(raw) <= self._max_bytes:
                break
            cache = record["cache"]
            if not cache:
                raise ValueError("Provider state exceeds size limit.")
            cache.pop(next(iter(cache)))
        if raw == previous:
            return
        temp = None
        try:
            with NamedTemporaryFile(dir=path.parent, prefix=".provider-", delete=False) as stream:
                temp = Path(stream.name)
                stream.write(raw)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temp, path)
        finally:
            if temp is not None:
                temp.unlink(missing_ok=True)
