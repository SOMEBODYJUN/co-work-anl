"""Private X11 screen for the Linux Minecraft client and native input tests."""
from contextlib import contextmanager
import os
from pathlib import Path
import re
import secrets
import select
import socket
import subprocess
import tempfile


def _free_display():
    # Reserve an ephemeral loopback port during selection. Xvfb must still
    # confirm the exact number on its own -displayfd before any client starts.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        port = probe.getsockname()[1]
        if port <= 6000:
            raise RuntimeError("The system assigned a port outside the X11 range")
        return port - 6000


@contextmanager
def virtual_display(runtime_root, evidence_dir, env=None):
    """Yield a child environment, keeping its X authority private and short-lived."""
    root = Path(runtime_root).resolve()
    bins = root / "display/bin"
    work = root / "display-work"
    work.mkdir(mode=0o700, exist_ok=True)
    evidence = Path(evidence_dir).resolve()
    evidence.mkdir(parents=True, exist_ok=True)
    child = dict(os.environ if env is None else env)
    number = _free_display()
    address = f"127.0.0.1:{number}"
    child.update(DISPLAY=address, LIBGL_ALWAYS_SOFTWARE="1", GALLIUM_DRIVER="llvmpipe",
                 LIBGL_DRIVERS_PATH="/usr/lib/x86_64-linux-gnu/dri", ALSOFT_DRIVERS="null",
                 PATH=str(bins) + os.pathsep + child.get("PATH", os.defpath))
    with tempfile.TemporaryDirectory(prefix="x11-", dir=work) as cwd:
        # xkbcomp resolves relative output below -xkbdir. Mount the read-only
        # host definitions here so the .xkm file stays in this private cwd.
        for name in ("compat", "geometry", "keycodes", "rules", "symbols", "types"):
            (Path(cwd) / name).symlink_to(Path("/usr/share/X11/xkb") / name)
        auth = Path(cwd) / "authority"
        auth.touch(mode=0o600)
        child["XAUTHORITY"] = str(auth)
        # The cookie never appears in the command line or logs.
        result = subprocess.run([bins / "xauth", "-f", auth, "-"], env=child, cwd=cwd,
                                input=f"add {address} MIT-MAGIC-COOKIE-1 {secrets.token_hex(16)}\n",
                                text=True, capture_output=True, timeout=10)
        if result.returncode or not auth.stat().st_size:
            raise RuntimeError("Could not generate the X11 authority file")
        log_path = evidence / "xvfb.log"
        with log_path.open("ab") as log:
            reader, writer = os.pipe()
            server = None
            try:
                try:
                    server = subprocess.Popen(
                        [bins / "Xvfb", f":{number}", "-screen", "0", "1280x720x24",
                         "-displayfd", str(writer), "-auth", auth, "-fp", "built-ins", "-xkbdir", "."],
                        pass_fds=(writer,), env=child, cwd=cwd, stdout=log, stderr=subprocess.STDOUT)
                finally:
                    os.close(writer)
                if not select.select([reader], [], [], 20)[0] or os.read(reader, 64) != f"{number}\n".encode():
                    log.flush()
                    detail = log_path.read_text(errors="replace")[-2000:]
                    raise RuntimeError(f"Xvfb failed to open a private display. Inspect {log_path}\n{detail}")
                yield child
            finally:
                os.close(reader)
                if server is not None and server.poll() is None:
                    server.terminate()
                    try:
                        server.wait(timeout=10)
                    except subprocess.TimeoutExpired:
                        server.kill()
                        server.wait()


def check_glx(env):
    """Require a real llvmpipe context supporting Minecraft's OpenGL 3.2 baseline."""
    result = subprocess.run(["glxinfo", "-B"], env=env, text=True, capture_output=True, timeout=30)
    fields = dict(line.split(": ", 1) for line in result.stdout.splitlines() if ": " in line)
    renderer = fields.get("OpenGL renderer string", "")
    version = fields.get("OpenGL core profile version string", "")
    parsed = re.match(r"(\d+)\.(\d+)", version)
    if (result.returncode or "llvmpipe" not in renderer.lower() or not parsed
            or tuple(map(int, parsed.groups())) < (3, 2)):
        raise RuntimeError(f"OpenGL context check failed (renderer={renderer!r}, version={version!r})")
    return {"renderer": renderer, "version": version}
