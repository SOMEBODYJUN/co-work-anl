package workbench

import (
	"bytes"
	"context"
	"encoding/json"
	"net/http"
	"os"
	"slices"
	"strings"
	"testing"

	"github.com/google/uuid"
)

func TestCodexCageOnlyExposesCodexClients(t *testing.T) {
	s := testServer(t)
	s.codexOnly = true

	for _, route := range []string{
		"/api/claude-accounts", "/api/claude-desktop", "/api/claude-science",
		"/api/macos/claude/vnc", "/api/mobile/desktop", "/api/agent-clis/custom",
		"/api/t3code", "/api/magpie", "/api/herdr", "/api/orca", externalSessionRoute,
		"/api/client/" + externalSessionClientPath,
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
	for _, operation := range AgentOperations() {
		if retiredClientRoute(operation.path) {
			t.Errorf("agent CLI advertised a retired operation: %s", operation.Name)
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
	w = request(s, http.MethodGet, "/api/mobile/cli/projects", "", "", true)
	var projects struct {
		CodexOnly bool `json:"codex_only"`
	}
	if w.Code != http.StatusOK || json.Unmarshal(w.Body.Bytes(), &projects) != nil || !projects.CodexOnly {
		t.Fatalf("mobile client cannot detect Codex Cage: HTTP %d %s", w.Code, w.Body.String())
	}
	for _, input := range []terminalRequest{{Kind: "claude"}, {Kind: "agent", AgentID: "claude"}, {Kind: "agent-login", AgentID: "claude"}} {
		if _, err := s.createTerminal(input); err == nil || !strings.Contains(err.Error(), "仅支持 Codex") {
			t.Errorf("legacy terminal request %s/%s: %v", input.Kind, input.AgentID, err)
		}
	}
}

func TestCodexCageDisablesRetiredLaunchRoutingAfterUpgrade(t *testing.T) {
	s := testServer(t)
	if err := s.saveCodexAccounts(codexAccountList{Accounts: []codexAccount{}, Scheduling: claudeScheduling{Mode: "smart"}}); err != nil {
		t.Fatal(err)
	}
	s.herdr.config = herdrConfig{Enabled: true, TakeoverTerminals: true, InstalledHint: true}
	s.herdr.configLoaded = true
	if !s.magpieNativeAutoEligible("codex") || !s.shouldTakeoverWithHerdr() {
		t.Fatal("legacy settings did not enable the launch routes")
	}
	s.codexOnly = true
	if s.magpieNativeAutoEligible("codex") || s.shouldTakeoverWithHerdr() {
		t.Fatal("Codex Cage tried to use a retired launch route")
	}
}

func TestCodexCageRestoreAfterUpgrade(t *testing.T) {
	previous := testServer(t)
	project := makeToolRestoreEnvironment(t, previous)
	cfg := defaultOrcaConfig(previous.profile)
	cfg.Enabled = true
	if err := previous.saveOrcaConfigLocked(cfg); err != nil {
		t.Fatal(err)
	}
	// Prior releases wrote both an empty provider and an explicit Claude
	// provider. Neither should trigger a guest history read at unlock.
	saved := make(map[string][]byte)
	for _, provider := range []string{"", "claude"} {
		id := uuid.NewString()
		_, err := previous.mobileCLI.createProvider(previous.profile, project, id, provider, func(record *mobileRecord) {
			record.Terminal, record.TerminalRunning = true, true
			record.TerminalID = strings.ReplaceAll(id, "-", "")[:16]
		})
		if err != nil {
			t.Fatal(err)
		}
		file := mobileRecordPath(previous.profile, id)
		saved[file], err = os.ReadFile(file)
		if err != nil {
			t.Fatal(err)
		}
	}
	s := reopenToolRestoreController(t, previous)
	s.codexOnly, s.networkPaused = true, true
	s.agentCLIs.runtimeHook = func(_ context.Context, command string, _, _ any) error {
		t.Errorf("unexpected guest service action on upgrade: %s", command)
		return nil
	}
	s.captureOrcaBeforeMaintenance(t.Context())
	s.requestWorkbenchRuntimeRestore()
	if got := s.runtimeRestore.pending; got != restoreRuntimeSessions|restoreRuntimeProxy {
		t.Errorf("unexpected queued work after unlock: %b", got)
	}
	if got := s.runnableRuntimeRestoreLocked(); got != restoreRuntimeSessions {
		t.Errorf("unexpected runnable work while paused: %b", got)
	}
	if retry, err := s.restoreWorkbenchRuntime(t.Context(), restoreRuntimeSessions); err != nil || retry != 0 {
		t.Fatalf("legacy terminals interfered with recovery: retry=%b err=%v", retry, err)
	}
	if err := s.resumeNetworkIntentAt(0); err != nil {
		t.Fatal(err)
	}
	if got := s.runnableRuntimeRestoreLocked(); got != restoreRuntimeSessions|restoreRuntimeProxy {
		t.Errorf("unexpected work after network resume: %b", got)
	}
	s.watchOrcaCodex()
	if got := s.orcaCodexBridgeView().State; got != "inactive" {
		t.Errorf("Orca watcher started in Codex Cage: %s", got)
	}
	for file, before := range saved {
		if after, err := os.ReadFile(file); err != nil || !bytes.Equal(before, after) {
			t.Errorf("legacy session changed on reopen: %v", err)
		}
	}
}

func TestCodexCagePublishesOnlyCodexAfterUpgrade(t *testing.T) {
	s := testServer(t)
	s.ready, s.codexOnly = true, true
	s.agentCLIs.poolsLoaded = true
	s.agentCLIs.pools = map[string]*agentAccountPool{
		"codex":    {Scheduling: agentScheduling{Mode: "manual"}},
		"opencode": {Scheduling: agentScheduling{Mode: "manual"}},
	}
	var published bool
	s.agentCLIs.runtimeHook = func(_ context.Context, command string, in, _ any) error {
		payload := in.(map[string]any)
		schedule := payload["schedule"].(agentLaunchSchedule)
		if command != "sync-auto-shims" || payload["codex_only"] != true || len(schedule.Agents) != 1 || schedule.Agents["codex"].Spec.ID != "codex" {
			t.Fatalf("unexpected guest publication: %s %#v", command, payload)
		}
		published = true
		return nil
	}
	s.publishAgentLaunchSchedule()
	if !published || s.agentCLIs.pools["opencode"] == nil {
		t.Fatal("lost the Codex launch schedule or the old host account pool")
	}
}
