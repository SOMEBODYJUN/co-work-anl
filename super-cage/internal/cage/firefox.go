package cage

import _ "embed"

//go:embed firefox-session.sh
var firefoxSession string

//go:embed firefox-control.sh
var firefoxControl string

func firefoxComponents() string {
	return `
if grep -qx 'ID=debian' /etc/os-release && grep -qx 'VERSION_ID="13"' /etc/os-release; then
  if ! id cage-firefox >/dev/null 2>&1; then
    sudo useradd --system --user-group --home-dir /var/lib/cage-firefox --shell /usr/sbin/nologin cage-firefox
  fi
  sudo install -d -m 0755 /usr/local/share/applications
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
[Service]
Type=notify
NotifyAccess=all
User=cage-firefox
Group=cage-firefox
StateDirectory=cage-firefox
StateDirectoryMode=0700
RuntimeDirectory=cage-firefox
RuntimeDirectoryMode=0700
EnvironmentFile=/etc/claude-cage/environment
UnsetEnvironment=BROWSER PULSE_SERVER CAGE_LANGUAGE
Environment=HOME=/var/lib/cage-firefox
Environment=XDG_RUNTIME_DIR=/run/cage-firefox
ExecStart=/usr/local/bin/cage-firefox-session
ExecStop=/usr/local/bin/cage-firefox-control stop
TimeoutStartSec=35
TimeoutStopSec=15
ProtectHome=yes
CAGE_FIREFOX_UNIT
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
cage ALL=(cage-firefox) NOPASSWD: /usr/local/bin/cage-firefox-control password, /usr/local/bin/cage-firefox-control stream, /usr/local/bin/cage-firefox-control open
CAGE_FIREFOX_SUDOERS
  sudo chmod 0440 /etc/sudoers.d/cage-firefox
  sudo systemctl daemon-reload
fi
`
}

// The standalone browser can be installed before ChatGPT. Check the same
// package set we install, including helpers needed for the first OAuth tab.
const firefoxPackages = "firefox-esr dbus-x11 xdg-utils libglib2.0-bin x11-utils xauth socat " +
	"tigervnc-standalone-server tigervnc-tools openbox wmctrl libgl1-mesa-dri libegl1 libegl-mesa0 libglx-mesa0"

const FirefoxStatusScript = `
for helper in /usr/local/bin/cage-firefox-{session,control,return}; do
  test -x "$helper" || exit 1
done
if test -x /usr/bin/firefox-esr; then
  # An interrupted apt job can leave the executable unpacked but unusable.
  if states=$(dpkg-query -W -f='${db:Status-Status}\n' ` + firefoxPackages + ` 2>/dev/null) &&
     ! grep -vxq installed <<<"$states"; then
    echo installed
  else
    echo repair
  fi
else
  echo missing
fi
systemctl show -p ActiveState --value cage-firefox.service
`

const FirefoxInstallScript = `
# Keep the Debian package manager and its signature verification in charge.
# Install only the guest's selected translation. Firefox owns its profile.
firefox_state=$(systemctl show -p ActiveState --value cage-firefox.service) || exit 1
case "$firefox_state" in
  inactive|failed) ;;
  *) printf '%s\n' '请先关闭独立 Firefox，再安装或修复，已有的浏览资料会保留。' >&2; exit 1 ;;
esac
firefox_translation=()
case "$(sed -n 's/^LANG=//p' /etc/claude-cage/environment)" in
  zh_CN.UTF-8) firefox_translation=(firefox-esr-l10n-zh-cn) ;;
  zh_TW.UTF-8) firefox_translation=(firefox-esr-l10n-zh-tw) ;;
  ja_JP.UTF-8) firefox_translation=(firefox-esr-l10n-ja) ;;
  de_DE.UTF-8) firefox_translation=(firefox-esr-l10n-de) ;;
  fr_FR.UTF-8) firefox_translation=(firefox-esr-l10n-fr) ;;
esac
sudo env DEBIAN_FRONTEND=noninteractive dpkg --configure -a </dev/null
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o APT::Update::Error-Mode=any update </dev/null
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove \
  ` + firefoxPackages + ` "${firefox_translation[@]}" </dev/null
`

// New or repaired ChatGPT installs also prepare the browser used by its
// authorization handoff. Leave an already installed Firefox session alone.
const EnsureFirefoxPackagesScript = `if ! states=$(dpkg-query -W -f='${db:Status-Status}\n' ` + firefoxPackages + ` 2>/dev/null) ||
   grep -vxq installed <<<"$states"; then
  printf '%s\n' '正在准备登录所需的 Firefox ESR…'
` + FirefoxInstallScript + `
fi
`
