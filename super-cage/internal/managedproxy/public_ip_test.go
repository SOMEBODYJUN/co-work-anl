package managedproxy

import (
	"net/netip"
	"testing"
)

func TestPublicIPRejectsAllReservedIPv4Ranges(t *testing.T) {
	for _, raw := range []string{
		"0.0.0.1", "10.0.0.1", "100.64.0.1", "127.0.0.1",
		"169.254.1.1", "192.0.0.8", "192.0.2.1", "198.18.0.1",
		"198.51.100.1", "203.0.113.1", "224.0.0.1", "240.0.0.1",
	} {
		if publicIP(netip.MustParseAddr(raw)) {
			t.Errorf("reserved address %s was accepted", raw)
		}
	}
	if !publicIP(netip.MustParseAddr("8.8.8.8")) {
		t.Fatal("public IPv4 address was rejected")
	}
}
