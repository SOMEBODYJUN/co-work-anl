package cage

import _ "embed"

// The Linux ChatGPT application is the official OpenAI desktop package. It
// contains the Codex workspace and uses an isolated display, browser,
// file portal, keyring and input bridge.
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

// A package can be installed even if the workbench was interrupted before it
// registered the systemd unit. Skip only a unit confirmed missing and inactive.
const chatgptDesktopStopFunction = `
cage_stop_chatgpt_desktop() {
  local unit=cage-chatgpt-desktop.service message states status=0
  message=$(sudo systemctl stop "$unit" </dev/null 2>&1) || status=$?
  if [ "$status" -eq 0 ]; then return 0; fi
  states=$(systemctl show --property=LoadState --property=ActiveState "$unit" 2>/dev/null) || true
  if grep -qx 'LoadState=not-found' <<<"$states" && grep -qx 'ActiveState=inactive' <<<"$states"; then
    return 0
  fi
  printf '%s\n' "$message" >&2
  return "$status"
}
`

func ChatGPTDesktopStopScript() string {
	return chatgptDesktopStopFunction + "cage_stop_chatgpt_desktop\n"
}

// A maintenance job can outlive its SSH connection. Keep the existing guest
// lock through Firefox preparation, ChatGPT installation and provisioning.
const desktopPackageLock = `set -euo pipefail
mkdir -p "$HOME/.config/claude-cage"
exec 9>"$HOME/.config/claude-cage/chatgpt-install.lock"
flock -n 9 || { echo 'ChatGPT 或 Firefox 正在维护，请等待当前操作完成。' >&2; exit 1; }
`

func ChatGPTDesktopRemoveScript() string {
	return desktopPackageLock + ChatGPTDesktopStopScript() + `
sudo env DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=30 remove -y --no-download chatgpt </dev/null
sudo rm -f /etc/sudoers.d/cage-chatgpt-desktop /usr/local/share/applications/cage-codex-login.desktop /etc/apt/sources.list.d/cage-chatgpt.list /usr/share/keyrings/cage-chatgpt-archive-keyring.asc
`
}

func chatgptDesktopPackageScript(action string) string {
	return desktopPackageLock + ToolInstallPrelude() + prepareDesktopPackages + chatgptDesktopStopFunction + chatgptDesktopInstall +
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
Name=ChatGPT in Codex Cage
NoDisplay=true
Exec=/usr/local/bin/cage-open %u
MimeType=x-scheme-handler/codex;
CAGE_CODEX_LOGIN
sudo -H -u cage-browser xdg-mime default cage-codex-login.desktop x-scheme-handler/codex
` + linuxDesktopUnitScript("chatgpt", "ChatGPT and Codex Desktop")
}
