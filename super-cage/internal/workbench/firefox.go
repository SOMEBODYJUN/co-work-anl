package workbench

import (
	"context"
	"errors"
	"net/http"
	"strings"
	"time"

	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/containerenv"
	"github.com/sylvinus/agent-vm/internal/guestos"
)

func (s *Server) firefoxSupported(w http.ResponseWriter, r *http.Request) bool {
	if !s.hasTrustedView(r) || r.Header.Get(agentRequestHeader) != "" || r.Header.Get("X-Cage-Remote-Client") == "1" {
		http.Error(w, "请在本机桌面工作台打开 Firefox", http.StatusForbidden)
		return false
	}
	system, err := s.installedLinuxSystem()
	if err != nil || system != guestos.Debian13 || containerenv.Configured(s.profile) || s.windowsGuest != nil || s.macosGuest != nil {
		http.Error(w, "独立 Firefox 需要本机 Debian 13 虚拟机", http.StatusNotImplemented)
		return false
	}
	s.mu.Lock()
	ready := s.ready
	s.mu.Unlock()
	if !ready {
		http.Error(w, "请先启动环境并更新环境组件", http.StatusConflict)
		return false
	}
	return true
}

func (s *Server) firefoxStatus(w http.ResponseWriter, r *http.Request) {
	if !s.firefoxSupported(w, r) {
		return
	}
	ctx, cancel := context.WithTimeout(r.Context(), 8*time.Second)
	defer cancel()
	data, err := s.guestQuick(ctx, cage.FirefoxStatusScript)
	packages, state, ok := strings.Cut(strings.TrimSpace(string(data)), "\n")
	if err != nil || !ok || (packages != "installed" && packages != "missing" && packages != "repair") {
		http.Error(w, "无法读取 Firefox 状态。请检查环境组件是否已更新。", http.StatusBadGateway)
		return
	}
	jsonReply(w, map[string]bool{
		"installed": packages == "installed", "repair_required": packages == "repair",
		"running": state == "active", "failed": state == "failed",
	})
}

func (s *Server) firefoxAction(w http.ResponseWriter, r *http.Request) {
	action := r.PathValue("action")
	command := ""
	switch action {
	case "install", "start":
		// A failed ConditionPathIsExecutable skips a unit without failing start.
		command = "sudo -n systemctl start cage-firefox.service && systemctl is-active --quiet cage-firefox.service"
	case "stop":
		command = "sudo -n systemctl stop cage-firefox.service cage-firefox-return.socket"
	case "info":
		command = `systemctl is-active --quiet cage-firefox.service && test "$(sudo -n -u cage-firefox /usr/local/bin/cage-firefox-control info)" = ok`
	default:
		http.NotFound(w, r)
		return
	}
	if !s.firefoxSupported(w, r) {
		return
	}
	var input struct{}
	if !readJSON(w, r, &input) {
		return
	}
	s.launch(w, "firefox-"+action, func() error {
		if action == "install" {
			s.mu.Lock()
			allowed, lost := s.toolsNetworkAllowedLocked(), s.proxyNetworkLost
			s.mu.Unlock()
			if !allowed || lost {
				return errors.New("请在工作台恢复代理网络后重试安装 Firefox")
			}
			s.setMessage("正在从 Debian 软件源安装 Firefox ESR…")
			if err := s.runDesktopPackageMaintenance(cage.FirefoxInstallScript); err != nil {
				return err
			}
		}
		stopMonitor := s.watchDesktopNetwork(s.operationContext(), nil)
		defer stopMonitor()
		return s.runDesktopScript("Firefox ESR", command, 45*time.Second)
	})
}

func (s *Server) firefoxCredentials(w http.ResponseWriter, r *http.Request) {
	if !s.firefoxSupported(w, r) {
		return
	}
	ctx, cancel := context.WithTimeout(r.Context(), 8*time.Second)
	defer cancel()
	data, err := s.guestQuick(ctx, "systemctl is-active --quiet cage-firefox.service && sudo -n -u cage-firefox /usr/local/bin/cage-firefox-control password")
	password := strings.TrimSpace(string(data))
	if err != nil || !validFirefoxPassword(password) {
		http.Error(w, "Firefox 尚未启动", http.StatusConflict)
		return
	}
	jsonReply(w, map[string]any{"password": password, "display_scale": 1})
}

func (s *Server) firefoxCodexDeviceLogin(w http.ResponseWriter, r *http.Request) {
	if !s.firefoxSupported(w, r) {
		return
	}
	var input struct{}
	if !readJSON(w, r, &input) {
		return
	}
	ctx, cancel := context.WithTimeout(r.Context(), 55*time.Second)
	defer cancel()
	if _, err := s.guestQuick(ctx, "exec /usr/local/bin/cage-open --codex-device-login"); err != nil {
		http.Error(w, "客机未能打开 Codex 授权页。请确认独立 Firefox 已安装，再从登录终端重试。", http.StatusBadGateway)
		return
	}
	jsonReply(w, map[string]bool{"opened": true})
}

func validFirefoxPassword(p string) bool {
	return len(p) == 8 && strings.Trim(p, "0123456789abcdef") == ""
}

func (s *Server) firefoxVNC(w http.ResponseWriter, r *http.Request) {
	if !s.firefoxSupported(w, r) {
		return
	}
	s.sshDisplay(w, r, "systemctl is-active --quiet cage-firefox.service && exec sudo -n -u cage-firefox /usr/local/bin/cage-firefox-control stream", nil)
}
