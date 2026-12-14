package workbench

import (
	"context"
	"errors"
	"testing"
	"testing/synctest"
	"time"

	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/managedproxy"
)

func TestFirefoxAndChatGPTWatchRevokesWhileOperationLocked(t *testing.T) {
	previousInterface, previousCore := physicalProxyInterface, proxyCoreRunning
	t.Cleanup(func() { physicalProxyInterface, proxyCoreRunning = previousInterface, previousCore })
	for _, event := range []string{"healthy", "interface-change", "proxy-stopped"} {
		t.Run(event, func(t *testing.T) {
			s, gate := unconfirmedMonitorServer(t)
			physicalProxyInterface = onEn0
			if event == "interface-change" {
				physicalProxyInterface = func(context.Context) (string, error) { return "en7", nil }
			}
			proxyCoreRunning = func(context.Context, string, managedproxy.Store) bool { return event != "proxy-stopped" }
			s.op.Lock()
			defer s.op.Unlock()
			s.setJobForTest(Job{ID: "desktop-session", Kind: "firefox-start", Running: true})
			stopMonitor := s.watchDesktopNetwork(t.Context(), nil)
			defer stopMonitor()
			s.mu.Lock()
			lost, blocked, paused := s.proxyNetworkLost, s.networkMonitorBlockedLocked(), s.networkPaused
			s.mu.Unlock()
			wantLost, wantMode := event != "healthy", cage.GateOpen
			if wantLost {
				wantMode = cage.GateClosed
			}
			if mode := gate.Status().Mode; mode != wantMode || lost != wantLost || blocked != wantLost {
				t.Fatalf("gate=%s lost=%t blocked=%t", mode, lost, blocked)
			}
			if paused || !s.jobs.snapshot().Running {
				t.Fatal("network observation interrupted the session or changed manual pause")
			}
		})
	}
}

func TestFirefoxAndChatGPTWatchJoinsInterruptedCoreRead(t *testing.T) {
	synctest.Test(t, func(t *testing.T) {
		s := steadyNetworkServer(t, onEn0)
		previous := proxyCoreRunning
		t.Cleanup(func() { proxyCoreRunning = previous })
		calls := 0
		finished := make(chan struct{})
		proxyCoreRunning = func(ctx context.Context, _ string, _ managedproxy.Store) bool {
			calls++
			if calls == 1 {
				return true
			}
			<-ctx.Done()
			close(finished)
			return false
		}
		stopMonitor := s.watchDesktopNetwork(t.Context(), nil)
		time.Sleep(11 * time.Second)
		synctest.Wait()
		stopMonitor()
		select {
		case <-finished:
		default:
			t.Fatal("job returned before the periodic core read stopped")
		}
		if calls != 2 || s.proxyNetworkLost {
			t.Fatalf("session completion caused a spurious outage: calls=%d lost=%t", calls, s.proxyNetworkLost)
		}
	})
}

func TestFirefoxAndChatGPTAdmissionPreservesInFlightMonitor(t *testing.T) {
	for _, tc := range []struct {
		kind   string
		cancel bool
	}{
		{"firefox-start", false}, {"firefox-stop", false}, {"firefox-install", false},
		{"chatgpt-desktop-start", false}, {"chatgpt-desktop-stop", false},
		{"chatgpt-desktop-install", false}, {"chatgpt-desktop-update", false},
		{"settings", true}, {"proxy-network", true}, {"stop", true},
	} {
		t.Run(tc.kind, func(t *testing.T) {
			s := testServer(t)
			ctx, cancel := context.WithCancel(t.Context())
			defer cancel()
			s.monitorCancel = cancel
			if _, err := s.submitJob(tc.kind, func() error { return nil }); err != nil {
				t.Fatal(err)
			}
			s.jobs.workers.Wait()
			if errors.Is(ctx.Err(), context.Canceled) != tc.cancel {
				t.Fatalf("monitor error after %s admission: %v, want cancellation=%t", tc.kind, ctx.Err(), tc.cancel)
			}
		})
	}
}

// Submit through the real queue during an exit read. Publishing a synthetic
// running job would miss the cancellation that happens at admission.
func admitFirefoxDuringProbe(t *testing.T, s *Server) {
	t.Helper()
	release := make(chan struct{})
	if _, err := s.submitJob("firefox-start", func() error { <-release; return nil }); err != nil {
		t.Fatal(err)
	}
	t.Cleanup(func() { close(release); s.jobs.workers.Wait() })
}

