package workbench

import (
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"
)

func TestFirefoxDisplayRequiresTrustedLocalWorkbench(t *testing.T) {
	s := testServer(t)
	for _, endpoint := range []struct {
		method string
		path   string
	}{
		{http.MethodGet, "/api/firefox"},
		{http.MethodGet, "/api/firefox/vnc-credentials"},
		{http.MethodGet, "/api/firefox/vnc"},
		{http.MethodPost, "/api/firefox/install"},
		{http.MethodPost, "/api/firefox/codex-device"},
	} {
		for _, mode := range []string{"untrusted", "remote", "agent"} {
			t.Run(endpoint.path+"/"+mode, func(t *testing.T) {
				r := httptest.NewRequest(endpoint.method, s.origin+endpoint.path, strings.NewReader(`{}`))
				r.Header.Set("Origin", s.origin)
				r.Header.Set("Content-Type", "application/json")
				r.AddCookie(&http.Cookie{Name: s.cookieName(), Value: s.session})
				if mode != "untrusted" {
					r.AddCookie(&http.Cookie{Name: s.cookieName() + "-desktop", Value: trustedViewProof(s.token)})
				}
				if mode == "remote" {
					r.Header.Set("X-Cage-Remote-Client", "1")
				}
				if mode == "agent" {
					r.Header.Set(agentRequestHeader, "1")
				}
				w := httptest.NewRecorder()
				s.handler().ServeHTTP(w, r)
				if w.Code != http.StatusForbidden {
					t.Fatalf("got HTTP %d: %s", w.Code, w.Body.String())
				}
			})
		}
	}
}
