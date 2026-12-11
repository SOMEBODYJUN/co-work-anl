#!/usr/bin/env bash
set -euo pipefail
runtime=/run/cage-firefox
case "${1:-}" in
  password) test "$#" -eq 1; exec cat "$runtime/password" ;;
  stream) test "$#" -eq 1; exec /usr/bin/socat STDIO "UNIX-CONNECT:$runtime/vnc.sock" ;;
  open) test "$#" -eq 1; exec /usr/bin/socat -t 15 STDIO "UNIX-CONNECT:$runtime/oauth.sock" ;;
  oauth)
    test "$#" -eq 1
    IFS= read -r -t 3 -n 8193 url
    test "${#url}" -le 8192
    case "$url" in *[[:space:][:cntrl:]\\]*) exit 2 ;; esac
    case "$url" in
      https://auth.openai.com|https://auth.openai.com[/?#]*|https://accounts.google.com|https://accounts.google.com[/?#]*) ;;
      *) exit 2 ;;
    esac
    /usr/bin/timeout 12 /usr/bin/firefox-esr --new-tab "$url" >/dev/null 2>&1
    printf 'ok\n'
    ;;
  return)
    test "$#" -eq 1
    IFS= read -r -t 3 -n 8193 url
    test "${#url}" -le 8192
    case "$url" in *[[:cntrl:]]*) exit 2 ;; codex://*) ;; *) exit 2 ;; esac
    exec /usr/local/bin/cage-open "$url"
    ;;
  *) exit 2 ;;
esac
