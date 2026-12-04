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

// OpenAI's Debian repository key, shipped in the official package's postinst.
// Fingerprint: 3BFA0E4AE8B8CC16A2D9BA684A3B4A566C4660E4.
// A signing-key rotation requires shipping the reviewed replacement here.
//
//go:embed chatgpt-repository-key.asc
var chatgptRepositoryKey string

func ChatGPTDesktopInstallScript() string {
	return chatgptDesktopPackageScript("install")
}

func ChatGPTDesktopUpdateScript() string {
	return chatgptDesktopPackageScript("update")
}

func chatgptDesktopPackageScript(action string) string {
	return "set -euo pipefail\n" + ToolInstallPrelude() + chatgptDesktopInstall +
		"\ncage_install_chatgpt " + action + " <<'CAGE_CHATGPT_REPOSITORY_KEY'\n" +
		chatgptRepositoryKey + "CAGE_CHATGPT_REPOSITORY_KEY\n" + ChatGPTDesktopProvisionScript()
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
