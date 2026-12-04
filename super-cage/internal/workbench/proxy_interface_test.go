package workbench

import (
	"context"
	"errors"
	"net"
	"net/http/httptest"
	"os"
	"path/filepath"
	"strconv"
	"strings"
	"testing"
	"time"

	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/managedproxy"
)

func interfaceMonitorServer(t *testing.T) (*Server, *cage.EgressGate) {
	t.Helper()
	s := testServer(t)
	listener, err := net.Listen("tcp4", "127.0.0.1:0")
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { _ = listener.Close() })
	cfg, _ := loadConfig(s.configPath)
	p, _ := managedproxy.Load(s.profile)
	p.Port = listener.Addr().(*net.TCPAddr).Port
	if err = p.Save(s.profile); err != nil {
		t.Fatal(err)
	}
	cfg.ProxyURL = p.Endpoint()
	if err := writePrivate(s.configPath, cfg); err != nil {
		t.Fatal(err)
	}
	port := listener.Addr().(*net.TCPAddr).Port
	if err := os.MkdirAll(filepath.Join(s.profile, "proxy"), 0700); err != nil {
		t.Fatal(err)
	}
	data := []byte("interface-name: en0\nmixed-port: " + strconv.Itoa(port) + "\n")
	if err := os.WriteFile(filepath.Join(s.profile, "proxy", "config.yaml"), data, 0600); err != nil {
		t.Fatal(err)
	}
	dir := filepath.Join(s.profile, "state", "lima", cage.InstanceName(s.profile, s.environmentDir()))
	if err := writePrivate(filepath.Join(dir, "cage-running.json"), map[string]int{"pid": os.Getpid()}); err != nil {
		t.Fatal(err)
	}
	gate, err := cage.NewEgressGate(cfg)
	if err != nil {
		t.Fatal(err)
	}
	stop, err := cage.StartGateControl(s.configPath, dir, gate)
	if err != nil {
		t.Fatal(err)
	}
	t.Cleanup(stop)
	if err := gate.BeginCheck(); err != nil {
		t.Fatal(err)
	}
	return s, gate
}

func TestInterfaceRecoveryRevokesGateAndPreservesManualPause(t *testing.T) {
	previous := physicalProxyInterface
	t.Cleanup(func() { physicalProxyInterface = previous })
	for _, tc := range []struct {
		name, next                   string
		paused, lost, missingBinding bool
	}{
		{name: "Wi-Fi to Ethernet", next: "en7"},
		{name: "Ethernet while paused", next: "en7", paused: true},
		{name: "same interface after outage", next: "en0", lost: true},
		{name: "missing binding", next: "en0", missingBinding: true},
	} {
		t.Run(tc.name, func(t *testing.T) {
			s, gate := interfaceMonitorServer(t)
			if tc.missingBinding {
				if err := os.Remove(filepath.Join(managedproxy.Dir(s.profile), "config.yaml")); err != nil {
					t.Fatal(err)
				}
			}
			s.networkPaused, s.proxyNetworkLost = tc.paused, tc.lost
			physicalProxyInterface = func(context.Context) (string, error) { return tc.next, nil }
			// Keep the recovery queued: assert the synchronous revocation before
			// any core can restart, then cancel through the normal stop path.
			s.op.Lock()
			s.monitorProxyInterface()
			s.mu.Lock()
			queued, paused := s.jobs.snapshot().Kind == "proxy-network" && s.jobs.snapshot().Running, s.networkPaused
			s.mu.Unlock()
			closed := gate.Status().Mode == cage.GateClosed
			finished := make(chan struct{})
			s.launch(httptest.NewRecorder(), "stop", func() error { close(finished); return nil })
			s.op.Unlock()
			select {
			case <-finished:
			case <-time.After(time.Second):
				t.Fatal("stop could not cancel network recovery")
			}
			s.op.Lock()
			s.op.Unlock()
			if !queued || !closed || paused != tc.paused {
				t.Fatalf("queued=%v closed=%v paused=%v; wanted pause=%v", queued, closed, paused, tc.paused)
			}
		})
	}
}

