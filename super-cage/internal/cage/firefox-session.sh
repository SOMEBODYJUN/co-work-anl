#!/usr/bin/env bash
set -euo pipefail
umask 077
export MOZ_ENABLE_WAYLAND=0 PATH=/usr/bin:/bin
export XDG_CONFIG_HOME="$HOME/.config" XDG_CURRENT_DESKTOP=Openbox
if (( $# == 0 )); then
  # dbus-daemon can signal READY=1 before either of our sockets exists.
  # Only the final systemd-notify below should announce this service.
  notify_socket=$NOTIFY_SOCKET
  unset NOTIFY_SOCKET
  # Debian's xdg-mime touches mimeapps.list before creating the directory.
  # A fresh profile can otherwise report success without a GIO handler.
  mkdir -p "$XDG_CONFIG_HOME"
  XDG_CURRENT_DESKTOP=X-Generic xdg-mime default cage-firefox-codex.desktop x-scheme-handler/codex
  exec /usr/bin/dbus-run-session -- "$0" "$notify_socket"
fi
export DISPLAY=:79 XAUTHORITY="$XDG_RUNTIME_DIR/Xauthority"
touch "$XAUTHORITY"
xauth -f "$XAUTHORITY" add "$DISPLAY" . "$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')"
od -An -N4 -tx1 /dev/urandom | tr -d ' \n' > "$XDG_RUNTIME_DIR/password"
tigervncpasswd -f < "$XDG_RUNTIME_DIR/password" > "$XDG_RUNTIME_DIR/vnc-password"
Xtigervnc "$DISPLAY" -geometry 1600x1000 -depth 24 -rfbport -1 \
  -rfbunixpath "$XDG_RUNTIME_DIR/vnc.sock" -rfbunixmode 0600 -nolisten tcp \
  -AcceptCutText=0 -SendCutText=0 \
  -auth "$XAUTHORITY" -SecurityTypes VncAuth -PasswordFile "$XDG_RUNTIME_DIR/vnc-password" &
display_pid=$!
for ((i=0; i<100; i++)); do
  if xdpyinfo >/dev/null 2>&1; then break; fi
  kill -0 "$display_pid"
  sleep .1
done
xdpyinfo >/dev/null
openbox &
wm_pid=$!
/usr/bin/firefox-esr about:blank &
browser_pid=$!
printf '%s\n' "$browser_pid" > "$XDG_RUNTIME_DIR/browser.pid"
for ((i=0; i<250; i++)); do
  kill -0 "$display_pid" "$wm_pid" "$browser_pid"
  if xprop -root _NET_CLIENT_LIST 2>/dev/null | grep -q '0x[1-9a-f]'; then
    # The caller closes its write side as soon as it sends the URL. Keep
    # the reply path alive through the browser command's 12-second timeout.
    socat -t 15 "UNIX-LISTEN:$XDG_RUNTIME_DIR/oauth.sock,mode=0600,fork,max-children=4" \
      'EXEC:/usr/local/bin/cage-firefox-control oauth' &
    opener_pid=$!
    for ((j=0; j<50; j++)); do
      if [[ -S "$XDG_RUNTIME_DIR/oauth.sock" ]]; then break; fi
      kill -0 "$opener_pid"
      sleep .1
    done
    test -S "$XDG_RUNTIME_DIR/oauth.sock"
    NOTIFY_SOCKET="$1" systemd-notify --ready
    wait -n "$display_pid" "$wm_pid" "$browser_pid" "$opener_pid"
    exit
  fi
  sleep .1
done
exit 1
