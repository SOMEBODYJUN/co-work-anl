package cage

import _ "embed"

//go:embed firefox-session.sh
var firefoxSession string

//go:embed firefox-control.sh
var firefoxControl string

//go:embed firefox-downloads.py
var firefoxDownloadPicker string

//go:embed firefox-info.html
var firefoxInfo string

func firefoxComponents() string {
	return firefoxPolicyScript + `
if grep -qx 'ID=debian' /etc/os-release && grep -qx 'VERSION_ID="13"' /etc/os-release; then
  if ! id cage-firefox >/dev/null 2>&1; then
    sudo useradd --system --user-group --home-dir /var/lib/cage-firefox --shell /usr/sbin/nologin cage-firefox
  fi
  sudo install -d -m 0755 /usr/local/share/applications /usr/local/share/cage-firefox
  sudo install -m 0644 -T /dev/stdin /usr/local/share/cage-firefox/info.html <<'CAGE_FIREFOX_INFO'
` + firefoxInfo + `CAGE_FIREFOX_INFO
  sudo install -m 0644 -T /dev/stdin /usr/local/share/cage-firefox/downloads.py <<'CAGE_FIREFOX_DOWNLOADS'
` + firefoxDownloadPicker + `CAGE_FIREFOX_DOWNLOADS
  sudo tee /usr/local/bin/cage-firefox-session >/dev/null <<'CAGE_FIREFOX_SESSION'
` + firefoxSession + `CAGE_FIREFOX_SESSION
  sudo tee /usr/local/bin/cage-firefox-control >/dev/null <<'CAGE_FIREFOX_CONTROL'
` + firefoxControl + `CAGE_FIREFOX_CONTROL
  sudo chmod 0755 /usr/local/bin/cage-firefox-session /usr/local/bin/cage-firefox-control
  sudo tee /etc/systemd/system/cage-firefox.service >/dev/null <<'CAGE_FIREFOX_UNIT'
[Unit]
Description=Independent Firefox ESR browser
ConditionPathIsExecutable=/usr/bin/firefox-esr
Requires=cage-firefox-return.socket
After=cage-firefox-return.socket
StartLimitIntervalSec=60
StartLimitBurst=3
[Service]
Type=notify
NotifyAccess=all
User=cage-firefox
Group=cage-firefox
StateDirectory=cage-firefox
StateDirectoryMode=0700
RuntimeDirectory=cage-firefox
RuntimeDirectoryMode=0700
Slice=cage-browser.slice
# Firefox belongs to the browser resource budget; a runaway renderer must
# remain cheaper to reclaim than the terminal/control plane.
OOMScoreAdjust=250
OOMPolicy=continue
KillMode=mixed
EnvironmentFile=/etc/claude-cage/environment
UnsetEnvironment=BROWSER PULSE_SERVER
Environment=HOME=/var/lib/cage-firefox
Environment=XDG_RUNTIME_DIR=/run/cage-firefox
ExecStart=/usr/local/bin/cage-firefox-session
ExecStop=/usr/local/bin/cage-firefox-control stop
Restart=on-failure
RestartSec=2s
TimeoutStartSec=35
TimeoutStopSec=15
ProtectHome=yes
CAGE_FIREFOX_UNIT
  cage_install_firefox_policy
  sudo tee /etc/systemd/system/cage-firefox-return.socket >/dev/null <<'CAGE_FIREFOX_SOCKET'
[Socket]
ListenStream=/run/cage-firefox-return.sock
SocketMode=0600
SocketUser=cage-firefox
Accept=yes
MaxConnections=4
CAGE_FIREFOX_SOCKET
  sudo tee /etc/systemd/system/cage-firefox-return@.service >/dev/null <<'CAGE_FIREFOX_CALLBACK'
[Service]
User=cage
ExecStart=/usr/local/bin/cage-firefox-control return
StandardInput=socket
StandardOutput=null
StandardError=null
RuntimeMaxSec=20
CAGE_FIREFOX_CALLBACK
  sudo tee /usr/local/share/applications/cage-firefox-codex.desktop >/dev/null <<'CAGE_FIREFOX_DESKTOP'
[Desktop Entry]
Type=Application
Name=Return to ChatGPT in Super Cage
NoDisplay=true
Exec=/usr/local/bin/cage-firefox-return %u
MimeType=x-scheme-handler/codex;
CAGE_FIREFOX_DESKTOP
  sudo tee /usr/local/bin/cage-firefox-return >/dev/null <<'CAGE_FIREFOX_RETURN'
#!/bin/sh
set -eu
test "$#" -eq 1
printf '%s\n' "$1" | /usr/bin/socat -t 15 STDIO UNIX-CONNECT:/run/cage-firefox-return.sock
CAGE_FIREFOX_RETURN
  sudo chmod 0755 /usr/local/bin/cage-firefox-return
  sudo tee /etc/sudoers.d/cage-firefox >/dev/null <<'CAGE_FIREFOX_SUDOERS'
cage ALL=(cage-firefox) NOPASSWD: /usr/local/bin/cage-firefox-control password, /usr/local/bin/cage-firefox-control stream, /usr/local/bin/cage-firefox-control open, /usr/local/bin/cage-firefox-control info, /usr/local/bin/cage-firefox-control download
CAGE_FIREFOX_SUDOERS
  sudo chmod 0440 /etc/sudoers.d/cage-firefox
  sudo systemctl daemon-reload
fi
`
}

