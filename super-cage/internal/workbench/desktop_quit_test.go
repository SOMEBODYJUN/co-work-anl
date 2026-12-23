package workbench

import (
	"context"
	"os"
	"path/filepath"
	"testing"
)

func TestDesktopQuitColdAndUnverifiedWorkloads(t *testing.T) {
	ctx := context.Background()
	root := t.TempDir()
	config := filepath.Join(root, "local", "config.json")
	targets, err := DesktopQuitTargets(ctx, config)
	if err != nil || len(targets) != 0 {
		t.Fatalf("cold profile returned %+v %v", targets, err)
	}
	for _, id := range []string{"", "../other", "abcd1234", " default "} {
		if err := StopDesktopQuitTarget(ctx, config, id, "unknown"); err == nil {
			t.Fatalf("accepted unverified VM %q", id)
		}
	}
	if entries, err := os.ReadDir(root); err != nil || len(entries) != 0 {
		t.Fatalf("quit initialized a local profile: %v %v", entries, err)
	}
	// A live VM record without a reachable controller is not proof of shutdown.
	path := filepath.Join(filepath.Dir(config), "state", "lima", "fixture", "cage-running.json")
	if err := os.MkdirAll(filepath.Dir(path), 0700); err != nil {
		t.Fatal(err)
	}
	if err := writePrivate(path, map[string]int{"pid": os.Getpid()}); err != nil {
		t.Fatal(err)
	}
	targets, err = DesktopQuitTargets(ctx, config)
	if err != nil || len(targets) != 1 || targets[0].ID != defaultLocalVMID || targets[0].Known {
		t.Fatalf("unverified VM returned %+v %v", targets, err)
	}
}

func TestDesktopQuitTargetsConfirmedJobOnly(t *testing.T) {
	ctx := context.Background()
	local := &gatewayLocalFixture{status: DesktopLocalStatus{
		Known: true, Running: true, ServiceRunning: true, ControllerID: "confirmed",
	}}
	released := 0
	local.release = func(expected DesktopLocalStatus, stop bool) error {
		if expected != local.status || !stop {
			t.Fatal("wrong stop request", expected, stop)
		}
		released++
		return nil
	}
	for _, stale := range []string{"", "another-controller"} {
		if err := stopConfirmedLocal(ctx, local, stale); err == nil {
			t.Fatal("accepted stale controller", stale)
		}
	}
	if err := stopConfirmedLocal(ctx, local, "confirmed"); err != nil || released != 1 || local.connections.Load() != 0 {
		t.Fatalf("release count %d, connections %d, error %v", released, local.connections.Load(), err)
	}
}
