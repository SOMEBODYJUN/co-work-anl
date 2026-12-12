package cage

import (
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
  [[ "$1" == env && "$2" == DEBIAN_FRONTEND=noninteractive ]] || exit 90
  shift 2
  case "$*" in
    'dpkg --configure -a') echo configure; [[ "$scenario" != broken ]] ;;
    'APT_CONFIG=/test/apt.conf apt-get -o APT::Update::Error-Mode=any update') echo refresh ;;
    'APT_CONFIG=/test/apt.conf apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove '*)
      for package in firefox-esr firefox-esr-l10n-zh-cn dbus-x11 xdg-utils libglib2.0-bin x11-utils xauth socat tigervnc-standalone-server tigervnc-tools openbox wmctrl libegl1; do
        [[ " $* " == *" $package "* ]] || { echo "missing $package"; exit 91; }
      done
      echo install ;;
    *) exit 92 ;;
  esac
}
`
	for _, tc := range []struct {
		scenario string
		want     string
		fails    bool
	}{
		{"retry", "configure\nrefresh\ninstall\n", false},
		{"broken", "configure\n", true},
		{"running", "请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。\n", true},
		{"starting", "请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。\n", true},
		{"stopping", "请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。\n", true},
		{"unavailable", "", true},
	} {
		t.Run(tc.scenario, func(t *testing.T) {
			script := strings.Replace(FirefoxInstallScript, "/etc/claude-cage/environment", "<<<'LANG=zh_CN.UTF-8'", 1)
			cmd := exec.CommandContext(t.Context(), "bash", "-c", fixture+"\nscenario="+tc.scenario+"\n"+script)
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
    /usr/bin/firefox-esr) [[ "$scenario" != missing ]] ;;
    *) exit 93 ;;
  esac
}
dpkg-query() {
  [[ "$1" == -W && "$2" == '-f=${db:Status-Status}\n' ]] || return 94
  shift 2
  for package in "$@"; do
    case "$scenario/$package" in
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
