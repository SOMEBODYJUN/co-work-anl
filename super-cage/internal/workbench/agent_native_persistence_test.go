package workbench

import (
	"encoding/json"
	"os"
	"path/filepath"
	"strings"
	"testing"
	"time"
)

func TestAgentNativeJournalRecoversRunningAsUnknown(t *testing.T) {
	profile := t.TempDir()
	now := time.Now().Add(-time.Minute)
	original := &agentNativeItem{
		ID: "native-running", Connection: "local", Request: json.RawMessage(`{"action":"chooseFolder"}`),
		Status: "running", created: now, updated: now,
	}
	q := agentNativeQueue{items: []*agentNativeItem{original}}
	if err := q.persistLocked(profile); err != nil {
		t.Fatal(err)
	}

	restarted := agentNativeQueue{}
	if err := restarted.ensureLoadedLocked(profile); err != nil {
		t.Fatal(err)
	}
	if len(restarted.items) != 1 || restarted.items[0].Status != "unknown" {
		t.Fatalf("running request was replayable after restart: %+v", restarted.items)
	}
	if len(restarted.items[0].Request) != 0 || !strings.Contains(restarted.items[0].Error, "restarted") {
		t.Fatalf("restart recovery did not discard the action request: %+v", restarted.items[0])
	}
	b, err := os.ReadFile(filepath.Join(profile, agentNativeJournalName))
	if err != nil {
		t.Fatal(err)
	}
	if strings.Contains(string(b), `"status":"running"`) {
		t.Fatal("journal still exposed a replayable running action")
	}
}

func TestAgentNativeJournalKeepsPendingAndTerminalReceiptsBounded(t *testing.T) {
	profile := t.TempDir()
	now := time.Now()
	items := make([]*agentNativeItem, 0, agentNativeJournalLimit+4)
	for i := 0; i < agentNativeJournalLimit+4; i++ {
		status := "completed"
		request := json.RawMessage(nil)
		if i == agentNativeJournalLimit+3 {
			status = "pending"
			request = json.RawMessage(`{"action":"chooseFolder"}`)
		}
		items = append(items, &agentNativeItem{ID: "native-" + string(rune('a'+i)), Connection: "local", Request: request, Status: status, created: now, updated: now})
	}
	q := agentNativeQueue{items: items}
	if err := q.persistLocked(profile); err != nil {
		t.Fatal(err)
	}
	restarted := agentNativeQueue{}
	if err := restarted.ensureLoadedLocked(profile); err != nil {
		t.Fatal(err)
	}
	if len(restarted.items) > agentNativeJournalLimit {
		t.Fatalf("journal exceeded bounded item count: %d", len(restarted.items))
	}
	foundPending := false
	for _, item := range restarted.items {
		foundPending = foundPending || item.Status == "pending"
	}
	if !foundPending {
		t.Fatal("pending native request was dropped from the durable journal")
	}
}