func TestInterfaceRecoveryBlocksRenewalUntilControlReturns(t *testing.T) {
	s, gate := interfaceMonitorServer(t)
	grantTestGate(t, gate)
	s.publishGate(gate.Status())
	previous := physicalProxyInterface
	t.Cleanup(func() { physicalProxyInterface = previous })
	physicalProxyInterface = func(context.Context) (string, error) { return "en7", nil }

	record := filepath.Join(s.instanceDir(), "cage-gate.json")
	if err := os.Rename(record, record+".unavailable"); err != nil {
		t.Fatal(err)
	}
	s.op.Lock()
	defer s.jobs.workers.Wait()
	defer s.op.Unlock()
	defer s.jobs.cancelRunning()
	s.monitorProxyInterface()
	s.mu.Lock()
	blocked := s.networkMonitorBlockedLocked()
	s.mu.Unlock()
	if !blocked || gate.Status().Mode != cage.GateOpen || s.jobs.snapshot().Running {
		t.Fatal("failed revoke must block renewal and wait for gate control before rebind")
	}
	if err := os.Rename(record+".unavailable", record); err != nil {
		t.Fatal(err)
	}
	physicalProxyInterface = onEn0
	s.monitorProxyInterface()
	job := s.jobs.snapshot()
	if gate.Status().Mode != cage.GateClosed || !job.Running || job.Kind != "proxy-network" {
		t.Fatal("recovering the previous interface must still revoke the old grant before rebind")
	}
}

func TestMissingPhysicalInterfaceClosesGateWithoutUnboundFallback(t *testing.T) {
	s, gate := interfaceMonitorServer(t)
	previous := physicalProxyInterface
	t.Cleanup(func() { physicalProxyInterface = previous })
	physicalProxyInterface = func(context.Context) (string, error) { return "", errors.New("physical network unavailable") }
	s.monitorProxyInterface()
	if gate.Status().Mode != cage.GateClosed || s.networkPaused || !s.proxyNetworkLost || s.jobs.snapshot().Running || s.currentNetworkErrorLocked() == "" {
		t.Fatal("missing uplink did not preserve offline recovery state")
	}
	data, _ := os.ReadFile(filepath.Join(s.profile, "proxy", "config.yaml"))
	if !strings.Contains(string(data), "interface-name: en0") {
		t.Fatal("missing uplink removed the existing binding")
	}
}

func TestDesktopMaintenanceRevokesGateWhenProxyInterfaceCannotBeConfirmed(t *testing.T) {
	previousCore := proxyCoreRunning
	proxyCoreRunning = func(context.Context, string, managedproxy.Store) bool { return true }
	t.Cleanup(func() { proxyCoreRunning = previousCore })
	previous := physicalProxyInterface
	t.Cleanup(func() { physicalProxyInterface = previous })
	for _, tc := range []struct {
		name, physical string
		probeErr       error
		missingBinding bool
		wantClosed     bool
	}{
		{"same uplink", "en0", nil, false, false},
		{"changed uplink", "en7", nil, false, true},
		{"missing uplink", "", errors.New("physical network unavailable"), false, true},
		{"missing binding", "en0", nil, true, true},
	} {
		t.Run(tc.name, func(t *testing.T) {
			s, gate := interfaceMonitorServer(t)
			grantTestGate(t, gate)
			s.publishGate(gate.Status())
			s.setJobForTest(Job{ID: "update", Kind: "chatgpt-desktop-update", Running: true})
			if tc.missingBinding {
				if err := os.Remove(filepath.Join(managedproxy.Dir(s.profile), "config.yaml")); err != nil {
					t.Fatal(err)
				}
			}
			physicalProxyInterface = func(context.Context) (string, error) { return tc.physical, tc.probeErr }
			downloadCtx, stopDownloads := context.WithCancelCause(t.Context())
			defer stopDownloads(nil)
			s.op.Lock()
			s.monitorDesktopMaintenanceNetwork(t.Context(), func(reason string) { stopDownloads(errors.New(reason)) })
			s.op.Unlock()
			closed := gate.Status().Mode == cage.GateClosed
			downloadsStopped := context.Cause(downloadCtx) != nil
			if closed != tc.wantClosed || s.proxyNetworkLost != tc.wantClosed || downloadsStopped != tc.wantClosed || s.networkPaused {
				t.Fatalf("closed=%v pending=%v downloads stopped=%v paused=%v, wanted closed=%v", closed, s.proxyNetworkLost, downloadsStopped, s.networkPaused, tc.wantClosed)
			}
			if job := s.jobs.snapshot(); job.ID != "update" || !job.Running {
				t.Fatalf("network monitor changed the running maintenance job: %+v", job)
			}
		})
	}
}

