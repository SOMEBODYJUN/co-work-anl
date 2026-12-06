package workbench

import (
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"fmt"
	"net/http"
	"strconv"
	"strings"
	"time"

	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/diagnostics"
	"github.com/sylvinus/agent-vm/internal/guestos"
	"github.com/sylvinus/agent-vm/internal/usererror"
)

type chatgptDesktopState struct {
	Installed         bool    `json:"installed"`
	Version           string  `json:"version"`
	Running           bool    `json:"running"`
	Failed            bool    `json:"failed"`
	Managed           bool    `json:"managed"`
	NativeUserSession bool    `json:"native_user_session,omitempty"`
	DisplayScale      float64 `json:"display_scale,omitempty"`
	FailureReason     string  `json:"failure_reason,omitempty"`
}

const chatgptDesktopSnapshot = `python3 - <<'CAGE_DESKTOP_STATE'
import json, subprocess
from pathlib import Path
def run(*args):
    return subprocess.run(args, capture_output=True, text=True).stdout.strip()
package=run('dpkg-query','-W','-f=${Status}\n${Version}','chatgpt').splitlines()
installed=bool(package and package[0]=='install ok installed')
state=run('systemctl','is-active','cage-chatgpt-desktop.service')
result=run('systemctl','show','--property=Result','--value','cage-chatgpt-desktop.service') if state=='failed' else ''
print(json.dumps({'installed':installed,'version':package[1] if installed else '', 'running':state=='active','failed':state=='failed','managed':state=='active' and Path('/run/cage-desktop/keyring-ready').exists(),'failure_reason':'oom-kill' if result=='oom-kill' else ''}))
CAGE_DESKTOP_STATE`

func (s *Server) chatgptDesktopSupported(w http.ResponseWriter) bool {
	if s.windowsGuest == nil && s.macosGuest == nil {
		system, err := s.installedLinuxSystem()
		if err == nil && system == guestos.Debian13 {
			return true
		}
	}
	http.Error(w, "ChatGPT / Codex 桌面集成需要 Debian 13 客机", http.StatusNotImplemented)
	return false
}

func (s *Server) chatgptDesktopStatus(w http.ResponseWriter, r *http.Request) {
	if !s.chatgptDesktopSupported(w) {
		return
	}
	if !s.vmRunning() {
		http.Error(w, "请先启动 Super Cage 环境", 409)
		return
	}
	ctx, cancel := context.WithTimeout(r.Context(), 8*time.Second)
	defer cancel()
	b, err := s.chatgptDesktopCache.read(ctx, s.lifetimeContext(), func(ctx context.Context) ([]byte, error) {
		ctx, cancel := context.WithTimeout(ctx, 8*time.Second)
		defer cancel()
		return s.guestQuick(ctx, chatgptDesktopSnapshot)
	})
	var state chatgptDesktopState
	if err != nil {
		_ = diagnostics.New(s.profile).Record("warn", "chatgpt-desktop", fmt.Sprintf("read state: %v", err))
		http.Error(w, usererror.Wrap("读取 ChatGPT 状态", err, "请确认环境仍在运行；重新连接后再打开应用。持续失败时导出诊断包。").Error(), 502)
		return
	}
	if json.Unmarshal(b, &state) != nil {
		http.Error(w, "读取 ChatGPT 状态失败：环境返回的应用状态格式无效。请更新环境组件；仍失败时导出诊断包。", 502)
		return
	}
	jsonReply(w, state)
}

func isChatGPTDesktopMaintenance(kind string) bool {
	return kind == "chatgpt-desktop-install" || kind == "chatgpt-desktop-update"
}

func (s *Server) chatgptDesktopAction(w http.ResponseWriter, r *http.Request) {
	action := r.PathValue("action")
	if action != "install" && action != "update" && action != "start" && action != "stop" && action != "remove" {
		http.NotFound(w, r)
		return
	}
	var input struct{}
	if !readJSON(w, r, &input) {
		return
	}
	if !s.chatgptDesktopSupported(w) {
		return
	}
	if !s.vmRunning() {
		http.Error(w, "请先启动 Super Cage 环境", 409)
		return
	}
	s.launch(w, "chatgpt-desktop-"+action, func() error {
		s.chatgptDesktopCache.invalidate()
		defer s.chatgptDesktopCache.invalidate()
		switch action {
		case "install", "update":
			s.mu.Lock()
			allowed, networkLost := s.toolsNetworkAllowedLocked(), s.proxyNetworkLost
			s.mu.Unlock()
			if !allowed {
				return errors.New("工作台正在退出，请稍后重试安装")
			}
			if networkLost {
				return errors.New("代理网卡等待重新检查，外网恢复后可重试下载 ChatGPT")
			}
			jobContext := s.operationContext()
			networkContext, stopDownloads := context.WithCancelCause(jobContext)
			defer stopDownloads(nil)
			stopDownloadsWithReason := func(reason string) { stopDownloads(errors.New(reason)) }
			monitorContext, stopMonitor := context.WithCancel(jobContext)
			s.monitorDesktopMaintenanceNetwork(monitorContext, stopDownloadsWithReason)
			done := make(chan struct{})
			go func() {
				defer close(done)
				ticker := time.NewTicker(10 * time.Second)
				defer ticker.Stop()
				for {
					select {
					case <-monitorContext.Done():
						return
					case <-ticker.C:
						s.monitorDesktopMaintenanceNetwork(monitorContext, stopDownloadsWithReason)
					}
				}
			}()
			defer func() {
				stopMonitor()
				<-done
			}()
			s.setMessage("正在下载并安装 ChatGPT，可在操作详情查看进度…")
			script := cage.ChatGPTDesktopInstallScript()
			if action == "update" {
				script = cage.ChatGPTDesktopUpdateScript()
			}
			err := runMaintenanceScriptWithNetwork(jobContext, networkContext, s.configPath, script, s.jobs.execution(), s.jobs.execution())
			if reason := context.Cause(networkContext); err != nil && jobContext.Err() == nil && reason != nil && !errors.Is(err, reason) {
				return fmt.Errorf("ChatGPT 软件源连接已关闭：%s。外网重新检查通过后可重试下载：%w", reason, err)
			}
			return err
		case "start":
			return s.startChatGPTDesktop()
		case "remove":
			s.setMessage("正在卸载 ChatGPT，保留客机内的项目和登录资料…")
			return s.runDesktopScript("卸载 ChatGPT", cage.ChatGPTDesktopStopScript()+`
sudo env DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=30 remove -y --no-download chatgpt </dev/null
sudo rm -f /etc/sudoers.d/cage-chatgpt-desktop /usr/local/share/applications/cage-codex-login.desktop /etc/apt/sources.list.d/cage-chatgpt.list /usr/share/keyrings/cage-chatgpt-archive-keyring.asc
`, 90*time.Second)
		default:
			s.setMessage("正在关闭 ChatGPT…")
			return s.runDesktopScript("关闭 ChatGPT", cage.ChatGPTDesktopStopScript(), 30*time.Second)
		}
	})
}

