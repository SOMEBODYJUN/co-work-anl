package workbench

import (
	"encoding/json"
	"net/http"
	"strings"
	"sync"
	"time"
)

type agentNativeItem struct {
	ID         string          `json:"id"`
	Connection string          `json:"connection_id"`
	Request    json.RawMessage `json:"request,omitempty"`
	Status     string          `json:"status"`
	Result     json.RawMessage `json:"result,omitempty"`
	Error      string          `json:"error,omitempty"`
	created    time.Time
	updated    time.Time
}
type agentNativeWindowProof struct {
	until      time.Time
	connection string
}

type agentNativeQueue struct {
	mu           sync.Mutex
	items        []*agentNativeItem
	windows      map[string]agentNativeWindowProof
	loaded       bool
	journalDirty bool
}

const agentNativeRunningLease = 15 * time.Minute

// This queue belongs to the window listener, not the selected workload. It
// invokes the exact installed native bridge, including its platform checks.
func (s *Server) agentNativeRoutes(mux routeRegistrar) {
	mux.HandleFunc("GET /api/agent/native", s.agentNative)
	mux.HandleFunc("POST /api/agent/native", s.agentNative)
	mux.HandleFunc("POST /api/agent/native/window", s.agentNativeWindow)
	mux.HandleFunc("GET /api/agent/native/{id}", s.agentNative)
	mux.HandleFunc("POST /api/agent/native/{id}/complete", s.agentNative)
	mux.HandleFunc("POST /api/agent/native/{id}/abandon", s.agentNative)
}

