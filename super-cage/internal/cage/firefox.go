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
Environment=HOME=/var/lib/cage-firefox
Environment=XDG_RUNTIME_DIR=/run/cage-firefox
ExecStart=/usr/bin/dbus-run-session -- /usr/local/bin/cage-firefox-session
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

const FirefoxInstallScript = `
# Keep the Debian package manager and its signature verification in charge.
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o APT::Update::Error-Mode=any update </dev/null
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --no-remove firefox-esr dbus-x11 x11-utils xauth socat libgl1-mesa-dri libegl-mesa0 libglx-mesa0 </dev/null
`
