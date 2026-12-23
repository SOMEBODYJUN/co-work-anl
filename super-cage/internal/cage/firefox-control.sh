#!/usr/bin/env bash
set -euo pipefail
runtime=/run/cage-firefox
info_file=/usr/local/share/cage-firefox/info.html
case "${1:-}" in
  password) test "$#" -eq 1; exec cat "$runtime/password" ;;
  stream) test "$#" -eq 1; exec /usr/bin/socat STDIO "UNIX-CONNECT:$runtime/vnc.sock" ;;
  open) test "$#" -eq 1; exec /usr/bin/socat -t 35 STDIO "UNIX-CONNECT:$runtime/oauth.sock" ;;
  download)
    test "$#" -eq 1
    export HOME=/var/lib/cage-firefox
    exec /usr/bin/python3 -I -X utf8 /usr/local/share/cage-firefox/downloads.py
    ;;
  info)
    test "$#" -eq 1
    printf 'file://%s\n' "$info_file" | /usr/bin/socat -t 35 STDIO "UNIX-CONNECT:$runtime/oauth.sock"
    ;;
  stop)
    # ExecStop only. Give Firefox time to flush its profile while X and
    # D-Bus are still available, before systemd tears down the whole group.
    test "$#" -eq 1
    [[ -s "$runtime/browser.pid" ]] || exit 0
    pid=$(<"$runtime/browser.pid")
    [[ "$pid" =~ ^[1-9][0-9]*$ ]] || exit 2
    # Some ESR versions exit immediately on SIGTERM. Ask Openbox to close
    # this browser's windows first, allowing Firefox to save site data.
    export DISPLAY=:79 XAUTHORITY="$runtime/Xauthority"
    requested=false
    while read -r window _ owner _; do
      [[ "$owner" == "$pid" && "$window" =~ ^0x[[:xdigit:]]+$ ]] || continue
      if /usr/bin/wmctrl -i -c "$window" 2>/dev/null; then requested=true; fi
    done < <(/usr/bin/wmctrl -lp 2>/dev/null)
    if [[ "$requested" == true ]] && /usr/bin/timeout 9 /usr/bin/tail --pid="$pid" -s .2 -f /dev/null; then
      exit 0
    fi
    # Keep a bounded fallback for a wedged display or an unresponsive app.
    if kill -TERM "$pid" 2>/dev/null; then
      /usr/bin/timeout 2 /usr/bin/tail --pid="$pid" -s .2 -f /dev/null || true
    fi
    ;;
  oauth)
    test "$#" -eq 1
    IFS= read -r -t 3 -n 8193 url
    test "${#url}" -le 8192
    case "$url" in *[[:space:][:cntrl:]\\]*) exit 2 ;; esac
    if [[ "$url" == "file://$info_file" ]]; then
      test -r "$info_file"
    else
      [[ "$url" == https://* ]] || exit 2
      address="${url#https://}"
      authority="${address%%[/?#]*}"
      path="${address#"$authority"}"
      path="${path%%[?#]*}"
      host=$(printf '%s' "${authority%:443}" | LC_ALL=C tr A-Z a-z)
      case "$host${path%/}" in
        auth.openai.com|auth.openai.com/*|accounts.google.com|accounts.google.com/*|\
        chatgpt.com/auth/login|chatgpt.com/api/auth/signin|chatgpt.com/api/auth/signin/openai|\
        platform.openai.com/auth/login) ;;
        *) exit 2 ;;
      esac
      # Repeated callbacks from a retrying CLI or an MFA handoff must reuse
      # the same Firefox tab.  Serialize the check so two near-simultaneous
      # requests cannot both create a duplicate authorization page.  The
      # marker contains only a digest and a short expiry, never OAuth state.
      lock="$runtime/oauth-open.lock"
      for _ in {1..20}; do
        if mkdir "$lock" 2>/dev/null; then break; fi
        sleep .05
      done
      [[ -d "$lock" ]] || exit 1
      trap 'rmdir "$lock" 2>/dev/null || true' EXIT
      marker="$runtime/oauth-open.state"
      digest=$(printf '%s' "$url" | /usr/bin/sha256sum | /usr/bin/awk '{print $1}')
      now=$(/usr/bin/date +%s)
      if [[ -r "$marker" ]] && read -r old_digest old_at < "$marker" &&
         [[ "$old_digest" == "$digest" && "$old_at" =~ ^[0-9]+$ ]] &&
         (( now >= old_at && now - old_at < 900 )) &&
         [[ -s "$runtime/browser.pid" ]] && read -r browser_pid < "$runtime/browser.pid" &&
         [[ "$browser_pid" =~ ^[1-9][0-9]*$ ]] && kill -0 "$browser_pid" 2>/dev/null; then
        printf 'ok\n'
        exit 0
      fi
    fi
    profile_args=()
    if [[ -r "$runtime/browser-profile-name" ]]; then
      # The session registers this profile as the default. Let Firefox's
      # remoting client select the running instance without an explicit
      # profile argument, which avoids starting a second profile on ESR.
      profile_name=$(<"$runtime/browser-profile-name")
      [[ -n "$profile_name" && "$profile_name" != *$'\n'* ]] || exit 1
    elif [[ -r "$runtime/browser-profile" ]]; then
      profile=$(<"$runtime/browser-profile")
      [[ "$profile" == /* && "$profile" != *$'\n'* ]] || exit 1
      profile_args=(-profile "$profile")
    fi
    /usr/bin/firefox-esr "${profile_args[@]}" --new-tab "$url" >/dev/null 2>&1 &
    opener_pid=$!
    for _ in {1..20}; do
      if ! kill -0 "$opener_pid" 2>/dev/null; then
        if ! wait "$opener_pid"; then exit 1; fi
        break
      fi
      sleep .05
    done
    disown "$opener_pid" 2>/dev/null || true
    if [[ "$url" != "file://$info_file" ]]; then
      printf '%s %s\n' "$digest" "$now" > "$marker"
      chmod 0600 "$marker"
    fi
    printf 'ok\n'
    ;;
  return)
    test "$#" -eq 1
    IFS= read -r -t 3 -n 8193 url
    test "${#url}" -le 8192
    case "$url" in *[[:cntrl:]]*) exit 2 ;; codex://*) ;; *) exit 2 ;; esac
    export CAGE_FIREFOX_RETURN=1
    exec /usr/local/bin/cage-open "$url"
    ;;
  *) exit 2 ;;
esac
