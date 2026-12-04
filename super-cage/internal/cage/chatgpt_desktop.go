package cage

import _ "embed"

// The Linux ChatGPT application is the official OpenAI desktop package. It
// contains the Codex workspace and uses the same isolated display, browser,
// file portal, keyring and input bridge as the Claude Desktop integration.
//
//go:embed chatgpt-desktop-install.sh
var chatgptDesktopInstall string

//go:embed chatgpt-desktop-open.sh
var chatgptDesktopOpen string

func ChatGPTDesktopInstallScript() string {
	return ToolInstallPrelude() + chatgptDesktopInstall + "\n" + ChatGPTDesktopProvisionScript()
}

func ChatGPTDesktopUpdateScript() string {
	return `set -eu
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o DPkg::Lock::Timeout=60 -o APT::Update::Error-Mode=any update </dev/null
sudo systemctl stop cage-chatgpt-desktop.service
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="$CAGE_APT_CONFIG" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends --only-upgrade chatgpt </dev/null
` + ChatGPTDesktopProvisionScript()
}

func ChatGPTDesktopProvisionScript() string {
	return linuxDesktopSupportScript() +
		"sudo tee /usr/local/bin/cage-chatgpt-open >/dev/null <<'CAGE_CHATGPT_OPEN'\n" + chatgptDesktopOpen + "\nCAGE_CHATGPT_OPEN\n" + `
sudo chmod 0755 /usr/local/bin/cage-chatgpt-open
printf '%s\n' 'cage-browser ALL=(cage) NOPASSWD: /usr/local/bin/cage-chatgpt-open ""' | sudo tee /etc/sudoers.d/cage-chatgpt-desktop >/dev/null
sudo chmod 0440 /etc/sudoers.d/cage-chatgpt-desktop
sudo install -d -m 0755 /usr/local/share/applications
sudo tee /usr/local/share/applications/cage-codex-login.desktop >/dev/null <<'CAGE_CODEX_LOGIN'
[Desktop Entry]
Type=Application
Name=ChatGPT in Super Cage
NoDisplay=true
Exec=/usr/local/bin/cage-open %u
MimeType=x-scheme-handler/codex;
CAGE_CODEX_LOGIN
sudo -H -u cage-browser xdg-mime default cage-codex-login.desktop x-scheme-handler/codex
` + linuxDesktopUnitScript("chatgpt", "ChatGPT and Codex Desktop")
}
