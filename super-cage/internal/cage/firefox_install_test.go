package cage

import (
	"os"
	"os/exec"
	"strings"
	"testing"
)

func TestFirefoxInstallRecoversInterruptedPackages(t *testing.T) {
	// Run the production maintenance script with only package operations and
	// the guest's locale file substituted. No network or root access needed.
	const fixture = `
set -euo pipefail
CAGE_APT_CONFIG=/test/apt.conf
flock() { [[ "$*" == '-n 9' ]]; }
dpkg-query() {
  [[ "$1" == -W && "$2" == '-f=${db:Status-Status}\n' ]] || return 94
  shift 2
  for package in "$@"; do
    if [[ "$scenario/$package" == partial/socat ]]; then echo unpacked; else echo installed; fi
  done
}
systemctl() {
  [[ "$*" == 'show -p ActiveState --value cage-firefox.service' ]] || exit 95
  case "$scenario" in
    running) echo active ;;
    starting) echo activating ;;
    stopping) echo deactivating ;;
    unavailable) return 1 ;;
    *) echo inactive ;;
  esac
}
sudo() {
	if [[ "$1" == install || "$1" == tee || "$1" == chmod ]]; then return 0; fi
  [[ "$1" == env && "$2" == DEBIAN_FRONTEND=noninteractive ]] || exit 90
  shift 2
  case "$*" in
    'dpkg --configure -a') echo configure; [[ "$scenario" != broken ]] ;;
    'APT_CONFIG=/test/apt.conf apt-get -o APT::Update::Error-Mode=any update') echo refresh; [[ "$scenario" != offline ]] ;;
    'APT_CONFIG=/test/apt.conf apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove --reinstall firefox-esr')
      echo reinstall
      case "$scenario" in
        missing-binary) touch "$HOME/firefox-esr"; chmod 755 "$HOME/firefox-esr" ;;
        still-missing) return 0 ;;
        reinstall-failed) return 1 ;;
        *) exit 96 ;;
      esac ;;
    'APT_CONFIG=/test/apt.conf apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove '*)
      for package in firefox-esr firefox-esr-l10n-zh-cn dbus-x11 xdg-utils libglib2.0-bin x11-utils xauth socat tigervnc-standalone-server tigervnc-tools openbox wmctrl libgl1-mesa-dri libegl1 libegl-mesa0 libglx-mesa0; do
        [[ " $* " == *" $package "* ]] || { echo "missing $package"; exit 91; }
      done
      echo install
      case "$scenario" in
        missing-binary|still-missing|reinstall-failed) return 0 ;;
        install-failed) return 1 ;;
        *) touch "$HOME/firefox-esr"; chmod 755 "$HOME/firefox-esr" ;;
      esac ;;
    *) exit 92 ;;
  esac
}
`
	const prepare = "configure\n正在准备登录所需的 Firefox ESR…\nrefresh\n"
	const incomplete = "Firefox ESR 或登录所需的组件仍不完整，请重试修复。\n"
	for _, tc := range []struct {
		scenario string
		want     string
		fails    bool
	}{
		{"retry", prepare + "install\n", false},
		{"missing-binary", prepare + "install\nreinstall\n", false},
		{"still-missing", prepare + "install\nreinstall\n" + incomplete, true},
		{"reinstall-failed", prepare + "install\nreinstall\n", true},
		{"partial", prepare + "install\n" + incomplete, true},
		{"offline", prepare, true},
		{"install-failed", prepare + "install\n", true},
		{"broken", "configure\n未能完成上次中断的软件包配置，请查看操作详情后重试。\n", true},
		{"running", "请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。\n", true},
		{"starting", "请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。\n", true},
		{"stopping", "请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。\n", true},
		{"unavailable", "", true},
	} {
		t.Run(tc.scenario, func(t *testing.T) {
			script := strings.NewReplacer("/etc/claude-cage/environment", "<<<'LANG=zh_CN.UTF-8'",
				"/usr/bin/firefox-esr", `"$HOME/firefox-esr"`).Replace(FirefoxInstallScript)
			cmd := exec.CommandContext(t.Context(), "bash", "-c", fixture+"\nscenario="+tc.scenario+"\n"+script)
			cmd.Env = append(os.Environ(), "HOME="+t.TempDir())
			output, err := cmd.CombinedOutput()
			if (err != nil) != tc.fails || string(output) != tc.want {
				t.Fatalf("maintenance result: %v, output %q, want %q", err, output, tc.want)
			}
		})
	}
}

func TestFirefoxStatusChecksAuthorizationDependencies(t *testing.T) {
	const fixture = `
set -euo pipefail
test() {
  case "$2" in
    /usr/local/bin/cage-firefox-return) [[ "$scenario" != stale ]] ;;
    /usr/local/bin/cage-firefox-*) return 0 ;;
    /usr/bin/firefox-esr) [[ "$scenario" != missing && "$scenario" != removed && "$scenario" != missing-binary ]] ;;
    *) exit 93 ;;
  esac
}
dpkg-query() {
  [[ "$1" == -W && "$2" == '-f=${db:Status-Status}\n' ]] || return 94
  shift 2
  for package in "$@"; do
    case "$scenario/$package" in
      missing/firefox-esr) return 1 ;;
      removed/firefox-esr) echo config-files ;;
      partial/firefox-esr) echo unpacked ;;
      dependency/socat) return 1 ;;
      *) echo installed ;;
    esac
  done
}
systemctl() { echo inactive; }
`
	for scenario, want := range map[string]string{
		"ready": "installed\ninactive\n", "missing": "missing\ninactive\n",
		"removed": "missing\ninactive\n", "missing-binary": "repair\ninactive\n",
		"partial": "repair\ninactive\n", "dependency": "repair\ninactive\n", "stale": "",
	} {
		t.Run(scenario, func(t *testing.T) {
			cmd := exec.CommandContext(t.Context(), "bash", "-c", fixture+"\nscenario="+scenario+"\n"+FirefoxStatusScript)
			output, err := cmd.CombinedOutput()
			if (err != nil) != (want == "") || string(output) != want {
				t.Fatalf("state: %v, output %q, want %q", err, output, want)
			}
		})
	}
}

func TestFirefoxAndChatGPTShareGuestPackageLock(t *testing.T) {
	if _, err := exec.LookPath("flock"); err != nil {
		t.Skip("flock unavailable")
	}
	// Simulate a maintenance process still running after its SSH link closed.
	// No second job should reach a service, package or provisioning command.
	const fixture = `
set -eu
mkdir -p "$HOME/.config/claude-cage"
exec 7>"$HOME/.config/claude-cage/chatgpt-install.lock"
flock -n 7
systemctl() { exit 97; }
sudo() { exit 98; }
dpkg() { exit 99; }
`
	for name, script := range map[string]string{
		"firefox": FirefoxInstallScript,
		"install": ChatGPTDesktopInstallScript(),
		"update":  ChatGPTDesktopUpdateScript(),
		"remove":  ChatGPTDesktopRemoveScript(),
	} {
		t.Run(name, func(t *testing.T) {
			cmd := exec.CommandContext(t.Context(), "bash", "-s")
			cmd.Env = append(os.Environ(), "HOME="+t.TempDir())
			cmd.Stdin = strings.NewReader(fixture + script)
			output, err := cmd.CombinedOutput()
			if err == nil || string(output) != "ChatGPT 或 Firefox 正在维护，请等待当前操作完成。\n" {
				t.Fatalf("second maintenance operation: %v, output %q", err, output)
			}
		})
	}
}
