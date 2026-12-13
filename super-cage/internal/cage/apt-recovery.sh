#!/bin/sh
# Finish pending configuration and check installed dependencies before the
# APT bootstrap, including retries after dpkg has consumed its journal.
set -e
(
  if [ "${CAGE_SETUP_RESUME:-}" = 1 ]; then
    # Older setup scripts wrote these files directly. Before dpkg recovery
    # can invoke APT, remove exact truncated prefixes missing a required value.
    remove_truncated_node_config() (
      target=$1 prefix=$2
      [ -f "$target" ] && [ ! -L "$target" ] && [ -s "$target" ] || exit 0
      size=$(wc -c < "$target")
      if [ "$size" -le "${#prefix}" ] && printf '%s' "$prefix" | head -c "$size" | cmp -s - "$target"; then
        printf 'Removing incomplete NodeSource configuration: %s\n' "$target"
        sudo rm -f "$target" </dev/null
      fi
    )
    node_list=/etc/apt/sources.list.d/nodesource.list
    if [ -s "$node_list" ] && [ ! -L "$node_list" ]; then
      node_arch=$(dpkg --print-architecture)
      remove_truncated_node_config "$node_list" \
        "deb [arch=$node_arch signed-by=/etc/apt/keyrings/nodesource.asc] https://deb.nodesource.com/node_24.x nodistro "
    fi
    remove_truncated_node_config /etc/apt/preferences.d/nodejs \
      'Package: nodejs
Pin: origin deb.nodesource.com
Pin-Priority: '
  else
    . /etc/os-release
    [ "$ID" = debian ] && [ "${VERSION_ID:-}" = 13 ] || exit 0
  fi
  pending_configuration() {
    [ "${CAGE_SETUP_RESUME:-}" = 1 ] && return 0
    # APT refuses even a journal whose packages are all marked installed.
    for journal in /var/lib/dpkg/updates/[0-9]*; do
      [ -f "$journal" ] || continue
      case "${journal##*/}" in *[!0-9]*) continue;; esac
      return 0
    done
    # Consume every state because the calling shell may have enabled pipefail.
    dpkg-query -W -f='${db:Status-Status}\n' | grep -Ex 'unpacked|half-configured' >/dev/null
  }
  recovery_apt() {
    sudo env LC_ALL=C DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get \
      -o Acquire::Retries=0 -o Acquire::http::Timeout=15 -o Acquire::https::Timeout=15 \
      -o DPkg::Lock::Timeout=60 "$@" </dev/null
  }
  status=0
  if pending_configuration; then
    sudo env DEBIAN_FRONTEND=noninteractive dpkg --configure -a </dev/null || status=$?
  fi
  if [ "$status" = 0 ]; then
    # An installed package can lose a dependency without needing configuration.
    # This check uses local indexes only, including on a clean startup.
    recovery_apt -qq check && exit 0
    status=$?
    [ "$status" = 100 ] || exit "$status"
  else
    # Database, lock and signal failures are not dependency problems.
    [ "$status" = 1 ] || exit "$status"
  fi
  repair_dependencies() {
    recovery_apt install --no-install-recommends --no-remove --fix-broken "$@"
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
  recovery_apt -qq check
)
