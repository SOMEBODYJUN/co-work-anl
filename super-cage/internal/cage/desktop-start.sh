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
if systemctl is-active --quiet "$unit"; then
  require_managed_session
  exit 0
fi
if systemctl is-failed --quiet "$unit"; then
  sudo systemctl reset-failed "$unit"
fi
# Allow the full 45-second systemd startup budget, leaving room for the
# result to reach the workbench before its 55-second SSH deadline.
deadline=$((SECONDS + 48))
sudo systemctl start --no-block "$unit"
for i in $(seq 1 150); do
  # A retry after an SSH disconnect can join an already unlocked startup.
  if [[ -f /run/cage-desktop/keyring-ready || -p /run/cage-desktop/unlock ]]; then break; fi
  if systemctl is-failed --quiet "$unit"; then
    echo '图形会话未能启动。' >&2; exit 1
  fi
  sleep .1
done
if [[ ! -f /run/cage-desktop/keyring-ready ]]; then
  test -p /run/cage-desktop/unlock || { echo '等待凭据解锁通道超时。' >&2; exit 1; }
  # The internal random key comes exclusively from SSH stdin, never argv or disk.
  timeout 10 sh -c 'cat > /run/cage-desktop/unlock'
fi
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