func TestDesktopMaintenanceStopsDownloadsWhenManagedProxyIsNotRunning(t *testing.T) {
	s, gate := interfaceMonitorServer(t)
	grantTestGate(t, gate)
	s.publishGate(gate.Status())
	s.setJobForTest(Job{ID: "update", Kind: "chatgpt-desktop-update", Running: true})
	previousInterface, previousCore := physicalProxyInterface, proxyCoreRunning
	t.Cleanup(func() {
		physicalProxyInterface = previousInterface
		proxyCoreRunning = previousCore
	})
	physicalProxyInterface = onEn0
	proxyCoreRunning = func(context.Context, string, managedproxy.Store) bool { return false }
	stopped := false
	s.monitorDesktopMaintenanceNetwork(t.Context(), func(string) { stopped = true })
	if gate.Status().Mode != cage.GateClosed || !s.proxyNetworkLost || !stopped {
		t.Fatalf("proxy core failure did not fail closed: gate=%s lost=%v stopped=%v", gate.Status().Mode, s.proxyNetworkLost, stopped)
	}
}

func TestDesktopMaintenanceRetriesGateRevocationAfterControlInterruption(t *testing.T) {
	s, gate := interfaceMonitorServer(t)
	grantTestGate(t, gate)
	s.publishGate(gate.Status())
	s.setJobForTest(Job{ID: "update", Kind: "chatgpt-desktop-update", Running: true})
	previous := physicalProxyInterface
	t.Cleanup(func() { physicalProxyInterface = previous })
	physicalProxyInterface = func(context.Context) (string, error) { return "en7", nil }
	record := filepath.Join(s.instanceDir(), "cage-gate.json")
	if err := os.Rename(record, record+".temporarily-unavailable"); err != nil {
		t.Fatal(err)
	}
	downloadsStopped := false
	stopDownloads := func(string) { downloadsStopped = true }
	s.monitorDesktopMaintenanceNetwork(t.Context(), stopDownloads)
	s.mu.Lock()
	blocked := s.networkMonitorBlockedLocked()
	s.mu.Unlock()
	if gate.Status().Mode != cage.GateOpen || !s.proxyNetworkLost || !blocked || !downloadsStopped {
		t.Fatal("outstanding revocation did not prevent gate renewal")
	}
	if err := os.Rename(record+".temporarily-unavailable", record); err != nil {
		t.Fatal(err)
	}
	physicalProxyInterface = onEn0
	s.monitorDesktopMaintenanceNetwork(t.Context(), stopDownloads)
	if gate.Status().Mode != cage.GateClosed || !s.proxyNetworkLost {
		t.Fatal("restored control connection did not revoke the old gate grant")
	}
}

func TestInterfaceRebindFailureKeepsRecoveryPending(t *testing.T) {
	s := testServer(t)
	s.proxyNetworkLost = true
	cfg, err := loadConfig(s.configPath)
	if err != nil {
		t.Fatal(err)
	}
	p, err := managedproxy.Load(s.profile)
	if err != nil {
		t.Fatal(err)
	}
	// Fail re-applying the old proxy before any new core can be created.
	p.Revision = cfg.ProxyRevision + "-changed"
	if err := p.Save(s.profile); err != nil {
		t.Fatal(err)
	}
	previous := time.Now()
	err = s.rebindProxyInterface()
	if err == nil || !s.proxyNetworkLost || !s.proxyInterfaceRetryAt.After(previous) || s.safety.monitorError != err.Error() {
		t.Fatalf("failed recovery lost its retry state: %v", err)
	}
}
