#!/usr/bin/env bash
set -euo pipefail
test "$#" -eq 0
IFS= read -r url
test "${#url}" -le 8192
case "$url" in *[[:cntrl:]]*) exit 2 ;; codex://*) ;; *) exit 2 ;; esac
systemctl is-active --quiet cage-chatgpt-desktop.service || exit 1
test -f /run/cage-desktop/keyring-ready
export DISPLAY=:78 XAUTHORITY=/run/cage-desktop/Xauthority XDG_RUNTIME_DIR=/run/cage-desktop
export DBUS_SESSION_BUS_ADDRESS="$(cat /run/cage-desktop/bus-address)"
exec /usr/bin/chatgpt "$url"
