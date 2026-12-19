package vm

import (
	"context"
	"errors"
	"io"
	"os"
	"path/filepath"
	"testing"

	"github.com/lima-vm/lima/v2/pkg/limatype"
)

func TestNetworkConfined(t *testing.T) {
	yes := true
	for name, tc := range map[string]struct {
		networks []limatype.Network
		open     bool
	}{
		"none":         {nil, false},
		"shared":       {[]limatype.Network{{Lima: "user-v2"}}, true},
		"socket":       {[]limatype.Network{{Socket: "/tmp/vmnet.sock"}}, true},
		"vzNAT":        {[]limatype.Network{{VZNAT: &yes}}, true},
		"interface":    {[]limatype.Network{{Interface: "lima0"}}, true},
		"second entry": {[]limatype.Network{{Lima: "a"}, {Lima: "b"}}, true},
	} {
		err := NetworkConfined(&limatype.LimaYAML{Networks: tc.networks})
		if tc.open != errors.Is(err, ErrNetworkOpen) {
			t.Errorf("%s: %v", name, err)
		}
	}
}

func TestNetworkConfinedRejectsDriversThatBypassNetstack(t *testing.T) {
	for _, driver := range []limatype.VMType{limatype.WSL2, limatype.HCS, "external"} {
		if err := NetworkConfined(&limatype.LimaYAML{VMType: &driver}); !errors.Is(err, ErrNetworkOpen) {
			t.Fatalf("driver %q without explicit networks bypassed the egress policy: %v", driver, err)
		}
	}
	for _, driver := range []limatype.VMType{limatype.QEMU, limatype.VZ} {
		if err := NetworkConfined(&limatype.LimaYAML{VMType: &driver}); err != nil {
			t.Fatalf("confined driver %q rejected: %v", driver, err)
		}
	}
}

func TestNetworkConfinedRejectsPortForwards(t *testing.T) {
	if err := NetworkConfined(&limatype.LimaYAML{PortForwards: []limatype.PortForward{{GuestPort: 8080, HostPort: 8080}}}); !errors.Is(err, ErrNetworkOpen) {
		t.Fatalf("host port forward bypassed the confined network: %v", err)
	}
	if err := NetworkConfined(&limatype.LimaYAML{PortForwards: []limatype.PortForward{{Ignore: true}}}); err != nil {
		t.Fatalf("ignored port forward should not open the network: %v", err)
	}
}

func TestNetworkConfinedRejectsSSHAgentAndX11Forwarding(t *testing.T) {
	for name, cfg := range map[string]limatype.LimaYAML{
		"agent": {SSH: limatype.SSH{ForwardAgent: boolPtr(true)}},
		"x11":   {SSH: limatype.SSH{ForwardX11: boolPtr(true)}},
	} {
		if err := NetworkConfined(&cfg); !errors.Is(err, ErrNetworkOpen) {
			t.Fatalf("%s forwarding bypassed the confined network: %v", name, err)
		}
	}
}

func boolPtr(value bool) *bool { return &value }

// Start refuses a VM whose config has a network, before booting anything.
func TestLimaStartRefusesNetworks(t *testing.T) {
	ctx := context.Background()
	l := newTestLima(t)
	none := []Mount{}
	if err := l.Create(ctx, "n-12345678", "template:debian-13", Settings{Mounts: &none}, io.Discard); err != nil {
		t.Fatal(err)
	}
	yamlPath := filepath.Join(os.Getenv("LIMA_HOME"), "n-12345678", "lima.yaml")
	orig, _ := os.ReadFile(yamlPath)
	if err := os.WriteFile(yamlPath, append(orig, "\nnetworks:\n- lima: user-v2\n"...), 0o644); err != nil {
		t.Fatal(err)
	}
	if err := l.Start(ctx, "n-12345678", io.Discard); !errors.Is(err, ErrNetworkOpen) {
		t.Fatalf("start: %v", err)
	}
}
