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
		s.noteProxyInterfaceLost(err.Error())
		_ = s.closeProxyGate(err.Error())
		return
	}
	s.mu.Lock()
	lost, retryAt := s.proxyNetworkLost, s.proxyInterfaceRetryAt
	s.mu.Unlock()
	bound, err := managedproxy.BoundInterface(filepath.Join(managedproxy.Dir(s.profile), "config.yaml"))
	if (err == nil && bound != "" && bound == name && !lost) || time.Now().Before(retryAt) {
		return
	}
	reason := "物理网卡已变化，正在重新绑定代理并检查出口"
	if err != nil || bound == "" {
		reason = "无法确认代理绑定的物理网卡，正在重新绑定代理并检查出口"
	} else if bound == name {
		reason = "代理网卡等待重新检查"
	}
	// Stop lease renewal before sending the revoke, so a temporary failure of
	// the control channel cannot leave the old grant eligible for renewal.
	s.noteProxyInterfaceLost(reason)
	if err := s.closeProxyGate(reason); err != nil {
		return
	}
	s.mu.Lock()
	s.proxyInterfaceRetryAt = time.Now().Add(proxyInterfaceRetryDelay)
	s.mu.Unlock()
	_, _ = s.submitJob("proxy-network", s.rebindProxyInterface)
}

// Desktop maintenance and session jobs can revoke the gate immediately.
// The ordinary monitor rebinds the interface once the operation lock is free.
func (s *Server) monitorDesktopMaintenanceNetwork(ctx context.Context, stopDownloads func(string)) {
	s.mu.Lock()
	closing, lost := s.closing, s.proxyNetworkLost
	closed := s.safety.Gate != nil && s.safety.Gate.Mode == cage.GateClosed
	s.mu.Unlock()
	if closing || ctx.Err() != nil {
		return
	}
	if lost {
		reason := "代理网卡等待重新检查"
		stopDownloads(reason)
		if !closed {
			_ = s.closeProxyGate(reason)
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
		if reason == "" {
			proxy, loadErr := managedproxy.Load(s.profile)
			if loadErr != nil || !proxyCoreRunning(ctx, s.profile, proxy) {
				reason = "内置代理未就绪，外网等待重新检查"
			}
		}
	}
	// Ending the desktop job also interrupts an in-flight proxy API call.
	// That cancellation says nothing about the health of the running core.
	if reason == "" || ctx.Err() != nil {
		return
	}
	s.noteProxyInterfaceLost(reason)
	stopDownloads(reason)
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
