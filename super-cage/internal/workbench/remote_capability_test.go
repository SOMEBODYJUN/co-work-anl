package workbench

import (
	"context"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/sylvinus/agent-vm/internal/guestos"
)

func TestRemoteWindowsRejectsUnsupportedNativeControls(t *testing.T) {
	s := &Server{windowsGuest: &guestos.WindowsProfile{Mode: "remote"}}
	response := httptest.NewRecorder()
	s.tailnet(response, httptest.NewRequest("GET", "/api/tailscale", nil))
	if response.Code != 409 || !strings.Contains(response.Body.String(), "远程 Windows") {
		t.Fatalf("tailnet remote status: %d %s", response.Code, response.Body.String())
	}

	response = httptest.NewRecorder()
	care := &cacheMaintenance{execute: func(context.Context, map[string]any) ([]byte, error) { return nil, nil }}
	s.cacheMaintenanceAction(care, "inspect", response, httptest.NewRequest("POST", "/api/environment/cache/inventory", strings.NewReader(`{}`)))
	if response.Code != 409 || !strings.Contains(response.Body.String(), "缓存维护") {
		t.Fatalf("cache maintenance remote: %d %s", response.Code, response.Body.String())
	}
}
