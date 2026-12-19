package workbench

import (
	"encoding/json"
	"errors"
	"fmt"
	"os"
	"path/filepath"
	"time"
)

// Native requests can invoke effects outside the controller process. The
// journal therefore records the queue before a desktop window receives an
// item and records the terminal receipt afterwards. A request that was
// running when the controller disappeared is recovered as unknown and is
// never offered to a new window for replay.
const (
	agentNativeJournalVersion = 1
	agentNativeJournalName    = "agent-native-journal.json"
	agentNativeJournalLimit   = 32
	agentNativeJournalBytes   = 64 << 20
)

type agentNativeJournal struct {
	Version int                      `json:"version"`
	Items   []agentNativeJournalItem `json:"items"`
}

type agentNativeJournalItem struct {
	ID         string          `json:"id"`
	Connection string          `json:"connection_id"`
	Request    json.RawMessage `json:"request,omitempty"`
	Status     string          `json:"status"`
	Result     json.RawMessage `json:"result,omitempty"`
	Error      string          `json:"error,omitempty"`
	Created    time.Time       `json:"created"`
	Updated    time.Time       `json:"updated"`
}

func agentNativeJournalPath(profile string) string {
	return filepath.Join(profile, agentNativeJournalName)
}

func (q *agentNativeQueue) ensureLoadedLocked(profile string) error {
	if q.loaded && !q.journalDirty {
		return nil
	}
	if q.loaded && q.journalDirty {
		return q.persistLocked(profile)
	}
	// Test and embedded callers can seed an in-memory queue. Treat that as the
	// authoritative state rather than replacing it with an old journal.
	if len(q.items) > 0 {
		if q.journalDirty {
			if err := q.persistLocked(profile); err != nil {
				return err
			}
		}
		q.loaded = true
		return nil
	}
	if profile == "" {
		q.loaded = true
		return nil
	}
	b, err := os.ReadFile(agentNativeJournalPath(profile))
	if errors.Is(err, os.ErrNotExist) {
		q.loaded = true
		return nil
	}
	if err != nil {
		return err
	}
	var journal agentNativeJournal
	if err := json.Unmarshal(b, &journal); err != nil {
		return fmt.Errorf("decode native request journal: %w", err)
	}
	if journal.Version != agentNativeJournalVersion {
		return fmt.Errorf("unsupported native request journal version %d", journal.Version)
	}
	now := time.Now()
	q.items = make([]*agentNativeItem, 0, min(len(journal.Items), agentNativeJournalLimit))
	recoveredUnknown := false
	for _, saved := range journal.Items {
		if saved.ID == "" || saved.Connection == "" {
			continue
		}
		status := saved.Status
		if status == "running" {
			// The native bridge may have completed an external action immediately
			// before the controller died. Never replay it after a restart.
			status = "unknown"
			saved.Request = nil
			saved.Error = "Native action result is unknown because the controller restarted while the desktop action was running. Inspect the external effect before retrying."
			saved.Updated = now
			recoveredUnknown = true
		}
		if status != "pending" && status != "completed" && status != "failed" && status != "unknown" {
			status = "unknown"
			saved.Request = nil
			saved.Error = "Native action state was not recognized after controller restart. Inspect the external effect before retrying."
			saved.Updated = now
			recoveredUnknown = true
		}
		created := saved.Created
		if created.IsZero() {
			created = now
		}
		updated := saved.Updated
		if updated.IsZero() {
			updated = created
		}
		q.items = append(q.items, &agentNativeItem{
			ID: saved.ID, Connection: saved.Connection, Request: append(json.RawMessage(nil), saved.Request...),
			Status: status, Result: append(json.RawMessage(nil), saved.Result...), Error: saved.Error,
			created: created, updated: updated,
		})
		if len(q.items) == agentNativeJournalLimit {
			break
		}
	}
	q.loaded = true
	if recoveredUnknown {
		q.journalDirty = true
		if err := q.persistLocked(profile); err != nil {
			q.loaded = false
			return err
		}
	}
	return nil
}

func (q *agentNativeQueue) persistLocked(profile string) error {
	if profile == "" {
		q.journalDirty = false
		return nil
	}
	q.journalDirty = true
	items := make([]agentNativeJournalItem, 0, len(q.items))
	for _, item := range q.items {
		if item == nil || item.ID == "" {
			continue
		}
		items = append(items, agentNativeJournalItem{
			ID: item.ID, Connection: item.Connection, Request: append(json.RawMessage(nil), item.Request...),
			Status: item.Status, Result: append(json.RawMessage(nil), item.Result...), Error: item.Error,
			Created: item.created, Updated: item.updated,
		})
	}
	if len(items) > agentNativeJournalLimit {
		items = items[len(items)-agentNativeJournalLimit:]
	}
	for {
		data, err := json.Marshal(agentNativeJournal{Version: agentNativeJournalVersion, Items: items})
		if err != nil {
			return err
		}
		if len(data) <= agentNativeJournalBytes {
			err = writePrivate(agentNativeJournalPath(profile), agentNativeJournal{Version: agentNativeJournalVersion, Items: items})
			if err == nil {
				q.journalDirty = false
			}
			return err
		}
		// Completed receipts are useful for inspection but cannot be replayed.
		// Drop the oldest terminal receipt first to keep the journal bounded.
		removed := false
		for i, item := range items {
			if item.Status == "completed" || item.Status == "failed" || item.Status == "unknown" {
				items = append(items[:i], items[i+1:]...)
				removed = true
				break
			}
		}
		if !removed {
			return fmt.Errorf("native request journal exceeds %d bytes", agentNativeJournalBytes)
		}
	}
}
