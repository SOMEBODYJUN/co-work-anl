#!/usr/bin/env bash
set -euo pipefail
test "$#" -eq 0
IFS= read -r url
test "${#url}" -le 8192
case "$url" in *[[:cntrl:]]*) exit 2 ;; codex://*) ;; *) exit 2 ;; esac
# The app can request authorization before its first window signals READY.
# Wait only for that same service invocation, leaving time for the handoff
# within the Firefox callback unit's 20-second lifetime. Never start an app.
session=
read_session() {
  local snapshot current=
  snapshot=$(systemctl show -p ActiveState -p InvocationID cage-chatgpt-desktop.service)
  state=
  while IFS='=' read -r key value; do
    case "$key" in
      ActiveState) state=$value ;;
      InvocationID) current=$value ;;
    esac
  done <<< "$snapshot"
  [[ -n "$current" && ( -z "$session" || "$session" = "$current" ) ]] || exit 1
  session=$current
}
for ((attempt=0; ; attempt++)); do
  read_session
  case "$state" in
    active|reloading) break ;;
    activating) (( attempt < 40 && SECONDS < 8 )) || exit 1; sleep .2 ;;
    *) exit 1 ;;
  esac
done
test -f /run/cage-desktop/keyring-ready
export DISPLAY=:78 XAUTHORITY=/run/cage-desktop/Xauthority XDG_RUNTIME_DIR=/run/cage-desktop
DBUS_SESSION_BUS_ADDRESS=$(cat /run/cage-desktop/bus-address)
test -n "$DBUS_SESSION_BUS_ADDRESS"
export DBUS_SESSION_BUS_ADDRESS
# Do not open a new primary instance if the session ended while we read
# its runtime files. The service can still be active as the app exits.
[[ -s "$XDG_RUNTIME_DIR/app.pid" ]] || exit 1
app_pid=$(<"$XDG_RUNTIME_DIR/app.pid")
[[ "$app_pid" =~ ^[1-9][0-9]*$ ]] || exit 1
kill -0 "$app_pid" 2>/dev/null
check_primary() {
  read_session
  [[ "$state" == active || "$state" == reloading ]] || exit 1
  # The input wrapper may outlive the primary app during shutdown. An
  # unchanged unit state alone cannot confirm that the handoff succeeded.
  local current
  IFS= read -r current 2>/dev/null < "$XDG_RUNTIME_DIR/app.pid" || exit 1
  [[ "$current" == "$app_pid" ]] || exit 1
  kill -0 "$app_pid" 2>/dev/null
}
check_primary
# Deep-link launches must use the same runtime boundary as the systemd
# service. This strips controller variables and aliases private Cage paths
# before the official application starts. Leave time for cage-open to send
# a retry notice even when the secondary instance hangs.
/usr/bin/timeout -k 1 6 /usr/bin/python3 -I /usr/local/bin/client_runtime.py /usr/bin/chatgpt "$url" >/dev/null 2>&1
check_primary