// Firefox's UI DoH switch is user-editable. Install a machine policy next to
// the actual ESR binary so TRR cannot be enabled by a profile preference or a
// browser update. DNS remains owned by Cage's resolver/gate.
const firefoxPolicyScript = `
cage_install_firefox_policy() {
  test -x /usr/bin/firefox-esr || return 0
  local cage_firefox_root
  cage_firefox_root=$(dirname "$(readlink -f /usr/bin/firefox-esr)")
  sudo install -d -m 0755 "$cage_firefox_root/distribution"
  sudo tee "$cage_firefox_root/distribution/policies.json" >/dev/null <<'CAGE_FIREFOX_POLICY'
{"policies":{"DNSOverHTTPS":{"Enabled":false,"Locked":true},"Preferences":{"network.trr.mode":{"Value":5,"Status":"locked"},"network.trr.uri":{"Value":"","Status":"locked"},"network.trr.bootstrapAddress":{"Value":"","Status":"locked"}}}}
CAGE_FIREFOX_POLICY
  sudo chmod 0644 "$cage_firefox_root/distribution/policies.json"
}
`

// The standalone browser can be installed before ChatGPT. Check the same
// package set we install, including helpers needed for the first OAuth tab.
const firefoxPackages = "firefox-esr dbus-x11 xdg-utils libglib2.0-bin x11-utils xauth socat " +
	"tigervnc-standalone-server tigervnc-tools openbox wmctrl libgl1-mesa-dri libegl1 libegl-mesa0 libglx-mesa0"

// A package can be unpacked but unconfigured, or still registered as
// installed after its executable disappeared. Require both checks everywhere.
const firefoxPackageCheck = `
cage_firefox_executable() {
  test -f /usr/bin/firefox-esr && test -x /usr/bin/firefox-esr
}
cage_firefox_ready() {
  local states state
  cage_firefox_executable || return 1
  states=$(dpkg-query -W -f='${db:Status-Status}\n' ` + firefoxPackages + ` 2>/dev/null) || return 1
  while IFS= read -r state; do
    [[ "$state" == installed ]] || return 1
  done <<<"$states"
}
`

const FirefoxStatusScript = firefoxPackageCheck + `
for helper in /usr/local/bin/cage-firefox-{session,control,return}; do
  test -x "$helper" || exit 1
done
if cage_firefox_ready; then
  echo installed
elif cage_firefox_executable; then
  echo repair
else
  state=$(dpkg-query -W -f='${db:Status-Status}\n' firefox-esr 2>/dev/null) || state=
  case "$state" in
    ''|not-installed|config-files) echo missing ;;
    *) echo repair ;;
  esac
fi
systemctl show -p ActiveState --value cage-firefox.service
`

// Both entry points recover interrupted package configuration under the
// same lock. ChatGPT can leave a healthy, running Firefox session alone.
const prepareDesktopPackages = firefoxPackageCheck + `
cage_prepare_desktop_packages() (
  install_firefox=no
  if [[ "$1" == firefox ]] || ! cage_firefox_ready; then
    firefox_state=$(systemctl show -p ActiveState --value cage-firefox.service) || exit 1
    case "$firefox_state" in
      inactive|failed) install_firefox=yes ;;
      *) printf '%s\n' '请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。' >&2; exit 1 ;;
    esac
  fi
  if ! sudo env DEBIAN_FRONTEND=noninteractive dpkg --configure -a </dev/null; then
    echo '未能完成上次中断的软件包配置，请查看操作详情后重试。' >&2
    exit 1
  fi
  if [[ "$install_firefox" == no ]]; then exit 0; fi
  printf '%s\n' '正在准备登录所需的 Firefox ESR…'
  firefox_translation=()
  case "$(sed -n 's/^LANG=//p' /etc/claude-cage/environment)" in
    zh_CN.UTF-8) firefox_translation=(firefox-esr-l10n-zh-cn) ;;
    zh_TW.UTF-8) firefox_translation=(firefox-esr-l10n-zh-tw) ;;
    ja_JP.UTF-8) firefox_translation=(firefox-esr-l10n-ja) ;;
    de_DE.UTF-8) firefox_translation=(firefox-esr-l10n-de) ;;
    fr_FR.UTF-8) firefox_translation=(firefox-esr-l10n-fr) ;;
  esac
  cage_firefox_install() {
    sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove "$@" </dev/null
  }
  sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o APT::Update::Error-Mode=any update </dev/null
  cage_firefox_install ` + firefoxPackages + ` "${firefox_translation[@]}"
  # APT can report success without unpacking an already current package.
  # Reinstall only Firefox, never the entire desktop dependency set.
  if ! cage_firefox_executable; then
    cage_firefox_install --reinstall firefox-esr
  fi
  if ! cage_firefox_ready; then
    echo 'Firefox ESR 或登录所需的组件仍不完整，请重试修复。' >&2
    exit 1
  fi
)
`

const FirefoxInstallScript = desktopPackageLock + prepareDesktopPackages + firefoxPolicyScript + "cage_prepare_desktop_packages firefox\ncage_install_firefox_policy\n"