func (s *Server) agentNative(w http.ResponseWriter, r *http.Request) {
	q := &s.agentNativeQueue
	id := r.PathValue("id")
	if r.Method == "POST" && id == "" {
		if !s.hasTrustedView(r) {
			http.Error(w, "Native submission requires the local launcher", 403)
			return
		}
		var in struct {
			Request    json.RawMessage `json:"request"`
			Connection string          `json:"connection_id"`
		}
		if !readJSON(w, r, &in, 12<<20) {
			return
		}
		var request map[string]json.RawMessage
		if json.Unmarshal(in.Request, &request) != nil || request == nil || in.Connection == "" {
			http.Error(w, "Native request and explicit connection_id required", 400)
			return
		}
		var action string
		_ = json.Unmarshal(request["action"], &action)
		if action == "" {
			http.Error(w, "Native action required", 400)
			return
		}
		// Default deny: only what agentNativeAccess lists is queued.
		if refusal := agentNativeRefusal(request); refusal != "" {
			http.Error(w, refusal, http.StatusForbidden)
			return
		}
		if s.remote != nil && s.remote.context().ConnectionID != in.Connection {
			http.Error(w, "Connection changed", 409)
			return
		}
		q.mu.Lock()
		defer q.mu.Unlock()
		if err := q.ensureLoadedLocked(s.profile); err != nil {
			http.Error(w, "Native request journal is unavailable; inspect state before retrying", http.StatusServiceUnavailable)
			return
		}
		now := time.Now()
		kept := q.items[:0]
		for _, item := range q.items {
			if item.Status == "pending" && now.Sub(item.created) > 2*time.Minute {
				item.Status = "failed"
				item.Error = "Desktop did not claim this request in time. No native action was executed."
				item.Request = nil
			}
			if item.Status == "running" && !item.updated.IsZero() && now.Sub(item.updated) > agentNativeRunningLease {
				item.Status = "unknown"
				item.Error = "Native action result is unknown because the desktop window stopped reporting progress. Inspect the external effect before retrying."
				item.Request = nil
				item.updated = now
			}
			if now.Sub(item.created) < 30*time.Minute {
				kept = append(kept, item)
			}
		}
		q.items = kept
		if len(q.items) >= 32 {
			for i, item := range q.items {
				if item.Status == "completed" || item.Status == "failed" {
					q.items = append(q.items[:i], q.items[i+1:]...)
					break
				}
			}
		}
		if len(q.items) >= 32 {
			http.Error(w, "Read or finish outstanding native requests before submitting more", 409)
			return
		}
		item := &agentNativeItem{ID: randomToken()[:24], Request: append(json.RawMessage(nil), in.Request...), Connection: in.Connection, Status: "pending", created: now, updated: now}
		q.items = append(q.items, item)
		if err := q.persistLocked(s.profile); err != nil {
			q.items = q.items[:len(q.items)-1]
			http.Error(w, "Native request could not be durably queued; no action was executed", http.StatusServiceUnavailable)
			return
		}
		w.WriteHeader(http.StatusAccepted)
		jsonReply(w, item)
		return
	}
	q.mu.Lock()
	defer q.mu.Unlock()
	if err := q.ensureLoadedLocked(s.profile); err != nil {
		http.Error(w, "Native request journal is unavailable; inspect state before retrying", http.StatusServiceUnavailable)
		return
	}
	if (r.Method == "GET" && id == "") || r.Method == "POST" {
		proof, ok := q.windows[r.Header.Get("X-Cage-Agent-Window")]
		if !ok || time.Now().After(proof.until) {
			http.Error(w, "Native window proof required", 403)
			return
		}
		if proof.connection != "" && proof.connection != requestConnection(r) {
			http.Error(w, "Native window connection changed", http.StatusConflict)
			return
		}
	}
	if r.Method == "GET" && id == "" {
		if r.URL.Query().Get("consumer") != "window" {
			http.Error(w, "Window consumer required", 400)
			return
		}
		dirty := false
		for _, item := range q.items {
			if item.Status == "pending" && item.Connection == requestConnection(r) {
				if time.Since(item.created) > 2*time.Minute {
					item.Status = "failed"
					item.Error = "Desktop did not claim this request in time. No native action was executed."
					item.Request = nil
					dirty = true
					continue
				}
				item.Status = "running"
				item.updated = time.Now()
				if err := q.persistLocked(s.profile); err != nil {
					item.Status = "pending"
					http.Error(w, "Native request could not be durably claimed; retry the same request", http.StatusServiceUnavailable)
					return
				}
				jsonReply(w, item)
				return
			}
		}
		if dirty {
			if err := q.persistLocked(s.profile); err != nil {
				http.Error(w, "Native request state could not be durably recorded; inspect before retrying", http.StatusServiceUnavailable)
				return
			}
		}
		jsonReply(w, map[string]any{})
		return
	}
	for _, item := range q.items {
		if item.ID == id {
			if r.Method == "POST" && item.Connection != requestConnection(r) {
				http.Error(w, "Native request belongs to another window connection", http.StatusConflict)
				return
			}
			dirty := false
			if item.Status == "pending" && time.Since(item.created) > 2*time.Minute {
				item.Status = "failed"
				item.Error = "Desktop did not claim this request in time. No native action was executed."
				item.Request = nil
				dirty = true
			}
			if item.Status == "running" && !item.updated.IsZero() && time.Since(item.updated) > agentNativeRunningLease {
				item.Status = "unknown"
				item.Error = "Native action result is unknown because the desktop window stopped reporting progress. Inspect the external effect before retrying."
				item.Request = nil
				item.updated = time.Now()
				dirty = true
			}
			if r.Method == "POST" && strings.HasSuffix(r.URL.Path, "/abandon") {
				if item.Status == "pending" || item.Status == "running" {
					item.Status = "unknown"
					item.Error = "Desktop window stopped before the native action was confirmed. Inspect the external effect before retrying."
					item.Request = nil
					item.updated = time.Now()
					dirty = true
				}
				if dirty {
					if err := q.persistLocked(s.profile); err != nil {
						http.Error(w, "Native action state could not be durably recorded; inspect before retrying", http.StatusServiceUnavailable)
						return
					}
				}
				jsonReply(w, map[string]bool{"ok": true})
				return
			}
			if r.Method == "POST" {
				if item.Status == "completed" || item.Status == "failed" || item.Status == "unknown" {
					if dirty {
						if err := q.persistLocked(s.profile); err != nil {
							http.Error(w, "Native action state could not be durably recorded; inspect before retrying", http.StatusServiceUnavailable)
							return
						}
					}
					jsonReply(w, map[string]bool{"ok": true})
					return
				}
				if item.Status != "running" {
					http.Error(w, "Native request was not claimed", 409)
					return
				}
				var in struct {
					Result json.RawMessage `json:"result"`
					Error  string          `json:"error"`
				}
				if !readJSON(w, r, &in, 30<<20) {
					return
				}
				item.Result = in.Result
				item.Error = in.Error
				item.Request = nil
				item.Status = "completed"
				if in.Error != "" {
					item.Status = "failed"
				}
				item.updated = time.Now()
				if err := q.persistLocked(s.profile); err != nil {
					http.Error(w, "Native action result could not be durably recorded; inspect before retrying", http.StatusServiceUnavailable)
					return
				}
				jsonReply(w, map[string]bool{"ok": true})
				return
			}
			if !s.hasTrustedView(r) {
				http.Error(w, "Native results require the local launcher", 403)
				return
			}
			if dirty {
				if err := q.persistLocked(s.profile); err != nil {
					http.Error(w, "Native action state could not be durably recorded; inspect before retrying", http.StatusServiceUnavailable)
					return
				}
			}
			jsonReply(w, item)
			return
		}
	}
	http.Error(w, "Native request unavailable; inspect state before repeating it", 410)
}

func (s *Server) agentNativeWindow(w http.ResponseWriter, r *http.Request) {
	var in struct {
		Ticket string `json:"ticket"`
	}
	if !readJSON(w, r, &in) {
		return
	}
	if !s.consumeTicket(in.Ticket) {
		http.Error(w, "A fresh native launch ticket is required", 403)
		return
	}
	q := &s.agentNativeQueue
	q.mu.Lock()
	defer q.mu.Unlock()
	if q.windows == nil {
		q.windows = map[string]agentNativeWindowProof{}
	}
	now := time.Now()
	for proof, grant := range q.windows {
		if now.After(grant.until) {
			delete(q.windows, proof)
		}
	}
	if len(q.windows) >= 64 {
		var oldest string
		var earliest time.Time
		for proof, grant := range q.windows {
			if oldest == "" || grant.until.Before(earliest) {
				oldest, earliest = proof, grant.until
			}
		}
		delete(q.windows, oldest)
	}
	proof := randomToken()
	q.windows[proof] = agentNativeWindowProof{until: now.Add(12 * time.Hour), connection: requestConnection(r)}
	jsonReply(w, map[string]string{"window_proof": proof})
}
