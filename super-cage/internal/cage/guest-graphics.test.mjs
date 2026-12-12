import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { readFileSync } from "node:fs";
import test from "node:test";

// Exercise the shared install / component update preflight. Only the package
// database and sudo boundary are fixtures. No display or root access needed.
const services = readFileSync(new URL("./guest-services.sh", import.meta.url), "utf8");
const preflight = services.slice(0, services.indexOf("# Publish browser assets")).replace(". /etc/os-release", ":");
assert.match(preflight, /cage_missing_graphics/);
const script = `
set -euo pipefail
cage_is_ubuntu() { [[ "$ID" == ubuntu ]]; }
cage_install_ubuntu_browser() { :; }
dpkg-query() {
  [[ "$1" == -W && "$2" == '-f=\${db:Status-Status}' ]] || return 2
  [[ " $MISSING " != *" $3 "* ]] || return 1
  printf installed
}
sudo() {
  [[ "$1" == env && "$2" == DEBIAN_FRONTEND=noninteractive && "$3" == APT_CONFIG=/fixture/apt.conf && "$4" == apt-get ]] || exit 91
  shift 4
  echo "$*"
  [[ "$*" != *"$FAIL"* ]] || return 100
  if [[ "$*" == *' install '* ]]; then MISSING=; fi
}
${preflight}
${preflight}
echo ready
`;

function start(env) {
  return spawnSync("bash", ["-c", script], {
    env: { ID: "debian", VERSION_ID: "13", CAGE_APT_CONFIG: "/fixture/apt.conf",
      MISSING: "", FAIL: "none", ...env },
    encoding: "utf8",
  });
}

const refresh = "-o APT::Update::Error-Mode=any update\n";
const install = "-o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove ";
test("cold Debian 13 graphics setup repairs only missing libraries, once", () => {
  for (const missing of ["libegl1", "libegl-mesa0 libgl1-mesa-dri", "libegl1 libegl-mesa0 libglx-mesa0 libgl1-mesa-dri"]) {
    const result = start({ MISSING: missing });
    assert.equal(result.status, 0, result.stderr);
    assert.equal(result.stdout, refresh + install + missing + "\nready\n");
  }
});

test("a complete guest or another distribution needs no graphics downloads", () => {
  for (const env of [{}, { ID: "ubuntu", MISSING: "libegl1" }, { VERSION_ID: "12", MISSING: "libegl1" }]) {
    const result = start(env);
    assert.equal(result.status, 0, result.stderr);
    assert.equal(result.stdout, "ready\n");
  }
});

test("graphics provisioning stops on package errors before interrupting the display", () => {
  for (const fail of ["update", "install"]) {
    const result = start({ MISSING: "libegl1", FAIL: fail });
    assert.equal(result.status, 100, result.stderr);
    assert.equal(result.stdout, refresh + (fail === "install" ? install + "libegl1\n" : ""));
  }
});
