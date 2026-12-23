#!/usr/bin/env bash
set -euo pipefail
case "${1:-}" in
  claude) app='Claude Desktop'; other='ChatGPT'; other_unit=cage-chatgpt-desktop.service ;;
  chatgpt) app='ChatGPT'; other='Claude Desktop'; other_unit=cage-claude-desktop.service ;;
  *) exit 2 ;;
esac
unit="cage-$1-desktop.service"
# Both apps share the guest display, runtime directory and credential FIFO.
umask 077
mkdir -p "$HOME/.config/claude-cage"
exec 9>"$HOME/.config/claude-cage/desktop-start.lock"
flock -n 9 || { echo '另一个桌面应用正在启动，请稍后重试。' >&2; exit 1; }
other_state=$(systemctl is-active "$other_unit" 2>/dev/null) || true
case "$other_state" in
  inactive|failed|unknown) ;;
  *) echo "请先关闭 $other，再打开 $app。" >&2; exit 1 ;;
esac
require_managed_session() {
  test -f /run/cage-desktop/keyring-ready || { echo "请先保存并关闭现有 $app，再使用 Cage 账户重新打开。" >&2; exit 1; }
}
state=$(systemctl is-active "$unit" 2>/dev/null) || true
case "$state" in
  active|reloading) require_managed_session; exit 0 ;;
  activating|inactive|failed) ;;
  deactivating) echo "$app 正在关闭，请稍后重试。" >&2; exit 1 ;;
  *) echo "无法读取 $app 服务状态，请稍后重试。" >&2; exit 1 ;;
esac
# desktopKey sends 32 bytes as 43 unpadded base64 characters, without a
# newline. An interrupted SSH connection must not initialize a new keyring
# with a partial value or leave a new service waiting for a writer.
unset unlock_key
if ! IFS= read -r -t 3 -N 43 unlock_key || [[ "$unlock_key" == *[!a-zA-Z0-9+/]* ]]; then
  echo '桌面连接中断或解锁数据不完整，请重新打开应用。' >&2; exit 1
fi
if [[ "$state" == failed ]]; then sudo systemctl reset-failed "$unit"; fi
# Allow the full 45-second systemd startup budget, leaving room for the
# result to reach the workbench before its 55-second SSH deadline.
deadline=$((SECONDS + 48))
if [[ "$state" != activating ]]; then sudo systemctl start --no-block "$unit"; fi
# On a cold VM, display and desktop setup may take over 15 seconds. Give
# the FIFO up to 30 seconds within the existing overall service deadline.
unlock_deadline=$((SECONDS + 30))
while (( SECONDS < unlock_deadline )); do
  # A retry after an SSH disconnect can join an already unlocked startup.
  if [[ -f /run/cage-desktop/keyring-ready || -p /run/cage-desktop/unlock ]]; then break; fi
  previous=$state
  state=$(systemctl is-active "$unit") || true
  case "$state" in
    active|reloading) require_managed_session; exit 0 ;;
    activating) ;;
    # A --no-block start may still be queued on its first poll.
    inactive) [[ "$previous" != activating ]] || { echo '图形会话已停止。' >&2; exit 1; } ;;
    *) echo '图形会话未能启动。' >&2; exit 1 ;;
  esac
  sleep .1
done
if [[ ! -f /run/cage-desktop/keyring-ready ]]; then
  test -p /run/cage-desktop/unlock || { echo '等待凭据解锁通道超时。' >&2; exit 1; }
  # The session may stop between test -p and open. Never create a file or
  # write to a replacement that is not the session FIFO.
  if ! printf '%s' "$unlock_key" | timeout 10 /usr/bin/python3 -I -c '
import os, stat, sys
try:
    fd = os.open(sys.argv[1], os.O_WRONLY | os.O_NOFOLLOW)
    if not stat.S_ISFIFO(os.fstat(fd).st_mode):
        sys.exit(1)
    key = sys.stdin.buffer.read()
    if os.write(fd, key) != len(key):
        sys.exit(1)
except OSError:
    sys.exit(1)
' /run/cage-desktop/unlock; then
    test -f /run/cage-desktop/keyring-ready || { echo '桌面解锁通道已关闭，请重试。' >&2; exit 1; }
  fi
fi
unset unlock_key
while (( SECONDS < deadline )); do
  state=$(systemctl is-active "$unit") || true
  case "$state" in
    active|reloading) require_managed_session; exit 0 ;;
    activating) ;;
    *) echo "$app 未能启动或密钥环未能解锁；已有登录数据保持不变。" >&2; exit 1 ;;
  esac
  sleep .1
done
echo "$app 启动超时。" >&2
exit 1
