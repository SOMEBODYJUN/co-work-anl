#!/bin/sh
set -eu
login=""
device_login=""
chatgpt_web=""
handoff_status=0
chatgpt_running() {
  # The application can request sign-in before its first window triggers
  # READY=1. is-active prints "activating" with a nonzero status until then.
  case "$(systemctl is-active cage-chatgpt-desktop.service 2>/dev/null || true)" in
    active|activating|reloading) return 0 ;;
    *) return 1 ;;
  esac
}
open_firefox() {
  # The socket transports one URL per line. Reject invalid input before a
  # partial URL can reach Firefox or start an unnecessary browser session.
  [ "${#1}" -le 8192 ] || return 1
  case "$1" in *[[:space:][:cntrl:]\\]*) return 1 ;; esac
  sudo -n systemctl start cage-firefox.service >/dev/null 2>&1 &&
    reply=$(printf '%s\n' "$1" | sudo -n -u cage-firefox /usr/local/bin/cage-firefox-control open) && [ "$reply" = ok ]
}
if [ "${1:-}" = --chatgpt-web ]; then
  [ "$#" -eq 2 ] || exit 2
  chatgpt_web=1
  shift
fi
if [ "${1:-}" = --login-id ]; then
  [ "$#" -ge 3 ] || exit 2
  login="$2"
  case "$login" in ''|*[!a-f0-9]*) exit 2 ;; esac
  [ "${#login}" = 24 ] || exit 2
  shift 2
fi
case "${1:-}" in
  --codex-authorization)
    [ "$#" -eq 1 ] || exit 2
    IFS= read -r url
    open_firefox "$url"
    exit
    ;;
  --codex-device-login)
    [ "$#" -eq 1 ] || exit 2
    device_login=1
    if open_firefox https://auth.openai.com/codex/device; then
      set -- /desktop-focus "" "" firefox
    else
      set -- /desktop-focus "" "" firefox retry-login
      handoff_status=1
    fi
    ;;
  --finish-login)
    [ -n "$login" ] || exit 2
    set -- /login-finish "" "$login"
    ;;
  tailscale:*)
    if [ "$(id -un)" = cage ]; then exec /usr/local/bin/cage-tailnet --browser-return; fi
    exec sudo -n -H -u cage /usr/local/bin/cage-tailnet --browser-return
    ;;
  codex://*)
    [ "$#" -eq 1 ] && [ "${#1}" -le 8192 ] || exit 2
    case "$1" in *[[:cntrl:]]*) exit 2 ;; esac
    if [ "$(id -un)" = cage ]; then
      printf '%s\n' "$1" | /usr/local/bin/cage-chatgpt-open || handoff_status=$?
    else
      printf '%s\n' "$1" | sudo -n -u cage /usr/local/bin/cage-chatgpt-open || handoff_status=$?
    fi
    if [ "$handoff_status" -eq 0 ]; then
      set -- /desktop-focus "" "" chatgpt
    elif [ "${CAGE_FIREFOX_RETURN:-}" = 1 ]; then
      # The socket service has no visible stderr. Give Firefox a fixed
      # retry notice without forwarding the callback or claiming success.
      set -- /desktop-focus "" "" firefox retry-login
    else
      exit "$handoff_status"
    fi
    ;;
  http://*|https://*|about:blank)
    if [ -n "$login" ]; then
      set -- /login-open "$1" "$login"
    else
      case ":${XDG_CURRENT_DESKTOP:-}:" in *:CageChatGPT:*) chatgpt_web=1 ;; esac
      if [ -n "${XDG_RUNTIME_DIR:-}" ] && [ "$(readlink -f "$XDG_RUNTIME_DIR")" = /run/cage-desktop ]; then
        chatgpt_web=1
      fi
      # Classify the desktop URL before checking systemd. During shutdown
      # or a failed status read, never send sign-in parameters to /new.
      address="${1#*://}"
      authority="${address%%[/?#]*}"
      path="${address#"$authority"}"
      path="${path%%[?#]*}"
      authority=$(printf '%s' "$authority" | LC_ALL=C tr A-Z a-z)
      host="${authority##*@}"
      host="${host%%:*}"
      # Match only sign-in paths on the shared web hosts. Keep this list
      # aligned with the independent check in cage-firefox-control.
      sign_in=""
      case "$host${path%/}" in
        auth.openai.com|auth.openai.com/*|\
        chatgpt.com/auth/login|chatgpt.com/api/auth/signin|chatgpt.com/api/auth/signin/openai|\
        platform.openai.com/auth/login)
          # Some openers drop both desktop environment variables. With the
          # app running, recognize exact OpenAI sign-in routes on that path too.
          if [ "$chatgpt_web" = 1 ] || chatgpt_running; then sign_in=1; fi
          ;;
        accounts.google.com|accounts.google.com/*)
          if [ "$chatgpt_web" = 1 ]; then sign_in=1; fi
          ;;
      esac
      if [ "$sign_in" = 1 ]; then
        # Only notify the workbench which pane to show. The authorization URL
        # stays between the application opener and independent Firefox.
        if [ "${1%%:*}" = https ] && [ "${authority%:443}" = "$host" ] &&
           chatgpt_running && open_firefox "$1"; then
          set -- /desktop-focus "" "" firefox
        else
          set -- /desktop-focus "" "" firefox retry-login
          handoff_status=1
        fi
      elif [ "$chatgpt_web" = 1 ] && chatgpt_running; then
        set -- /new "$1" "" chatgpt
      else
        set -- /new "$1"
      fi
    fi
    ;;
  *)
    # File operations belong to the desktop session, never the browser control
    # token. The host resolves them only within Cage project directories.
    exec /usr/local/bin/cage-desktop-files --open "${1:-}"
    ;;
esac
# sudo records its arguments in the system journal. Send the URL on stdin.
browser_request() {
  # Chromium already runs as cage-browser, whose sudo rules intentionally do
  # not allow running arbitrary commands (even as itself).
  if [ "$(id -un)" = cage-browser ]; then
    /usr/bin/node "$@"
  else
    sudo -u cage-browser /usr/bin/node "$@"
  fi
}
allowed_hosts=""
if [ "${1:-}" = "/login-open" ]; then
  allowed_hosts="${CAGE_LOGIN_ALLOWED_HOSTS:-}"
fi
printf '%s' "${2:-}" | browser_request --input-type=module -e '
import {readFileSync} from "node:fs";
const {token}=JSON.parse(readFileSync("/etc/claude-cage/browser-control.json","utf8"));
const payload={url:readFileSync(0,"utf8"),login:process.argv[2]};
if(["/desktop-focus","/new"].includes(process.argv[1])&&["chatgpt","firefox"].includes(process.argv[4]))payload.desktop_app=process.argv[4];
if(process.argv[1]==="/desktop-focus"&&process.argv[5]==="retry-login")payload.retry_login=true;
if(process.argv[1]==="/desktop-focus"&&process.argv[6]==="1")payload.device_login=true;
if(process.argv[1]==="/login-open"&&process.argv[3]){
  const extra=process.argv[3].split(",").map(s=>s.trim().toLowerCase()).filter(Boolean);
  if(extra.length)payload.allowed_hosts=extra;
}
const response=await fetch("http://127.0.0.1:18500"+process.argv[1],{method:"POST",headers:{Authorization:"Bearer "+token,"Content-Type":"application/json"},body:JSON.stringify(payload)});
if(!response.ok)process.exit(1);
' "$1" "${3:-}" "$allowed_hosts" "${4:-}" "${5:-}" "$device_login"
exit "$handoff_status"
