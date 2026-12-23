#!/usr/bin/env bash
set -euo pipefail
umask 077
export MOZ_ENABLE_WAYLAND=0 PATH=/usr/bin:/bin
# The generic session's Pulse socket is private to that session. Firefox has
# its own group-authenticated endpoint and keeps normal site permissions.
export PULSE_SERVER=unix:/var/lib/cage-firefox-audio/native
export XDG_CONFIG_HOME="$HOME/.config" XDG_CURRENT_DESKTOP=CageFirefox:Openbox
if (( $# == 0 )); then
  # dbus-daemon can signal READY=1 before either of our sockets exists.
  # Only the final systemd-notify below should announce this service.
  notify_socket=$NOTIFY_SOCKET
  unset NOTIFY_SOCKET
  # A retained Openbox preference takes precedence over a generic xdg-mime
  # default. Scope our handler to this session and leave both lists alone.
  mkdir -p "$XDG_CONFIG_HOME"
  install -m 0600 -T /dev/stdin "$XDG_CONFIG_HOME/cagefirefox-mimeapps.list" <<'CALLBACK_DEFAULT'
[Default Applications]
x-scheme-handler/codex=cage-firefox-codex.desktop;
CALLBACK_DEFAULT
  # GIO silently falls back to another application for an unusable entry.
  handler=$(LC_ALL=C /usr/bin/gio mime x-scheme-handler/codex | sed -n '1p')
  [[ "$handler" == *": cage-firefox-codex.desktop" ]] || {
    echo '无法设置 Firefox 登录回调，请更新环境组件后重试。' >&2
    exit 1
  }
  exec /usr/bin/dbus-run-session -- "$0" "$notify_socket"
fi
export DISPLAY=:79 XAUTHORITY="$XDG_RUNTIME_DIR/Xauthority"
touch "$XAUTHORITY"
xauth -f "$XAUTHORITY" add "$DISPLAY" . "$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')"
od -An -N4 -tx1 /dev/urandom | tr -d ' \n' > "$XDG_RUNTIME_DIR/password"
tigervncpasswd -f < "$XDG_RUNTIME_DIR/password" > "$XDG_RUNTIME_DIR/vnc-password"
firefox_profile_root="${XDG_CONFIG_HOME:-$HOME/.config}/mozilla/firefox"
firefox_profile=
firefox_profile_name=
if [[ -r "$firefox_profile_root/profiles.ini" ]]; then
  # ESR can associate its active profile with an installation entry while
  # a different profile is marked Default=1. Read keys in any order.
  mapfile -t firefox_registry < <(awk '
    /^\[/ {
      profile = $0 ~ /^\[Profile[0-9]+\]$/
      install = $0 ~ /^\[Install[[:xdigit:]]+\]$/
      if (profile) count++
      next
    }
    /^Name=/ && profile { names[count] = substr($0, 6) }
    /^Path=/ && profile { paths[count] = substr($0, 6) }
    /^Default=1$/ && profile { defaults[count] = 1 }
    /^Default=/ && install { installs[substr($0, 9)] = 1 }
    END {
      for (i = 1; i <= count; i++) {
        if (paths[i] == "") continue
        if (!first) first = i
        if (defaults[i] && !preferred) preferred = i
        if (paths[i] in installs) { installed = i; matches++ }
      }
      selected = matches == 1 ? installed : preferred ? preferred : first
      if (selected) print paths[selected] "\n" names[selected]
    }
  ' "$firefox_profile_root/profiles.ini")
  firefox_profile_path=${firefox_registry[0]:-}
  firefox_profile_name=${firefox_registry[1]:-}
  if [[ -n "$firefox_profile_path" ]]; then
    if [[ "$firefox_profile_path" = /* ]]; then firefox_profile="$firefox_profile_path"; else firefox_profile="$firefox_profile_root/$firefox_profile_path"; fi
  fi
fi
if [[ -z "$firefox_profile" ]]; then
  for candidate in "$firefox_profile_root"/*; do
    if [[ -f "$candidate/compatibility.ini" ]]; then
      firefox_profile="$candidate"
      break
    fi
  done
fi
if [[ -z "$firefox_profile" ]]; then firefox_profile="$firefox_profile_root/cage.default"; fi
if [[ ! -r "$firefox_profile_root/profiles.ini" ]]; then
  mkdir -p "$firefox_profile_root"
  {
    printf '[General]\nStartWithLastProfile=1\nVersion=2\n\n'
    printf '[Profile0]\nName=cage\nIsRelative=0\nPath=%s\nDefault=1\n' "$firefox_profile"
  } > "$firefox_profile_root/profiles.ini"
  chmod 0600 "$firefox_profile_root/profiles.ini"
  firefox_profile_name=cage
fi
mkdir -p "$firefox_profile"
printf '%s\n' "$firefox_profile" > "$XDG_RUNTIME_DIR/browser-profile"
chmod 0600 "$XDG_RUNTIME_DIR/browser-profile"
if [[ -n "$firefox_profile_name" && "$firefox_profile_name" != *$'\n'* ]]; then
  printf '%s\n' "$firefox_profile_name" > "$XDG_RUNTIME_DIR/browser-profile-name"
  chmod 0600 "$XDG_RUNTIME_DIR/browser-profile-name"
else
  rm -f "$XDG_RUNTIME_DIR/browser-profile-name"
fi
firefox_language="${CAGE_LANGUAGE:-en-US}"
if [[ ! "$firefox_language" =~ ^[A-Za-z]{2,3}(-[A-Za-z0-9]{2,8})*$ ]]; then firefox_language=en-US; fi
firefox_prefs="$firefox_profile/user.js"
firefox_prefs_next="$firefox_prefs.next.$$"
{
  printf 'user_pref("intl.accept_languages", "%s");\n' "$firefox_language"
  printf 'user_pref("intl.locale.requested", "%s");\n' "$firefox_language"
  printf 'user_pref("intl.regional_prefs.use_os_locales", false);\n'
} > "$firefox_prefs_next"
chmod 0600 "$firefox_prefs_next"
mv -f "$firefox_prefs_next" "$firefox_prefs"
Xtigervnc "$DISPLAY" -geometry 1600x1000 -depth 24 -rfbport -1 \
  -rfbunixpath "$XDG_RUNTIME_DIR/vnc.sock" -rfbunixmode 0600 -nolisten tcp \
  -AcceptCutText=1 -SendCutText=1 \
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
profile_args=(-profile "$firefox_profile")
if [[ -n "$firefox_profile_name" && "$firefox_profile_name" != *$'\n'* ]]; then
  profile_args=(-P "$firefox_profile_name")
fi
/usr/bin/firefox-esr "${profile_args[@]}" about:blank &
browser_pid=$!
printf '%s\n' "$browser_pid" > "$XDG_RUNTIME_DIR/browser.pid"
# An unrelated X client can appear first. Match the same owner as ExecStop.
browser_window_id() {
  wmctrl -lp 2>/dev/null |
    awk -v pid="$browser_pid" '$1 ~ /^0x[[:xdigit:]]+$/ && $3 == pid { print $1; exit }'
}
opener_pid=
for ((i=0; i<250; i++)); do
  # Bash's kill succeeds if *any* of the supplied processes is alive.
  kill -0 "$display_pid"
  kill -0 "$wm_pid"
  kill -0 "$browser_pid"
  if [[ -n "$opener_pid" ]]; then kill -0 "$opener_pid"; fi
  window_id=$(browser_window_id || true)
  if [[ -S "$XDG_RUNTIME_DIR/vnc.sock" && -n "$window_id" ]]; then
    if [[ -z "$opener_pid" ]]; then
      wmctrl -ir "$window_id" -b add,maximized_vert,maximized_horz || true
      # The caller closes its write side as soon as it sends the URL. Keep
      # the reply path alive through the browser command's bounded wait.
      socat -t 35 "UNIX-LISTEN:$XDG_RUNTIME_DIR/oauth.sock,mode=0600,fork,max-children=4" \
        'EXEC:/usr/local/bin/cage-firefox-control oauth' &
      opener_pid=$!
    elif [[ -S "$XDG_RUNTIME_DIR/oauth.sock" ]]; then
      NOTIFY_SOCKET="$1" systemd-notify --ready
      wait -n "$display_pid" "$wm_pid" "$browser_pid" "$opener_pid"
      exit
    fi
  fi
  sleep .1
done
exit 1
