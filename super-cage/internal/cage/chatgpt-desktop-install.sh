#!/usr/bin/env bash
set -euo pipefail
mkdir -p "$HOME/.config/claude-cage"
exec 9>"$HOME/.config/claude-cage/chatgpt-install.lock"
flock -n 9 || { echo 'ChatGPT installation is already running.' >&2; exit 1; }
if systemctl is-active --quiet cage-chatgpt-desktop.service; then
  echo '请先保存工作并关闭 ChatGPT，再更新或修复安装。' >&2
  exit 1
fi
case "$(dpkg --print-architecture)" in amd64|arm64) ;; *) echo '不支持当前客机架构。' >&2; exit 1;; esac
printf '正在准备安装依赖…\n'
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get -o DPkg::Lock::Timeout=60 update </dev/null
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends ca-certificates curl dbus-x11 xauth x11-utils x11-xserver-utils tigervnc-standalone-server tigervnc-tools openbox gnome-keyring gcr bubblewrap socat openssh-client libglib2.0-bin ibus ibus-gtk3 gir1.2-ibus-1.0 gir1.2-gtk-3.0 python3-gi python3-pil python3-xlib xsettingsd </dev/null
temporary=$(mktemp -d)
trap 'rm -rf "$temporary"' EXIT
architecture=$(dpkg --print-architecture)
package_url="https://persistent.oaistatic.com/codex-app-prod/linux/deb/latest/chatgpt_${architecture}.deb"
printf '正在从 OpenAI 官方源下载 ChatGPT Linux…\n'
cage_curl_download "$temporary/chatgpt.deb" --proto '=https' --proto-redir '=https' --tlsv1.2 --fail --location --connect-timeout 15 "$package_url" -o "$temporary/chatgpt.deb"
test "$(dpkg-deb -f "$temporary/chatgpt.deb" Package)" = chatgpt
test "$(dpkg-deb -f "$temporary/chatgpt.deb" Architecture)" = "$architecture"
test "$(dpkg-deb -f "$temporary/chatgpt.deb" Maintainer)" = 'OpenAI <support@openai.com>'
sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get -o DPkg::Lock::Timeout=60 install -y --no-install-recommends "$temporary/chatgpt.deb" </dev/null
test "$(dpkg-query -W -f='${Status}' chatgpt)" = 'install ok installed'
printf 'ChatGPT Linux 已安装。\n'
