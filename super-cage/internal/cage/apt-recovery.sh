#!/bin/sh
# A failed dpkg --configure can consume the journal but leave an unpacked
# package waiting for a dependency. Check that state before the APT bootstrap.
set -e
(
  if [ "${CAGE_SETUP_RESUME:-}" != 1 ]; then
    . /etc/os-release
    [ "$ID" = debian ] && [ "${VERSION_ID:-}" = 13 ] || exit 0
    # Read all the states, including any numbered journal entries. Let
    # grep consume them all because a caller may have enabled pipefail.
    dpkg-query -W -f='${db:Status-Status}\n' | grep -Ex 'unpacked|half-configured' >/dev/null || exit 0
  fi
  if sudo env DEBIAN_FRONTEND=noninteractive dpkg --configure -a </dev/null; then
    exit 0
  else
    status=$?
  fi
  # Database, lock and signal failures are not dependency problems.
  [ "$status" = 1 ] || exit "$status"
  repair_dependencies() {
    sudo env LC_ALL=C DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get \
      -o Acquire::Retries=0 -o Acquire::http::Timeout=15 -o Acquire::https::Timeout=15 \
      -o DPkg::Lock::Timeout=60 install --no-install-recommends --no-remove --fix-broken "$@" </dev/null
  }
  # Use the interrupted install's existing indexes and cached packages.
  # APT's simulation prints "Inst name [old] (new ...)" for replacements,
  # and "Inst name (new ...)" for new dependencies. Reject replacements
  # and removals, and don't retry a failing maintainer script on its own.
  plan=$(repair_dependencies --simulate)
  if ! printf '%s\n' "$plan" | grep -E '^Inst [^ ]+ \(' >/dev/null ||
      printf '%s\n' "$plan" | grep -E '^(Remv |Purg |Inst [^ ]+ \[)' >/dev/null; then
    echo '依赖无法通过补装缺失的软件包恢复，请查看上方的软件包配置错误。' >&2
    exit "$status"
  fi
  echo '正在补装上次中断时缺失的依赖…'
  repair_dependencies -y
  sudo env DEBIAN_FRONTEND=noninteractive dpkg --configure -a </dev/null
)
