package cage

import (
	"os"
	"os/exec"
	"strings"
	"testing"
)

func TestFirefoxSessionReadiness(t *testing.T) {
	// Run the session's second stage without a real display or bus. Use
	// regular files for socket paths, and model Bash's multi-PID kill -0.
	const fixture = `
if [[ "$scenario" != no-display && "$scenario" != slow ]]; then touch "$XDG_RUNTIME_DIR/vnc.sock"; fi
if [[ "$scenario" != no-opener && "$scenario" != slow ]]; then touch "$XDG_RUNTIME_DIR/oauth.sock"; fi
xauth() { :; }
tigervncpasswd() { :; }
Xtigervnc() { :; }
xdpyinfo() { :; }
openbox() { :; }
browser() { :; }
socat() { :; }
wait() { :; }
ticks=0
sleep() {
  ticks=$((ticks+1))
  if [[ "$scenario" == slow ]]; then
    if (( ticks == 2 )); then touch "$XDG_RUNTIME_DIR/vnc.sock"; fi
    if (( ticks == 4 )); then touch "$XDG_RUNTIME_DIR/oauth.sock"; fi
  fi
  if (( ticks > 5 )); then echo timeout; exit 1; fi
}
kill() {
  [[ "$1" == -0 ]] || exit 90
  shift
  local pid dead=
  case "$scenario" in
    display-exit) dead=$display_pid ;;
    wm-exit) dead=$wm_pid ;;
    browser-exit) dead=$browser_pid ;;
    opener-exit) dead=${opener_pid:-} ;;
  esac
  for pid; do
    if [[ "$pid" != "$dead" ]]; then return 0; fi
  done
  echo dead
  return 1
}
xprop() { echo '_NET_CLIENT_LIST(WINDOW): window id # 0x4'; }
wmctrl() {
  [[ "$*" == -lp ]] || exit 91
  echo "0x004 0 0 host unrelated window"
  if [[ "$scenario" != wrong-window ]] && (( ticks >= 1 )); then
    echo "0x011 0 $browser_pid host browser"
  fi
}
systemd-notify() {
  [[ "$1" == --ready && "$NOTIFY_SOCKET" == /test/notify ]] || exit 92
  echo ready
}
`
	script := fixture + strings.NewReplacer("/usr/bin/firefox-esr", "browser", "-S ", "-f ").Replace(firefoxSession)
	for scenario, want := range map[string]string{
		"normal": "ready", "slow": "ready",
		"wrong-window": "timeout", "no-display": "timeout", "no-opener": "timeout",
		"display-exit": "dead", "wm-exit": "dead", "browser-exit": "dead", "opener-exit": "dead",
	} {
		t.Run(scenario, func(t *testing.T) {
			dir := t.TempDir()
			cmd := exec.CommandContext(t.Context(), "bash", "-c", script, "session", "/test/notify")
			cmd.Env = append(os.Environ(), "HOME="+dir, "XDG_RUNTIME_DIR="+dir, "scenario="+scenario)
			output, err := cmd.CombinedOutput()
			if (err == nil) != (want == "ready") || string(output) != want+"\n" {
				t.Fatalf("readiness: %v, output %q, want %q", err, output, want)
			}
		})
	}
}
