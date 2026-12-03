package cage

import _ "embed"

// The Linux ChatGPT application is the official OpenAI desktop package. It
// contains the Codex workspace and uses the same isolated display, browser,
// file portal, keyring and input bridge as the Claude Desktop integration.
//
//go:embed chatgpt-desktop-install.sh
var chatgptDesktopInstall string

//go:embed chatgpt-desktop-session.sh
var chatgptDesktopSession string

//go:embed chatgpt-desktop-open.sh
var chatgptDesktopOpen string

//go:embed chatgpt-desktop-start.sh
var chatgptDesktopStart string

func ChatGPTDesktopInstallScript() string {
	return ToolInstallPrelude() + chatgptDesktopInstall + "\n" + ChatGPTDesktopProvisionScript()
}

func ChatGPTDesktopProvisionScript() string {
	return "set -euo pipefail\n" + clientRuntimeScript() + sharedClipboardScript() + nativeInputScript() + fileInputScript() + displayGovernorScript() +
		"sudo install -d -m 0755 /etc/claude-cage\n" +
		"sudo tee /usr/local/bin/cage-chatgpt-session >/dev/null <<'CAGE_CHATGPT_SESSION'\n" + chatgptDesktopSession + "\nCAGE_CHATGPT_SESSION\n" +
		"sudo tee /usr/local/bin/cage-chatgpt-open >/dev/null <<'CAGE_CHATGPT_OPEN'\n" + chatgptDesktopOpen + "\nCAGE_CHATGPT_OPEN\n" +
		"sudo tee /usr/local/bin/cage-chatgpt-start >/dev/null <<'CAGE_CHATGPT_START'\n" + chatgptDesktopStart + "\nCAGE_CHATGPT_START\n" +
		"sudo chmod 0755 /usr/local/bin/cage-chatgpt-session /usr/local/bin/cage-chatgpt-open /usr/local/bin/cage-chatgpt-start\n" + guestOpenScript() + `
printf 'cage-browser ALL=(cage) NOPASSWD: /usr/local/bin/cage-chatgpt-open *\n' | sudo tee /etc/sudoers.d/cage-chatgpt-desktop >/dev/null
sudo chmod 0440 /etc/sudoers.d/cage-chatgpt-desktop
sudo python3 - <<'CAGE_CHATGPT_DOWNLOAD_CONFIG'
import json, os
from pathlib import Path
source = Path('/etc/claude-cage/browser-control.json')
if source.exists():
    with source.open() as config:
        workspace = json.load(config)['workspace']
    destination = Path('/etc/claude-cage/desktop-downloads.json')
    destination.write_text(json.dumps({'workspace': workspace}))
    os.chmod(destination, 0o644)
CAGE_CHATGPT_DOWNLOAD_CONFIG
sudo tee /etc/claude-cage/desktop-openbox.xml >/dev/null <<'CAGE_CHATGPT_WINDOWS'
<?xml version="1.0" encoding="UTF-8"?>
<openbox_config xmlns="http://openbox.org/3.4/rc">
<focus><focusNew>yes</focusNew><followMouse>no</followMouse></focus>
<desktops><number>1</number></desktops>
<applications><application type="normal"><decor>no</decor><maximized>yes</maximized></application></applications>
</openbox_config>
CAGE_CHATGPT_WINDOWS
sudo tee /etc/systemd/system/cage-chatgpt-desktop.service >/dev/null <<'CAGE_CHATGPT_UNIT'
[Unit]
Description=ChatGPT and Codex Desktop in Cage
[Service]
Type=notify
NotifyAccess=all
User=cage
WorkingDirectory=/home/cage
Environment=HOME=/home/cage
EnvironmentFile=/etc/claude-cage/environment
RuntimeDirectory=cage-desktop
RuntimeDirectoryMode=0700
ExecStart=/usr/local/bin/cage-chatgpt-session
LogNamespace=cage
KillMode=control-group
TimeoutStartSec=45
TimeoutStopSec=20
CAGE_CHATGPT_UNIT
sudo systemctl daemon-reload
`
}