func TestFirefoxAdmissionDuringExitProbe(t *testing.T) {
	for _, event := range []string{"healthy", "pause", "configuration-change", "probe-failure"} {
		t.Run(event, func(t *testing.T) {
			s, gate := unconfirmedMonitorServer(t)
			cfg, err := loadConfig(s.configPath)
			if err != nil {
				t.Fatal(err)
			}
			fakeMonitorReads(t, func(context.Context) (guestObservation, error) {
				return matchingGuestSettings(cfg), nil
			}, func(context.Context) (browserObservation, error) {
				return matchingBrowserSettings(cfg), nil
			})
			before := gate.Status()
			s.monitorSafetyWithProbe(func(ctx context.Context, current cage.Config) (string, error) {
				admitFirefoxDuringProbe(t, s)
				if ctx.Err() != nil {
					return "", ctx.Err()
				}
				switch event {
				case "pause":
					if err := s.pauseNetworkNow("manual pause"); err != nil {
						t.Fatal(err)
					}
					if !errors.Is(ctx.Err(), context.Canceled) {
						t.Fatal("manual pause did not cancel the in-flight probe")
					}
					return "", ctx.Err()
				case "configuration-change":
					current.ProxyRevision += "-changed"
					if err := writePrivate(s.configPath, current); err != nil {
						t.Fatal(err)
					}
				case "probe-failure":
					return "", errors.New("synthetic network failure")
				}
				return exitProbeOK(ctx, current)
			})
			after := gate.Status()
			if event == "healthy" {
				if after.Mode != cage.GateOpen || after.Epoch != before.Epoch || !after.Until.After(before.Until) || s.recovery.RunID != "" {
					t.Fatalf("admitting Firefox interrupted a healthy renewal: mode=%s reason=%q", after.Mode, after.Reason)
				}
			} else if after.Mode != cage.GateClosed || (s.recovery.RunID != "") != (event == "probe-failure") {
				t.Fatalf("incorrect response to %s: mode=%s recovery=%t", event, after.Mode, s.recovery.RunID != "")
			}
		})
	}
}

func TestFirefoxAndChatGPTSessionJobsPreserveNetworkMonitoring(t *testing.T) {
	for _, kind := range []string{"firefox-start", "firefox-stop", "firefox-info", "chatgpt-desktop-start", "chatgpt-desktop-stop"} {
		t.Run(kind, func(t *testing.T) {
			t.Run("eligible", func(t *testing.T) {
				s := &Server{}
				s.setJobForTest(Job{ID: "desktop-session", Kind: kind, Running: true})
				if s.networkMonitorBlockedLocked() {
					t.Fatal("desktop session operation blocked the safety monitor")
				}
			})
			for _, transition := range []string{"healthy", "wrong-settings", "paused", "interface-lost"} {
				t.Run(transition, func(t *testing.T) {
					s, gate := unconfirmedMonitorServer(t)
					cfg, err := loadConfig(s.configPath)
					if err != nil {
						t.Fatal(err)
					}
					before := gate.Status()
					s.setJobForTest(Job{ID: "desktop-session", Kind: kind, Running: true})
					s.networkPaused = transition == "paused"
					s.proxyNetworkLost = transition == "interface-lost"
					fakeMonitorReads(t, func(context.Context) (guestObservation, error) {
						value := matchingGuestSettings(cfg)
						if transition == "wrong-settings" {
							value.LocaleValid = false
						}
						return value, nil
					}, func(context.Context) (browserObservation, error) {
						return matchingBrowserSettings(cfg), nil
					})
					// Recovery is a separate job. Keep it out of this assertion,
					// which verifies revocation by the ordinary safety observation.
					s.op.Lock()
					s.monitorSafetyWithProbe(exitProbeOK)
					s.op.Unlock()
					after := gate.Status()
					switch transition {
					case "healthy":
						if after.Mode != cage.GateOpen || !after.Until.After(before.Until) || time.Since(s.safety.VerifiedAt) > time.Second {
							t.Fatalf("%s interrupted renewal: before=%+v after=%+v", kind, before, after)
						}
					case "wrong-settings":
						if after.Mode != cage.GateClosed {
							t.Fatalf("a confirmed settings failure left the gate open during %s", kind)
						}
					default:
						if !after.Until.Equal(before.Until) {
							t.Fatalf("a paused or disconnected session renewed its lease during %s", kind)
						}
					}
				})
			}
		})
	}
}
