#!/usr/bin/env bash
# Runs after ToolInstallPrelude, with the reviewed OpenAI repository key on stdin.
cage_install_chatgpt() (
  set -euo pipefail
  action="$1"
  cage_desktop_idle() {
    local state
    state=$(systemctl is-active "$1" 2>/dev/null) || true
    case "$state" in inactive|failed|unknown) return 0 ;; *) return 1 ;; esac
  }
  cage_chatgpt_executable() {
    test -f /usr/bin/chatgpt && test -x /usr/bin/chatgpt
  }
  if ! cage_desktop_idle cage-claude-desktop.service; then
    echo '旧版桌面会话仍在运行。请先保存工作并停止环境，重启后更新环境组件，再安装或更新 ChatGPT。' >&2
    exit 1
  fi
  if [ "$action" = install ] && ! cage_desktop_idle cage-chatgpt-desktop.service; then
    echo '请先保存工作并关闭 ChatGPT，再修复安装。' >&2
    exit 1
  fi
  architecture=$(dpkg --print-architecture)
  case "$architecture" in amd64|arm64) ;; *) echo '不支持当前客机架构。' >&2; exit 1;; esac
  cage_prepare_desktop_packages chatgpt
  installed="$(dpkg-query -W -f='${Status}\t${Version}' chatgpt 2>/dev/null || true)"
  current=''
  if [[ "$installed" == 'install ok installed'$'\t'* ]]; then current="${installed#*$'\t'}"; fi
  if [ "$action" = update ] && [ -z "$current" ]; then
    echo '请先安装 ChatGPT，再更新应用。' >&2
    exit 1
  fi

  temporary=$(mktemp -d)
  trap 'rm -rf -- "$temporary"' EXIT
  repository=https://persistent.oaistatic.com/codex-app-prod/linux/deb
  repository_keyring=/usr/share/keyrings/cage-chatgpt-archive-keyring.asc
  repository_list=/etc/apt/sources.list.d/cage-chatgpt.list
  mkdir "$temporary/lists" "$temporary/apt.conf.d"
  cat >"$temporary/openai.asc"
  printf 'deb [arch=%s signed-by=%s] %s stable main\n' "$architecture" "$temporary/openai.asc" "$repository" >"$temporary/openai.list"
  # Use only fresh indexes from this source. Keep the one-job proxy settings.
  cat "${CAGE_APT_CONFIG:-/dev/null}" >"$temporary/apt.conf"
  : >"$temporary/empty.conf"
  printf 'Dir::Etc::parts "%s";\nDir::Etc::main "%s";\nAcquire::IndexTargets::deb::Packages::CompressionTypes "uncompressed";\n' \
    "$temporary/apt.conf.d" "$temporary/empty.conf" >>"$temporary/apt.conf"
  apt_options=(
    -o Dir::Etc::sourcelist="$temporary/openai.list" -o Dir::Etc::sourceparts=-
    -o Dir::State::lists="$temporary/lists" -o Dir::State::status=/dev/null
    -o Dir::Cache::pkgcache= -o Dir::Cache::srcpkgcache= -o Acquire::Languages=none
    -o Acquire::AllowInsecureRepositories=false -o Acquire::AllowDowngradeToInsecureRepositories=false
  )
  cage_chatgpt_source() {
    TMPDIR="$temporary" APT_CONFIG="$temporary/apt.conf" apt-get "${apt_options[@]}" "$@" </dev/null
  }
  printf '正在验证 OpenAI 软件源签名…\n'
  cage_chatgpt_source -o APT::Update::Error-Mode=any update
  # APT prints just one digest, preferring SHA-512 when both are present.
  # Request the download verifier's hash only for this local index query.
  candidate="$(cage_chatgpt_source -o Acquire::ForceHash=SHA256 --print-uris download "chatgpt:$architecture")"
  read -r url filename size digest extra <<<"$candidate"
  if ! [[ "$candidate" != *$'\n'* && -z "$extra" && "$size" =~ ^[1-9][0-9]*$ &&
    "$digest" =~ ^SHA256:[[:xdigit:]]{64}$ &&
    "$filename" =~ ^chatgpt_([0-9][0-9A-Za-z.+~:-]*)_"$architecture"\.deb$ ]]; then
    echo 'OpenAI 软件源没有提供当前架构的有效 ChatGPT 包及其 SHA-256，已停止安装。' >&2
    exit 1
  fi
  version="${BASH_REMATCH[1]}"
  # APT escapes these version characters in the URI but keeps them in the
  # filename. Only normalize those two, then compare the full official path.
  url="${url//%2[bB]/+}"
  url="${url//%7[eE]/\~}"
  if [ "$url" != "'$repository/pool/main/c/chatgpt/$filename'" ]; then
    echo 'ChatGPT 软件包地址不在预期的 OpenAI 官方目录，已停止安装。' >&2
    exit 1
  fi
  # Keep the signed source for later repairs and updates. The maintenance
  # channel remains the only path used by Cage to reach it, and the key is
  # replaced only after the signed index and package path have been checked.
  sudo install -d -m 0755 /usr/share/keyrings /etc/apt/sources.list.d
  # A truncated .list can prevent APT from starting even on a later repair.
  # Finish both writes before making either file visible to APT.
  printf 'deb [arch=%s signed-by=%s] %s stable main\n' "$architecture" "$repository_keyring" "$repository" >"$temporary/cage-chatgpt.list"
  (
    key_stage=$(sudo mktemp "$repository_keyring.XXXXXX")
    list_stage=''
    trap 'sudo rm -f "$key_stage" ${list_stage:+"$list_stage"}' EXIT
    list_stage=$(sudo mktemp "$repository_list.XXXXXX")
    sudo install -m 0644 "$temporary/openai.asc" "$key_stage"
    sudo install -m 0644 "$temporary/cage-chatgpt.list" "$list_stage"
    sudo mv -f "$key_stage" "$repository_keyring"
    sudo mv -f "$list_stage" "$repository_list"
    trap - EXIT
  )
  version_comparison=gt
  if [ "$action" = update ]; then version_comparison=ge; fi
  if [ -n "$current" ] && dpkg --compare-versions "$current" "$version_comparison" "$version"; then
    if cage_chatgpt_executable; then
      printf '已安装 ChatGPT %s，无需更新。\n' "$current"
      exit 0
    fi
    if [ "$current" != "$version" ]; then
      echo 'ChatGPT 启动程序缺失，软件源版本较旧，无法修复。请稍后重试。' >&2
      exit 1
    fi
  fi

  checksum="${digest#SHA256:}"
  cache="$HOME/.cache/cage/downloads/$checksum"
  mkdir -p "$cache"
  exec 8>"$cache/lock"
  flock -w 60 8
  archive="$cache/chatgpt.deb"
  printf '正在下载 ChatGPT %s（%s MiB）…\n' "$version" "$(( (size + 1048575) / 1048576 ))"
  cage_download_tool "$repository/pool/main/c/chatgpt/$filename" "$checksum" "$archive"
  if [ "$(dpkg-deb -f "$archive" Package)" != chatgpt ] ||
    [ "$(dpkg-deb -f "$archive" Architecture)" != "$architecture" ] ||
    [ "$(dpkg-deb -f "$archive" Version)" != "$version" ]; then
    echo 'ChatGPT 软件包与签名索引不一致，已停止安装。' >&2
    exit 1
  fi

  cage_chatgpt_apt() {
    sudo env DEBIAN_FRONTEND=noninteractive APT_CONFIG="${CAGE_APT_CONFIG:-/dev/null}" apt-get -o DPkg::Lock::Timeout=60 "$@" </dev/null
  }
  printf '正在准备安装依赖…\n'
  cage_chatgpt_apt -o APT::Update::Error-Mode=any update
  if [ "$action" = install ]; then
    cage_chatgpt_apt install -y --no-install-recommends --no-remove ca-certificates curl dbus-x11 xauth x11-utils x11-xserver-utils tigervnc-standalone-server tigervnc-tools openbox gnome-keyring gcr bubblewrap socat openssh-client libglib2.0-bin ibus ibus-gtk3 gir1.2-ibus-1.0 gir1.2-gtk-3.0 python3-gi python3-pil python3-xlib xsettingsd
  fi
  install_options=(-y --no-install-recommends --no-remove)
  if [ "$current" = "$version" ]; then install_options+=(--reinstall); fi
  # Fetch dependencies while the app is available. APT still needs to resolve
  # the local file at install time, so the final command uses the same proxy.
  cage_chatgpt_apt install "${install_options[@]}" --download-only "$archive"
  if [ "$action" = update ]; then cage_stop_chatgpt_desktop; fi
  cage_chatgpt_apt install "${install_options[@]}" "$archive"
  test "$(dpkg-query -W -f='${Status}\t${Version}' chatgpt)" = "install ok installed"$'\t'"$version"
  cage_chatgpt_executable || { echo 'ChatGPT 启动程序仍不可用，请重试修复。' >&2; exit 1; }
  rm -f -- "$archive"
  printf 'ChatGPT %s 已安装。\n' "$version"
)
