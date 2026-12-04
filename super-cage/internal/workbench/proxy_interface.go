package workbench

import (
	"context"
	"errors"
	"path/filepath"
	"time"

	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/managedproxy"
)

var physicalProxyInterface = managedproxy.PhysicalInterface

const proxyInterfaceRetryDelay = 15 * time.Second

// The lifecycle lock is held by monitorNetwork. Schedule a regular job so a
// user stop can cancel recovery and pause can still revoke the gate immediately.
func (s *Server) monitorProxyInterface() {
	if s.busy() || !s.vmRunning() {
		return
	}
	cfg, err := loadConfig(s.configPath)
	if err != nil || cfg.RequireManagedProxy(s.profile) != nil {
		return
	}
	name, err := physicalProxyInterface(s.lifetimeContext())
	if err != nil {
		_ = s.closeProxyGate(err.Error())
		s.noteProxyInterfaceLost(err.Error())
		return
	}
	s.mu.Lock()
	lost, retryAt := s.proxyNetworkLost, s.proxyInterfaceRetryAt
	s.mu.Unlock()
	bound, err := managedproxy.BoundInterface(filepath.Join(managedproxy.Dir(s.profile), "config.yaml"))
	if err != nil || (bound == name && !lost) || time.Now().Before(retryAt) {
		return
	}
	// Revoke the previous report before the asynchronous recovery can start.
	if err := s.closeProxyGate("物理网卡已变化，正在重新绑定代理并检查出口"); err != nil {
		return
	}
	s.mu.Lock()
	s.proxyNetworkLost = true
	s.proxyInterfaceRetryAt = time.Now().Add(proxyInterfaceRetryDelay)
	s.mu.Unlock()
	_, _ = s.submitJob("proxy-network", s.rebindProxyInterface)
}

// Desktop maintenance holds the operation lock, so the ordinary monitor
// cannot check or rebind the interface until the job finishes.
func (s *Server) monitorDesktopMaintenanceNetwork(ctx context.Context) {
	s.mu.Lock()
	blocked, lost := s.networkPaused || s.closing, s.proxyNetworkLost
	closed := s.safety.Gate != nil && s.safety.Gate.Mode == cage.GateClosed
	s.mu.Unlock()
	if blocked {
		return
	}
	if lost {
		if !closed {
			_ = s.closeProxyGate("代理网卡等待重新检查")
		}
		return
	}
	name, err := physicalProxyInterface(ctx)
	if ctx.Err() != nil {
		return
	}
	var reason string
	if err != nil {
		reason = err.Error()
	} else {
		bound, err := managedproxy.BoundInterface(filepath.Join(managedproxy.Dir(s.profile), "config.yaml"))
		switch {
		case err != nil || bound == "":
			reason = "无法确认代理绑定的物理网卡，外网等待重新检查"
		case name != bound:
			reason = "物理网卡已变化，外网等待重新绑定代理并检查出口"
		}
	}
	if reason == "" {
		s.monitorSafety()
		return
	}
	s.noteProxyInterfaceLost(reason)
	_ = s.closeProxyGate(reason)
}

func (s *Server) noteProxyInterfaceLost(reason string) {
	s.mu.Lock()
	defer s.mu.Unlock()
	s.safety.monitorError = reason
	s.proxyNetworkLost = true
	s.proxyInterfaceRetryAt = time.Time{}
	s.refreshNetworkExplanationLocked(time.Now())
}

func (s *Server) rebindProxyInterface() (returned error) {
	defer func() {
		s.mu.Lock()
		defer s.mu.Unlock()
		if returned == nil {
			s.proxyNetworkLost = false
			s.proxyInterfaceRetryAt = time.Time{}
			return
		}
		s.proxyInterfaceRetryAt = time.Now().Add(proxyInterfaceRetryDelay)
		if !errors.Is(returned, context.Canceled) {
			s.safety.monitorError = returned.Error()
		}
	}()
	s.setMessage("正在识别物理网卡并重新绑定代理…")
	cfg, err := loadConfig(s.configPath)
	if err != nil {
		return err
	}
	p, err := managedproxy.Applied(s.profile, cfg.ProxyURL, cfg.ProxyRevision)
	if err != nil {
		return err
	}
	return s.applyProxy(p, cfg, nil, false)
}
