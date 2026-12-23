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
		{http.MethodPost, "/api/firefox/download"},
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

func TestFirefoxCodexAuthorizationURL(t *testing.T) {
	for _, address := range []string{
		"https://auth.openai.com:443/oauth/authorize?state=private-fixture%2B42",
		"https://chatgpt.com/api/auth/signin/openai/?next=%2Fcodex",
		"https://platform.openai.com/auth/login",
	} {
		if !firefoxCodexAuthorizationURL(address) {
			t.Errorf("rejected valid authorization URL %q", address)
		}
	}
	for _, address := range []string{
		"http://auth.openai.com/oauth/authorize",
		"https://auth.openai.com.evil.test/oauth/authorize",
		"https://user@auth.openai.com/oauth/authorize",
		"https://auth.openai.com:8443/oauth/authorize",
		"https://auth.openai.com/oauth/authorize\n",
		"https://chatgpt.com/c/123?next=/auth/login",
		"https://platform.openai.com/docs",
	} {
		if firefoxCodexAuthorizationURL(address) {
			t.Errorf("accepted invalid authorization URL %q", address)
		}
	}
}
