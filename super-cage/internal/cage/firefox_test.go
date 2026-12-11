package cage

import (
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

func TestFirefoxAuthorizationControlKeepsBrowserAndCallbackSeparate(t *testing.T) {
	dir := t.TempDir()
	launcher := filepath.Join(dir, "browser")
	callback := filepath.Join(dir, "callback")
	marker := filepath.Join(dir, "call")
	for path, program := range map[string]string{
		launcher: `#!/bin/sh
test "$#" -eq 2 && test "$1" = --new-tab || exit 7
printf '%s' "$2" > "$TEST_FIREFOX_CALL"
`,
		callback: `#!/bin/sh
test "$#" -eq 1 || exit 7
printf '%s' "$1" > "$TEST_FIREFOX_CALL"
`,
	} {
		if err := os.WriteFile(path, []byte(program), 0755); err != nil {
			t.Fatal(err)
		}
	}
	control := strings.NewReplacer("/usr/bin/timeout 12 /usr/bin/firefox-esr", `"$TEST_FIREFOX_BROWSER"`, "/usr/local/bin/cage-open", `"$TEST_FIREFOX_RETURN"`).Replace(firefoxControl)
	for _, tc := range []struct {
		name, action, url string
		pass              bool
	}{
		{"OpenAI", "oauth", "https://auth.openai.com/oauth/authorize?state=fixture&client_id=test", true},
		{"Google", "oauth", "https://accounts.google.com/o/oauth2/v2/auth?state=fixture", true},
		{"suffix", "oauth", "https://auth.openai.com.example.com/", false},
		{"userinfo", "oauth", "https://auth.openai.com@example.com/", false},
		{"http", "oauth", "http://auth.openai.com/", false},
		{"port", "oauth", "https://auth.openai.com:9443/", false},
		{"oversize", "oauth", "https://auth.openai.com/" + strings.Repeat("x", 8192), false},
		{"callback", "return", "codex://login?code=code&state=fixture", true},
		{"wrong-callback", "return", "https://auth.openai.com/?code=test", false},
	} {
		t.Run(tc.name, func(t *testing.T) {
			_ = os.Remove(marker)
			cmd := exec.Command("bash", "-c", control, "control", tc.action)
			cmd.Stdin = strings.NewReader(tc.url + "\n")
			cmd.Env = append(os.Environ(), "TEST_FIREFOX_BROWSER="+launcher, "TEST_FIREFOX_RETURN="+callback, "TEST_FIREFOX_CALL="+marker)
			output, err := cmd.CombinedOutput()
			if (err == nil) != tc.pass || tc.pass && tc.action == "oauth" && string(output) != "ok\n" {
				t.Fatalf("unexpected status %v, message %q", err, output)
			}
			got, readErr := os.ReadFile(marker)
			if tc.pass && (readErr != nil || string(got) != tc.url) || !tc.pass && !os.IsNotExist(readErr) {
				t.Fatalf("authorization was not forwarded exactly once as expected: %q %v", got, readErr)
			}
		})
	}
}
