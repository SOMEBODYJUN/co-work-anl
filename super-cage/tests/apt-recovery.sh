#!/usr/bin/env bash
# Exercise the guest preflight against private dpkg state. APT only checks and
# simulates against local indexes. No network, privileged calls or host changes.
set -euo pipefail
for tool in dpkg dpkg-query apt-get; do
  if ! command -v "$tool" >/dev/null; then echo "skip: requires $tool"; exit 0; fi
done
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
db="$root/var/lib/dpkg"
mkdir -p "$db"/{updates,info,triggers} "$root"/{lists/partial,cache/archives/partial,empty}
touch "$db/status" "$db/info/cage-fixture.list" "$db/info/cage-lib.list"
cat >"$db/updates/0000" <<'PACKAGE'
Package: cage-fixture
Status: install ok unpacked
Architecture: all
Version: 1
Maintainer: Test <test@example.invalid>
Depends: cage-lib
Description: interrupted installation

PACKAGE
echo 'deb http://fixture.invalid/debian trixie main' >"$root/sources.list"
cat >"$root/apt.conf" <<EOF
Dir::Etc::parts "$root/empty";
Dir::Etc::main "/dev/null";
Dir::Etc::sourcelist "$root/sources.list";
Dir::Etc::sourceparts "-";
Dir::State "$db";
Dir::State::status "$db/status";
Dir::State::lists "$root/lists";
Dir::Cache "$root/cache";
Dir::Log "$root/log";
EOF
cat >"$root/preflight.sh" <<'SH'
set -eu
export DPKG_ADMINDIR="$db"
sudo() {
  if read -r line; then exit 91; fi
  if [ "$*" = 'env DEBIAN_FRONTEND=noninteractive dpkg --configure -a' ]; then
    echo configure >>"$root/events"
    dpkg --root="$root" --log="$root/dpkg.log" --force-not-root --configure -a
    return
  fi
  [ "$1 $2 $3 $4 $5" = "env LC_ALL=C DEBIAN_FRONTEND=noninteractive APT_CONFIG=$root/apt.conf apt-get" ] || exit 92
  case "$*" in
    *' DPkg::Lock::Timeout=60 -qq check')
      echo check >>"$root/events"
      [ "$mode" != killed ] || return 137
      "$@" ;;
    *' Acquire::Retries=0 '*' install --no-install-recommends --no-remove --fix-broken --simulate')
      echo simulate >>"$root/events"
      if [ "$mode" = replacement ]; then
        printf '%s\n' 'Inst cage-lib (1 fixture.invalid [all])' 'Inst existing [1] (2 fixture.invalid [all])'
      else
        "$@"
      fi ;;
    *' install --no-install-recommends --no-remove --fix-broken -y')
      echo install >>"$root/events"
      [ "$mode" != ineffective ] || return 0
      [ "$mode" = success ] || return 100
      # Simulate only the unpack of the missing dependency. Real dpkg must
      # complete configuration of both packages before setup may resume.
      cat >"$db/updates/0000" <<'PACKAGE'
Package: cage-lib
Status: install ok unpacked
Architecture: all
Version: 1
Maintainer: Test <test@example.invalid>
Description: missing dependency

PACKAGE
      ;;
    *) exit 93 ;;
  esac
}
SH
sed -e 's|^    \. /etc/os-release$|    ID=debian VERSION_ID=13|' \
    -e 's|/etc/apt/|"$root"/etc/apt/|g' -e 's|/var/lib/dpkg/updates/|"$db"/updates/|g' \
    internal/cage/apt-recovery.sh >>"$root/preflight.sh"
echo 'echo continued >>"$root/events"' >>"$root/preflight.sh"
run() {
  local result=0
  : > "$root/events"
  CAGE_SETUP_RESUME="${4:-0}" CAGE_APT_CONFIG="$root/apt.conf" root="$root" db="$db" mode="$1" \
    sh -s <"$root/preflight.sh" >"$root/output" 2>&1 || result=$?
  if [[ "$result" != "$2" || "$(paste -sd, "$root/events")" != "$3" ]]; then
    cat "$root/output" "$root/events" >&2
    echo "$1 returned $result, expected $2 with events $3" >&2
    exit 1
  fi
}
# No candidate: APT proposes removal and --no-remove rejects it. The original
# journal has been consumed so retries must use the remaining unpacked state.
run unavailable 100 configure,simulate
[[ ! -e "$db/updates/0000" ]]
grep -q 'Status: install ok unpacked' "$db/status"
run replacement 1 configure,simulate
cat >"$root/lists/fixture.invalid_debian_dists_trixie_main_binary-$(dpkg --print-architecture)_Packages" <<'PACKAGE'
Package: cage-lib
Architecture: all
Version: 1
Filename: cage-lib.deb
Description: missing dependency
Size: 12

PACKAGE
run interrupted 100 configure,simulate,install
run success 0 configure,simulate,install,configure,check,continued
[[ "$(grep -c 'Status: install ok installed' "$db/status")" == 2 ]]
run healthy 0 check,continued

# Interrupt a replacement after the old dependency is gone. The dependent
# package is already configured so dpkg succeeds even with a broken graph.
sed -n '/^Package: cage-fixture$/,/^$/p' "$db/status" > "$db/updates/0000"
: > "$db/status"
run interrupted 100 configure,check,simulate,install
[[ ! -e "$db/updates/0000" ]]
grep -q 'Status: install ok installed' "$db/status"
# Neither a pending journal nor an unpacked package remains on retry.
run killed 137 check
run replacement 100 check,simulate
run ineffective 100 check,simulate,install,configure,check
run success 0 configure,check,simulate,install,configure,check,continued 1
[[ "$(grep -c 'Status: install ok installed' "$db/status")" == 2 ]]
run healthy 0 check,continued