func (s *Server) startChatGPTDesktop() error {
	defer func() { s.desktopViews.reset(); s.desktopViews.background(s.changeDesktopVisibility) }()
	s.chatgptDesktopCache.invalidate()
	defer s.chatgptDesktopCache.invalidate()
	s.setMessage("正在打开 ChatGPT…")
	key, err := s.account.desktopKey()
	if err != nil {
		return err
	}
	defer clear(key)
	script := `test "$(dpkg-query -W -f='${Status}' chatgpt 2>/dev/null)" = 'install ok installed' || { echo '请先安装 ChatGPT。'; exit 1; }
` + cage.ChatGPTDesktopProvisionScript()
	if err = s.runDesktopScript("准备 ChatGPT 桌面会话", script, 20*time.Second); err != nil {
		return err
	}
	ctx, cancel := context.WithTimeout(s.operationContext(), 55*time.Second)
	defer cancel()
	cmd := s.sshCommand(ctx, "-T", s.sshTarget(), "--", "/usr/local/bin/cage-desktop-start chatgpt")
	cmd.Stdin = bytes.NewReader(key)
	cmd.Stdout, cmd.Stderr = s.jobs.execution(), s.jobs.execution()
	if err = cmd.Run(); err != nil {
		return executionFailure("打开 ChatGPT", errors.Join(ctx.Err(), err), s.jobs.snapshot().Log)
	}
	return nil
}

func (s *Server) chatgptDesktopCredentials(w http.ResponseWriter, r *http.Request) {
	if !s.chatgptDesktopSupported(w) {
		return
	}
	ctx, cancel := context.WithTimeout(r.Context(), 8*time.Second)
	defer cancel()
	b, err := s.guestQuick(ctx, `set -eu
systemctl is-active --quiet cage-chatgpt-desktop.service
password=$(cat "$HOME/.config/claude-cage/chatgpt-password")
printf '%s\n' "$password"
if test -f /run/cage-desktop/base-display-scale; then cat /run/cage-desktop/base-display-scale
elif test -f /run/cage-desktop/display-scale; then cat /run/cage-desktop/display-scale
else echo; fi
if test -f /run/cage-desktop/xsettings.pid; then echo dynamic; fi`)
	password, scale, _ := strings.Cut(strings.TrimSpace(string(b)), "\n")
	if err != nil || len(password) != 8 {
		http.Error(w, "ChatGPT 尚未启动", 409)
		return
	}
	scale, dynamic, _ := strings.Cut(scale, "\n")
	density := 2.0
	if scale == "1.5" {
		density = 1.5
	}
	jsonReply(w, map[string]any{"password": password, "display_scale": density, "dynamic_scale": dynamic == "dynamic"})
}

func (s *Server) chatgptDesktopResize(w http.ResponseWriter, r *http.Request) {
	if !s.chatgptDesktopSupported(w) {
		return
	}
	var input struct {
		Width  int     `json:"width"`
		Height int     `json:"height"`
		Scale  float64 `json:"scale"`
	}
	if !readJSON(w, r, &input) {
		return
	}
	if input.Width < 320 || input.Height < 240 || input.Width > 8192 || input.Height > 8192 || !validDisplayDensity(input.Scale) {
		http.Error(w, "画面尺寸无效", 400)
		return
	}
	scale := ""
	if input.Scale != 0 {
		scale = strconv.FormatFloat(input.Scale, 'f', -1, 64)
	}
	ctx, cancel := context.WithTimeout(r.Context(), 8*time.Second)
	defer cancel()
	script := "systemctl is-active --quiet cage-chatgpt-desktop.service || exit 1\n" + desktopResizeScript(input.Width, input.Height, scale)
	output, err := s.guestQuick(ctx, script)
	if err != nil {
		http.Error(w, "ChatGPT 画面尺寸未能调整", 502)
		return
	}
	reply := map[string]any{"ok": true}
	if applied, _, _ := strings.Cut(string(output), "\n"); scale != "" && strings.TrimSpace(applied) == "scale "+scale {
		reply["scale"] = input.Scale
	}
	jsonReply(w, reply)
}

func (s *Server) chatgptDesktopVNC(w http.ResponseWriter, r *http.Request) {
	if !s.chatgptDesktopSupported(w) {
		return
	}
	s.linuxDesktopVNC(w, r, "cage-chatgpt-desktop.service")
}
