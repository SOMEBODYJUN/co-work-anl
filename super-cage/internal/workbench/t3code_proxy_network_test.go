package workbench

import (
	"context"
	"testing"
)

func TestPublicExternalTargetRejectsLiteralPrivateAndReservedAddresses(t *testing.T) {
	for _, target := range []string{"127.0.0.1:8080", "10.0.0.2:443", "192.0.2.1:443", "[::1]:443", "[2001:db8::1]:443"} {
		if _, err := publicExternalTarget(context.Background(), target); err == nil {
			t.Fatalf("publicExternalTarget(%q) accepted a non-public address", target)
		}
	}
	if got, err := publicExternalTarget(context.Background(), "1.1.1.1:443"); err != nil || got != "1.1.1.1:443" {
		t.Fatalf("publicExternalTarget public literal = %q, %v", got, err)
	}
}
