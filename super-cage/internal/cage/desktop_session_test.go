package cage

import (
	"os"
	"os/exec"
	"strings"
	"testing"
)

func TestChatGPTDesktopSessionReadiness(t *testing.T) {
	// Exercise the second stage of the real session. The fixture models
	// X11 window owners, process lifetimes and sockets without a display.
	const fixture = `
export CAGE_DESKTOP_SESSION=1 CAGE_NOTIFY_SOCKET=/fixture/notify DBUS_SESSION_BUS_ADDRESS=unix:path=/fixture
touch "$HOME/files.sock"
if [[ "$scenario" != no-display && "$scenario" != slow ]]; then touch "$HOME/vnc.sock"; fi
dbus-update-activation-environment() { :; }
xauth() { :; }
tigervncpasswd() { :; }
Xtigervnc() { :; }
xdpyinfo() { :; }
openbox() { :; }
mkfifo() {
  if [[ "$scenario" == writer-disconnected ]]; then
    printf '%s' short > "$XDG_RUNTIME_DIR/unlock"
  else
    printf 'A%.0s' {1..43} > "$XDG_RUNTIME_DIR/unlock"
  fi
}
gnome-keyring-daemon() {
  [[ "$*" == "--unlock --components=secrets" ]] || exit 96
  cmp -s - <(printf 'A%.0s' {1..43}) || { echo incomplete >&2; exit 97; }
}
gdbus() { echo false; }
command() { [[ "$*" == "-v xsettingsd" && "$scenario" != dpi-unavailable ]] && return 1; builtin command "$@"; }
xsettingsd() { return 1; }
files() { :; }
input() {
  if [[ "$scenario" == dpi-unavailable ]]; then
    [[ "$*" == *"--force-device-scale-factor=2"* && ! -f "$HOME/xsettings.pid" ]] || exit 98
  fi
  "$@"
}
kill() {
  [[ "$1" == -0 && -n "${input_pid:-}" ]] || return 0
  # Wait for the real inner launcher to publish the application PID.
  for i in {1..100}; do [[ -s "$HOME/app.pid" ]] && break; /bin/sleep .01; done
  [[ -s "$HOME/app.pid" ]] || exit 90
  if [[ "$scenario" == lost-portal ]]; then rm -f "$HOME/files.sock"; fi
  local dead=
  case "$scenario" in
    display-exit) dead=$display_pid ;;
    wm-exit) dead=${session_pids[1]} ;;
    files-exit) dead=$files_pid ;;
    input-exit) dead=$input_pid ;;
    app-exit) dead=$(<"$HOME/app.pid") ;;
  esac
  if [[ "$2" == "$dead" ]]; then echo dead; return 1; fi
}
sleep() {
  [[ -n "${input_pid:-}" ]] || exit 91
  SECONDS=$((SECONDS + 5))
  if [[ "$scenario" == slow ]] && (( SECONDS > 30 )); then touch "$HOME/vnc.sock"; fi
}
xprop() {
  case "$*" in
    '-root _NET_CLIENT_LIST') echo '_NET_CLIENT_LIST(WINDOW): window id # 0x001, 0x002' ;;
    '-id 0x001 _NET_WM_PID') echo '_NET_WM_PID(CARDINAL) = 1' ;;
    '-id 0x002 _NET_WM_PID')
      case "$scenario" in
        wrong-window) return 1 ;;
        child-window)
          printf 'PPid:\t%s\n' "$(<"$HOME/app.pid")" > "$HOME/1234567.status"
          echo '_NET_WM_PID(CARDINAL) = 1234567' ;;
        *) echo "_NET_WM_PID(CARDINAL) = $(<"$HOME/app.pid")" ;;
      esac ;;
    *) exit 92 ;;
  esac
}
systemd-notify() {
  [[ "$*" == --ready && "$NOTIFY_SOCKET" == /fixture/notify ]] || exit 93
  if [[ "$scenario" == slow ]] && (( SECONDS < 30 )); then exit 94; fi
  echo ready
}
wait() {
  [[ "$*" == "-n -p exited $display_pid ${session_pids[1]} $files_pid $input_pid" ]] || exit 95
  exited=$input_pid
  if [[ "$scenario" == portal-stopped ]]; then exited=$files_pid; fi
  if [[ "$scenario" == app-failed ]]; then return 9; fi
}
`
	script := fixture + strings.NewReplacer(
		"/run/cage-desktop", `"$HOME"`, "-S ", "-f ",
		"/usr/local/bin/cage-display-governor", `"$HOME/governor"`,
		"/usr/local/bin/cage-desktop-files", "files", "/usr/local/bin/cage-input-session", "input",
		"/usr/bin/python3 -I /usr/local/bin/client_runtime.py", "/bin/true",
		"/usr/bin/python3 - <<'CAGE_DESKTOP_DPI_READY'", "false <<'CAGE_DESKTOP_DPI_READY'",
		`"/proc/$owner/status"`, `"$HOME/$owner.status"`,
	).Replace(desktopSession)
	for _, tc := range []struct {
		scenario, output string
		exit             int
	}{
		{"normal", "ready", 0}, {"slow", "ready", 0}, {"child-window", "ready", 0}, {"dpi-unavailable", "ready", 0},
		{"no-browser-handler", "登录浏览器", 1},
		{"wrong-window", "超时", 1}, {"no-display", "超时", 1}, {"lost-portal", "超时", 1},
		{"display-exit", "dead", 1}, {"wm-exit", "dead", 1}, {"files-exit", "dead", 1}, {"input-exit", "dead", 1},
		{"app-exit", "超时", 1}, {"writer-disconnected", "解锁", 1},
		{"portal-stopped", "ready", 1}, {"app-failed", "ready", 9},
	} {
		t.Run(tc.scenario, func(t *testing.T) {
			dir := t.TempDir()
			handler := "/usr/bin/true"
			if tc.scenario == "no-browser-handler" {
				handler = dir + "/missing"
			}
			start := strings.ReplaceAll(script, "/usr/local/bin/cage-chatgpt-web", handler)
			cmd := exec.CommandContext(t.Context(), "bash", "-c", start, "session", "chatgpt")
			cmd.Env = append(os.Environ(), "HOME="+dir, "scenario="+tc.scenario,
				"XDG_CONFIG_HOME="+dir+"/.config", "XDG_DATA_HOME="+dir+"/.local/share",
				"XDG_CONFIG_DIRS="+dir+"/system", "XDG_DATA_DIRS="+dir+"/system")
			out, err := cmd.CombinedOutput()
			if cmd.ProcessState.ExitCode() != tc.exit || !strings.Contains(string(out), tc.output) ||
				(tc.output != "ready" && strings.Contains(string(out), "ready")) {
				t.Fatalf("session: %v, output %q, want %q and exit %d", err, out, tc.output, tc.exit)
			}
		})
	}
}

