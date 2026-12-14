package cage

import (
	_ "embed"
	"fmt"
)

//go:embed claude-desktop-install.sh
var claudeDesktopInstall string

//go:embed claude-desktop-open.sh
var claudeDesktopOpen string

//go:embed desktop-session.sh
var desktopSession string

//go:embed desktop-start.sh
var desktopStart string

//go:embed guest-open.sh
var guestOpen string

//go:embed browser-login.mjs
var browserLogin string

func guestOpenScript() string {
	return browserScienceScript() + "sudo tee /usr/local/lib/browser-login.mjs >/dev/null <<'CAGE_BROWSER_LOGIN'\n" + browserLogin + "\nCAGE_BROWSER_LOGIN\n" +
		"sudo tee /usr/local/bin/cage-open >/dev/null <<'CAGE_OPEN_URL'\n" + guestOpen + "\nCAGE_OPEN_URL\n" + `sudo tee /usr/local/bin/cage-chatgpt-web >/dev/null <<'CAGE_CHATGPT_WEB'
#!/bin/sh
exec /usr/local/bin/cage-open --chatgpt-web "$@"
CAGE_CHATGPT_WEB
sudo chmod 0755 /usr/local/bin/cage-open /usr/local/bin/cage-chatgpt-web
sudo ln -sf /usr/local/bin/cage-open /usr/local/bin/xdg-open
`
}

func ClaudeDesktopInstallScript() string {
	return ToolInstallPrelude() + claudeDesktopInstall + "\n" + ClaudeDesktopProvisionScript()
}

// Provisioning is independent of the browser and never restarts it. Desktop
// services are deliberately not enabled at boot: the user opens the app.
func ClaudeDesktopProvisionScript() string {
	return linuxDesktopSupportScript() +
		"sudo tee /usr/local/bin/cage-claude-open >/dev/null <<'CAGE_CLAUDE_OPEN'\n" + claudeDesktopOpen + "\nCAGE_CLAUDE_OPEN\n" +
		"sudo chmod 0755 /usr/local/bin/cage-claude-open\n" + `
printf 'cage-browser ALL=(cage) NOPASSWD: /usr/local/bin/cage-claude-open *\n' | sudo tee /etc/sudoers.d/cage-claude-desktop >/dev/null
sudo chmod 0440 /etc/sudoers.d/cage-claude-desktop
` + linuxDesktopUnitScript("claude", "Claude Desktop")
}

func linuxDesktopSupportScript() string {
	return "set -euo pipefail\n" + clientRuntimeScript() + sharedClipboardScript() + nativeInputScript() + fileInputScript() + displayGovernorScript() +
		"sudo install -d -m 0755 /etc/claude-cage\n" +
		"sudo tee /usr/local/bin/cage-desktop-session.new >/dev/null <<'CAGE_DESKTOP_SESSION'\n" + desktopSession + "\nCAGE_DESKTOP_SESSION\n" +
		"sudo tee /usr/local/bin/cage-desktop-start.new >/dev/null <<'CAGE_DESKTOP_START'\n" + desktopStart + "\nCAGE_DESKTOP_START\n" +
		"sudo chmod 0755 /usr/local/bin/cage-desktop-session.new /usr/local/bin/cage-desktop-start.new\n" +
		"sudo mv -f /usr/local/bin/cage-desktop-session.new /usr/local/bin/cage-desktop-session\n" +
		"sudo mv -f /usr/local/bin/cage-desktop-start.new /usr/local/bin/cage-desktop-start\n" + guestOpenScript() + `
sudo python3 - <<'CAGE_DESKTOP_DOWNLOAD_CONFIG'
import json, os
from pathlib import Path
source = Path('/etc/claude-cage/browser-control.json')
if source.exists():
    with source.open() as config:
        workspace = json.load(config)['workspace']
    destination = Path('/etc/claude-cage/desktop-downloads.json')
    destination.write_text(json.dumps({'workspace': workspace}))
    os.chmod(destination, 0o644)
CAGE_DESKTOP_DOWNLOAD_CONFIG
sudo tee /etc/claude-cage/desktop-openbox.xml >/dev/null <<'CAGE_CLAUDE_WINDOWS'
<?xml version="1.0" encoding="UTF-8"?>
<openbox_config xmlns="http://openbox.org/3.4/rc">
<focus><focusNew>yes</focusNew><followMouse>no</followMouse></focus>
<desktops><number>1</number></desktops>
<applications><application type="normal"><decor>no</decor><maximized>yes</maximized></application></applications>
</openbox_config>
CAGE_CLAUDE_WINDOWS
`
}

func linuxDesktopUnitScript(app, title string) string {
	return fmt.Sprintf(`sudo tee /etc/systemd/system/cage-%s-desktop.service >/dev/null <<'CAGE_CLAUDE_UNIT'
[Unit]
Description=%s in Cage
[Service]
Type=notify
NotifyAccess=all
User=cage
WorkingDirectory=/home/cage
Environment=HOME=/home/cage
EnvironmentFile=/etc/claude-cage/environment
RuntimeDirectory=cage-desktop
RuntimeDirectoryMode=0700
ExecStart=/usr/local/bin/cage-log-run /usr/local/bin/cage-desktop-session %s
LogNamespace=cage
KillMode=control-group
TimeoutStartSec=45
TimeoutStopSec=20
CAGE_CLAUDE_UNIT
sudo systemctl daemon-reload
`, app, title, app)
}
