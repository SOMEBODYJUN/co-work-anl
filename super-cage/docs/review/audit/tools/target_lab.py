"""Probe real lab capabilities without mocks, privilege changes or network changes."""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import shutil
import socket
import subprocess
import sys
import tempfile


def command(argv):
    try:
        result = subprocess.run(argv, capture_output=True, text=True, timeout=15)
        return {"status": "PASS" if result.returncode == 0 else "BLOCKED",
                "returncode": result.returncode, "stdout": result.stdout[-8192:], "stderr": result.stderr[-2048:]}
    except (OSError, subprocess.TimeoutExpired) as error:
        return {"status": "BLOCKED", "error": str(error)}


def socket_probe(family, directory):
    try:
        with socket.socket(family, socket.SOCK_STREAM) as listener:
            address = str(directory / "probe.sock") if family == socket.AF_UNIX else ("127.0.0.1", 0)
            listener.bind(address)
            listener.listen(1)
            with socket.socket(family, socket.SOCK_STREAM) as client:
                client.settimeout(2)
                client.connect(listener.getsockname())
                peer, _ = listener.accept()
                with peer:
                    peer.settimeout(2)
                    client.sendall(b"lab-probe")
                    if peer.recv(9) != b"lab-probe":
                        raise OSError("probe bytes differed")
        return {"status": "PASS", "operation": "real bind/connect/send/recv"}
    except OSError as error:
        return {"status": "BLOCKED", "errno": error.errno, "error": str(error)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--role", required=True, choices=("windows-host", "debian-guest"))
    parser.add_argument("--scratch", type=Path, required=True, help="Existing isolated writable test directory")
    parser.add_argument("--run-id", required=True, help="Same ID on the paired real host and guest")
    args = parser.parse_args()
    checks = {}
    system = platform.system()
    checks["target_os"] = {"status": "BLOCKED", "observed": system}
    if args.role == "windows-host" and system == "Windows":
        version = sys.getwindowsversion()
        checks["target_os"] = {"status": "PASS" if version.build >= 22000 else "BLOCKED", "build": version.build}
        ps = shutil.which("powershell.exe")
        checks["hypervisor_platform"] = command([ps, "-NoProfile", "-NonInteractive", "-Command",
            "$ErrorActionPreference='Stop'; $f=Get-WindowsOptionalFeature -Online -FeatureName HypervisorPlatform; if($f.State -ne 'Enabled'){throw 'HypervisorPlatform is not enabled'}; $f.State.ToString()"
        ]) if ps else {"status": "BLOCKED", "error": "PowerShell is unavailable"}
    elif args.role == "debian-guest" and system == "Linux":
        try:
            release = dict(line.split("=", 1) for line in Path("/etc/os-release").read_text().splitlines() if "=" in line)
            release = {k: v.strip('"') for k, v in release.items()}
            checks["target_os"] = {"status": "PASS" if release.get("ID") == "debian" and release.get("VERSION_ID") == "13" else "BLOCKED",
                                   "id": release.get("ID"), "version_id": release.get("VERSION_ID")}
        except OSError as error:
            checks["target_os"]["error"] = str(error)
        nft = shutil.which("nft")
        checks["firewall_observer"] = command([nft, "list", "ruleset"]) if nft else {"status": "BLOCKED", "error": "nft not installed"}
        capture = shutil.which("tcpdump")
        # -D enumerates capture devices; it does not capture user traffic.
        checks["capture_devices"] = command([capture, "-D"]) if capture else {"status": "BLOCKED", "error": "tcpdump not installed"}
    try:
        checks["network_interfaces"] = {"status": "PASS", "interfaces": [name for _, name in socket.if_nameindex()]}
    except OSError as error:
        checks["network_interfaces"] = {"status": "BLOCKED", "errno": error.errno, "error": str(error)}
    try:
        with tempfile.TemporaryDirectory(prefix="boundary-preflight-", dir=args.scratch.resolve(strict=True)) as temporary:
            directory = Path(temporary)
            checks["tcp_socket"] = socket_probe(socket.AF_INET, directory)
            if args.role == "debian-guest":
                checks["unix_socket"] = socket_probe(socket.AF_UNIX, directory)
            expected = b"isolated preflight write\n"
            first, final = directory / "before", directory / "after"
            with first.open("xb") as stream:
                stream.write(expected)
                stream.flush()
                os.fsync(stream.fileno())
            first.replace(final)
            actual = final.read_bytes()
            checks["scratch_file_roundtrip"] = {"status": "PASS" if actual == expected else "BLOCKED",
                                                "sha256": hashlib.sha256(actual).hexdigest()}
    except OSError as error:
        checks["scratch_file_roundtrip"] = {"status": "BLOCKED", "errno": error.errno, "error": str(error)}
    ready = bool(checks) and all(check["status"] == "PASS" for check in checks.values())
    output = {"schema_version": 1, "run_id": args.run_id, "role": args.role,
              "recorded_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "platform": {"system": system, "machine": platform.machine(), "release": platform.release()},
              "checks": checks, "lab_status": "READY" if ready else "BLOCKED",
              "target_acceptance": "UNVERIFIED", "acceptance_credit": 0,
              "limitations": ["Capability checks do not prove installation, host/guest pairing, capture permissions, traffic blocking, power-loss recovery or product correctness."]}
    print(json.dumps(output, ensure_ascii=False, indent=2))
    return 0 if ready else 2


if __name__ == "__main__":
    sys.exit(main())
