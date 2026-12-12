#!/bin/sh
# Run in a Debian Cage terminal after the normal network check passes.
set -eu

if ! command -v curl >/dev/null 2>&1; then
  printf '%s\n' '客机缺少 curl，请先更新环境组件。' >&2
  exit 2
fi

printf 'UTC %s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)"
failed=0
for host in chatgpt.com auth.openai.com accounts.google.com; do
  code=0
  # Ignore shell proxy settings and .curlrc so this uses the ordinary guest
  # network path. Do not follow redirects or send any session data.
  result=$(curl -q --noproxy '*' --ipv4 --head --silent --output /dev/null \
    --connect-timeout 5 --max-time 8 \
    --write-out '%{http_code} %{time_namelookup} %{time_connect} %{time_appconnect}' \
    "https://$host/") || code=$?
  if [ "$code" -eq 0 ]; then
    printf '%s HTTPS %s\n' "$host" "${result%% *}"
    continue
  fi

  case "$code" in
    6) phase=DNS ;;
    7) phase=TCP ;;
    35|51|58|59|60|77|83|90|91) phase=TLS ;;
    28)
      phase=timeout
      # A zero timing means curl had not completed that phase.
      if [ -n "$result" ] && read -r _ dns tcp tls <<EOF
$result
EOF
      then
        case "$dns $tcp $tls" in
          '0.000000 '*) phase=DNS-timeout ;;
          *' 0.000000 0.000000') phase=TCP-timeout ;;
          *' 0.000000') phase=TLS-timeout ;;
          *) phase=HTTP-timeout ;;
        esac
      fi
      ;;
    *) phase=request ;;
  esac
  printf '%s %s (curl %s)\n' "$host" "$phase" "$code"
  failed=1
done
exit "$failed"