func TestChatGPTDesktopStartWaitsForManagedSession(t *testing.T) {
	// Fast-forward the shell clock through a slow start. Exercise the real
	// FIFO with a disposable value and use an unlocked session on retries.
	const fixture = `
systemctl() {
  case "$*" in
    'is-active cage-claude-desktop.service') echo inactive; return 3 ;;
    'is-active cage-chatgpt-desktop.service')
      if [[ ! -f "$HOME/started" ]]; then
        case "$scenario" in
          stopping) echo deactivating; return 3 ;;
          no-status) return 1 ;;
          resume) touch "$HOME/started" "$HOME/keyring-ready"; echo activating; return 3 ;;
          resume-locked) touch "$HOME/started"; mkfifo "$HOME/unlock"; echo activating; return 3 ;;
          restart) echo failed; return 3 ;;
          active) touch "$HOME/keyring-ready"; echo active; return 0 ;;
          *) echo inactive; return 3 ;;
        esac
      fi
      case "$scenario" in
        failed) echo failed; return 3 ;;
        timeout) echo activating; return 3 ;;
        no-pipe) echo activating; return 3 ;;
        stopped-before-pipe)
          if (( SECONDS < 5 )); then echo activating; else echo inactive; fi
          return 3 ;;
        late-pipe|cold-pipe)
          if [[ "$scenario" == cold-pipe ]] && (( SECONDS < 20 )); then echo activating; return 3; fi
          if (( SECONDS < 5 )); then echo inactive; return 3; fi
          if [[ ! -p "$HOME/unlock" ]]; then mkfifo "$HOME/unlock"; echo activating; return 3; fi ;;
        slow) if (( SECONDS < 40 )); then echo activating; return 3; fi ;;
      esac
      echo active ;;
    *) exit 90 ;;
  esac
}
sudo() {
  if [[ "$scenario" == restart ]]; then
    if [[ "$*" == 'systemctl reset-failed cage-chatgpt-desktop.service' ]]; then touch "$HOME/reset"; return; fi
    [[ -f "$HOME/reset" ]] || exit 95
  fi
  [[ "$*" == 'systemctl start --no-block cage-chatgpt-desktop.service' ]] || exit 91
  case "$scenario" in
    stopping|no-status|resume|resume-locked|active|disconnected|truncated|invalid) echo unexpected-start; exit 93 ;;
  esac
  touch "$HOME/started"
  case "$scenario" in
    no-pipe|stopped-before-pipe|late-pipe|cold-pipe) ;;
    *) mkfifo "$HOME/unlock" ;;
  esac
}
timeout() {
  if [[ "$scenario" == no-reader ]]; then shift; /usr/bin/timeout .2 "$@"; return; fi
  if [[ "$scenario" == stopped || "$scenario" == lost-pipe ]]; then
    # An interrupted service can lose its runtime directory after the test -p.
    rm "$HOME/unlock"
    if [[ "$scenario" == lost-pipe ]]; then touch "$HOME/unlock"; fi
    /usr/bin/timeout "$@" || return 1
    exit 94
  fi
  printf 'A%.0s' {1..43} | /usr/bin/timeout 5 cmp -s - "$HOME/unlock" &
  reader=$!
  /usr/bin/timeout "$@" || return 1
  wait "$reader" || exit 92
  if [[ "$scenario" != unmanaged ]]; then touch "$HOME/keyring-ready"; fi
}
sleep() { SECONDS=$((SECONDS + 5)); }
`
	script := fixture + strings.ReplaceAll(desktopStart, "/run/cage-desktop", `"$HOME"`)
	for scenario, want := range map[string]string{
		"slow": "", "active": "", "resume": "", "newline": "", "unmanaged": "请先保存", "failed": "未能启动", "timeout": "启动超时",
		"stopping": "正在关闭", "no-status": "读取", "stopped": "解锁", "lost-pipe": "解锁",
		"disconnected": "连接", "truncated": "连接", "invalid": "连接",
		"restart": "", "resume-locked": "", "late-pipe": "", "cold-pipe": "", "stopped-before-pipe": "已停止",
		"no-pipe": "解锁通道超时", "no-reader": "解锁通道已关闭",
	} {
		t.Run(scenario, func(t *testing.T) {
			cmd := exec.CommandContext(t.Context(), "bash", "-c", script, "start", "chatgpt")
			dir := t.TempDir()
			cmd.Env = append(os.Environ(), "HOME="+dir, "scenario="+scenario)
			input := strings.Repeat("A", 43)
			switch scenario {
			case "disconnected", "active":
				input = ""
			case "truncated":
				input = input[:42]
			case "invalid":
				input = input[:42] + "!"
			case "newline":
				input += "\n"
			}
			cmd.Stdin = strings.NewReader(input)
			out, err := cmd.CombinedOutput()
			if (err == nil) != (want == "") || !strings.Contains(string(out), want) || strings.Contains(string(out), strings.Repeat("A", 15)) {
				t.Fatalf("start: %v, output %q, want %q", err, out, want)
			}
			if scenario == "stopped" || scenario == "lost-pipe" {
				info, err := os.Stat(dir + "/unlock")
				if scenario == "stopped" && !os.IsNotExist(err) || scenario == "lost-pipe" && (err != nil || info.Size() != 0) {
					t.Fatal("interrupted session wrote to a regular file")
				}
			}
		})
	}
}
