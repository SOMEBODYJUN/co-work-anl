package workbench

import (
	"context"
	"testing"
	"time"

	"github.com/sylvinus/agent-vm/internal/cage"
)

func TestFirefoxAndChatGPTSessionJobsPreserveNetworkMonitoring(t *testing.T) {
	for _, kind := range []string{"firefox-start", "firefox-stop", "chatgpt-desktop-start", "chatgpt-desktop-stop"} {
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
