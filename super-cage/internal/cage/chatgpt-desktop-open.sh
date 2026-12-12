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
for ((attempt=0; ; attempt++)); do
  snapshot=$(systemctl show -p ActiveState -p InvocationID cage-chatgpt-desktop.service)
  state= current=
  while IFS='=' read -r key value; do
    case "$key" in
      ActiveState) state=$value ;;
      InvocationID) current=$value ;;
    esac
  done <<< "$snapshot"
  [[ -n "$current" && ( -z "$session" || "$session" = "$current" ) ]] || exit 1
  session=$current
  case "$state" in
    active|reloading) break ;;
    activating) (( attempt < 40 )) || exit 1; sleep .2 ;;
    *) exit 1 ;;
  esac
done
test -f /run/cage-desktop/keyring-ready
export DISPLAY=:78 XAUTHORITY=/run/cage-desktop/Xauthority XDG_RUNTIME_DIR=/run/cage-desktop
DBUS_SESSION_BUS_ADDRESS=$(cat /run/cage-desktop/bus-address)
test -n "$DBUS_SESSION_BUS_ADDRESS"
export DBUS_SESSION_BUS_ADDRESS
# Deep-link launches must use the same runtime boundary as the systemd
# service. This strips controller variables and aliases private Cage paths
# before the official application starts.
exec /usr/bin/python3 -I /usr/local/bin/client_runtime.py /usr/bin/chatgpt "$url"
