package workbench

import (
	"encoding/json"
	"net/http"
	"slices"
	"strings"
	"testing"
)

func TestCodexCageOnlyExposesCodexClients(t *testing.T) {
	s := testServer(t)
	s.codexOnly = true

	for _, route := range []string{
		"/api/claude-accounts", "/api/claude-desktop", "/api/claude-science",
		"/api/macos/claude/vnc", "/api/mobile/desktop", "/api/agent-clis/custom",
		"/api/t3code", "/api/magpie", "/api/herdr", "/api/orca", externalSessionRoute,
	} {
		if w := request(s, http.MethodGet, route, "", "", true); w.Code != http.StatusNotFound {
			t.Errorf("%s returned HTTP %d", route, w.Code)
		}
	}
	w := request(s, http.MethodGet, "/api/agent/routes", "", "", true)
	var routes []string
	if err := json.Unmarshal(w.Body.Bytes(), &routes); err != nil {
		t.Fatalf("read routes: %v (%s)", err, w.Body.String())
	}
	for _, pattern := range routes {
		if _, route, ok := strings.Cut(pattern, " "); ok && retiredClientRoute(route) {
			t.Errorf("discovery advertised a retired route: %s", pattern)
		}
	}
	for _, pattern := range []string{"GET /api/chatgpt-desktop", "POST /api/firefox/codex-device", "GET /api/agent-clis"} {
		if !slices.Contains(routes, pattern) {
			t.Errorf("missing route: %s", pattern)
		}
	}
	w = request(s, http.MethodGet, "/api/agent-clis", "", "", true)
	var catalog struct {
		Agents []agentCatalogEntry
	}
	if err := json.Unmarshal(w.Body.Bytes(), &catalog); err != nil || len(catalog.Agents) != 1 || catalog.Agents[0].Spec.ID != "codex" {
		t.Fatalf("expected only Codex in catalog: %s", w.Body.String())
	}
	if slices.Contains(s.mobileTerminalKinds(), "claude") {
		t.Fatal("mobile terminal picker offered Claude")
	}
	for _, input := range []terminalRequest{{Kind: "claude"}, {Kind: "agent", AgentID: "claude"}, {Kind: "agent-login", AgentID: "claude"}} {
		if _, err := s.createTerminal(input); err == nil || !strings.Contains(err.Error(), "仅支持 Codex") {
			t.Errorf("legacy terminal request %s/%s: %v", input.Kind, input.AgentID, err)
		}
	}
}
