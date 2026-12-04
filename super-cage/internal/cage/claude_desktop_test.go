package cage

import (
	"encoding/json"
	"errors"
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

func TestDesktopCallbackFocusAfterHandoff(t *testing.T) {
	node, err := exec.LookPath("node")
	if err != nil {
		t.Skip("node unavailable")
	}
	for _, identity := range []string{"cage", "cage-browser"} {
		for _, tc := range []struct {
			name, url, path, login string
			fail, parameter        bool
		}{
			{"callback", "claude://login?code=private-test-value", "/desktop-focus", "", false, false},
			{"failed-callback", "claude://login?code=private-test-value", "", "", true, false},
			{"codex-callback", "codex://login?code=private-test-value", "/desktop-focus", "", false, false},
			{"failed-codex-callback", "codex://login?code=private-test-value", "", "", true, false},
			{"web-link", "https://example.com/login", "/new", "", false, false},
			{"cli-login", "https://claude.ai/oauth/authorize?state=private-test-value", "/login-open", "1234567890abcdef", false, false},
			{"finish-cli-login", "--finish-login", "/login-finish", "1234567890abcdef", false, false},
			{"cli-login-argument", "https://claude.ai/oauth/authorize?state=private-test-value", "/login-open", strings.Repeat("a", 24), false, true},
			{"finish-cli-login-argument", "--finish-login", "/login-finish", strings.Repeat("a", 24), false, true},
		} {
			t.Run(identity+"/"+tc.name, func(t *testing.T) {
				dir := t.TempDir()
				type request struct{ Path, Auth, URL, Login, DesktopApp string }
				requests := make(chan request, 2)
				server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
					var body struct {
						URL        string `json:"url"`
						Login      string `json:"login"`
						DesktopApp string `json:"desktop_app"`
					}
					_ = json.NewDecoder(r.Body).Decode(&body)
					requests <- request{r.URL.Path, r.Header.Get("Authorization"), body.URL, body.Login, body.DesktopApp}
					w.Write([]byte(`{"ok":true}`))
				}))
				defer server.Close()
				config := filepath.Join(dir, "control.json")
				if err := os.WriteFile(config, []byte(`{"token":"test-only"}`), 0600); err != nil {
					t.Fatal(err)
				}
				// Preserve the production shell flow; sudo only substitutes the two
				// guest identities and the app. Node performs the real HTTP request.
				open := "#!/bin/sh\nset -eu\n[ \"$#\" -eq 0 ]\nIFS= read -r url\n[ \"$url\" = \"$CALLBACK_URL\" ]\nexit \"$CALLBACK_EXIT\"\n"
				if err := os.WriteFile(filepath.Join(dir, "cage-chatgpt-open"), []byte(open), 0755); err != nil {
					t.Fatal(err)
				}
				sudo := `#!/bin/sh
if [ "$1" = -n ]; then
  shift 3
  exec "$@"
fi
shift
user=$1
shift
if [ "$user" = cage ]; then exit "$CALLBACK_EXIT"; fi
if [ "$TEST_IDENTITY" = cage-browser ]; then echo 'sudo denied' >&2; exit 1; fi
shift
exec "$TEST_NODE" "$@"
`
				if err := os.WriteFile(filepath.Join(dir, "sudo"), []byte(sudo), 0755); err != nil {
					t.Fatal(err)
				}
				if err := os.WriteFile(filepath.Join(dir, "id"), []byte("#!/bin/sh\nprintf '%s\\n' \"$TEST_IDENTITY\"\n"), 0755); err != nil {
					t.Fatal(err)
				}
				script := strings.ReplaceAll(guestOpen, "/etc/claude-cage/browser-control.json", config)
				script = strings.ReplaceAll(script, "http://127.0.0.1:18500", server.URL)
				script = strings.ReplaceAll(script, "/usr/bin/node", "\"$TEST_NODE\"")
				script = strings.ReplaceAll(script, "/usr/local/bin/cage-chatgpt-open", filepath.Join(dir, "cage-chatgpt-open"))
				code := "0"
				if tc.fail {
					code = "1"
				}
				args := []string{"-c", script, "open"}
				login := tc.login
				if tc.parameter {
					args = append(args, "--login-id", tc.login)
					login = ""
				}
				args = append(args, tc.url)
				cmd := exec.Command("sh", args...)
				cmd.Env = append(os.Environ(), "PATH="+dir+":"+os.Getenv("PATH"), "TEST_NODE="+node, "TEST_IDENTITY="+identity, "CALLBACK_EXIT="+code, "CALLBACK_URL="+tc.url, "CAGE_CLAUDE_LOGIN="+login)
				out, err := cmd.CombinedOutput()
				if tc.fail {
					if err == nil {
						t.Fatal("failed handoff reported success")
					}
					select {
					case r := <-requests:
						t.Fatalf("failed handoff emitted focus: %+v", r)
					default:
					}
					return
				}
				if err != nil {
					t.Fatalf("%v: %s", err, out)
				}
				select {
				case r := <-requests:
					wantURL := ""
					if tc.path == "/new" || tc.path == "/login-open" {
						wantURL = tc.url
					}
					wantApp := ""
					if strings.HasPrefix(tc.url, "codex://") {
						wantApp = "chatgpt"
					}
					if r.Path != tc.path || r.Auth != "Bearer test-only" || r.URL != wantURL || r.Login != tc.login || r.DesktopApp != wantApp {
						t.Fatalf("unexpected request: %+v", r)
					}
				default:
					t.Fatal("handoff notification missing")
				}
			})
		}
	}
}

func TestTailnetBrowserOpenPassesOnlyReturnSignal(t *testing.T) {
	bin := t.TempDir()
	helper := filepath.Join(bin, "return-helper")
	if err := os.WriteFile(helper, []byte("#!/bin/sh\nprintf '%s\\n' \"$@\""), 0755); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(bin, "sudo"), []byte("#!/bin/sh\nshift 4\nexec \"$@\""), 0755); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(bin, "id"), []byte("#!/bin/sh\nprintf '%s' \"$TEST_IDENTITY\""), 0755); err != nil {
		t.Fatal(err)
	}
	script := strings.ReplaceAll(guestOpen, "/usr/local/bin/cage-tailnet", helper)
	for _, identity := range []string{"cage", "cage-browser"} {
		cmd := exec.Command("sh", "-c", script, "open", "tailscale://return?code=private-fixture")
		cmd.Env = append(os.Environ(), "PATH="+bin+":/usr/bin:/bin", "TEST_IDENTITY="+identity)
		if out, err := cmd.CombinedOutput(); err != nil || string(out) != "--browser-return\n" {
			t.Fatalf("unexpected handoff for %s: %q %v", identity, out, err)
		}
	}
}

func TestClaudeDesktopInstallerRejectsUntrustedKey(t *testing.T) {
	dir := t.TempDir()
	commands := map[string]string{
		"sudo":      "#!/bin/sh\nif [ \"$1\" = env ]; then exec \"$@\"; fi\necho blocked-privileged-operation >&2; exit 97\n",
		"apt-get":   "#!/bin/sh\nprintf '%s\\n' \"$*\" >> \"$HOME/apt-requests\"\n",
		"systemctl": "#!/bin/sh\nexit 3\n",
		"flock":     "#!/bin/sh\nexit 0\n",
		"dpkg":      "#!/bin/sh\necho arm64\n",
		"curl":      "#!/bin/sh\nexit 0\n",
		"gpg":       "#!/bin/sh\necho 'fpr:::::::::UNTRUSTEDKEY:'\n",
	}
	for name, body := range commands {
		if err := os.WriteFile(filepath.Join(dir, name), []byte(body), 0755); err != nil {
			t.Fatal(err)
		}
	}
	cmd := exec.Command("bash", "-s")
	cmd.Stdin = strings.NewReader(ClaudeDesktopInstallScript())
	cmd.Env = append(os.Environ(), "HOME="+dir, "PATH="+dir+":"+os.Getenv("PATH"))
	out, err := cmd.CombinedOutput()
	if err == nil || !strings.Contains(string(out), "signing key did not match") {
		t.Fatalf("untrusted key was not rejected: %v %s", err, out)
	}
	requests, _ := os.ReadFile(filepath.Join(dir, "apt-requests"))
	if strings.Contains(string(requests), "claude-desktop") {
		t.Fatal("desktop package requested before source authentication")
	}
}

func TestClaudeDesktopScriptsParse(t *testing.T) {
	for name, script := range map[string]string{
		"claude-install": ClaudeDesktopInstallScript(), "claude-provision": ClaudeDesktopProvisionScript(), "claude-open": claudeDesktopOpen,
		"chatgpt-install": ChatGPTDesktopInstallScript(), "chatgpt-update": ChatGPTDesktopUpdateScript(), "chatgpt-provision": ChatGPTDesktopProvisionScript(), "chatgpt-open": chatgptDesktopOpen,
		"session": desktopSession, "start": desktopStart, "browser-open": guestOpen,
	} {
		t.Run(name, func(t *testing.T) {
			cmd := exec.Command("bash", "-n")
			cmd.Stdin = strings.NewReader(script)
			if out, err := cmd.CombinedOutput(); err != nil {
				t.Fatalf("%v: %s", err, out)
			}
		})
	}
}

func TestChatGPTUpdateKeepsRunningAppWhenAPTRefreshFails(t *testing.T) {
	dir := t.TempDir()
	log := filepath.Join(dir, "commands")
	const sudo = `#!/bin/sh
printf '%s\n' "$*" >> "$COMMAND_LOG"
case "$*" in *'APT::Update::Error-Mode=any update') exit 100 ;; esac
exit 0
`
	if err := os.WriteFile(filepath.Join(dir, "sudo"), []byte(sudo), 0755); err != nil {
		t.Fatal(err)
	}
	cmd := exec.Command("bash", "-s")
	cmd.Stdin = strings.NewReader(ChatGPTDesktopUpdateScript())
	cmd.Env = append(os.Environ(), "PATH="+dir+":"+os.Getenv("PATH"), "COMMAND_LOG="+log, "CAGE_APT_CONFIG=/dev/null")
	var exitErr *exec.ExitError
	if out, err := cmd.CombinedOutput(); !errors.As(err, &exitErr) || exitErr.ExitCode() != 100 {
		t.Fatalf("APT refresh failure did not stop the update: %v %s", err, out)
	}
	commands, err := os.ReadFile(log)
	if err != nil {
		t.Fatal(err)
	}
	if strings.Count(string(commands), "\n") != 1 || !strings.Contains(string(commands), "APT::Update::Error-Mode=any update") {
		t.Fatalf("update executed other commands after the failed refresh: %s", commands)
	}
}

func TestDesktopStartLeavesOtherApplicationRunning(t *testing.T) {
	dir := t.TempDir()
	systemctl := `#!/bin/sh
test "$*" = "is-active $OTHER_UNIT" || exit 99
printf '%s\n' "$OTHER_STATE"
`
	if err := os.WriteFile(filepath.Join(dir, "systemctl"), []byte(systemctl), 0755); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(dir, "sudo"), []byte("#!/bin/sh\necho unexpected-sudo >&2\nexit 99\n"), 0755); err != nil {
		t.Fatal(err)
	}
	for _, apps := range []struct{ app, otherUnit, otherName string }{
		{"claude", "cage-chatgpt-desktop.service", "ChatGPT"},
		{"chatgpt", "cage-claude-desktop.service", "Claude Desktop"},
	} {
		for _, state := range []string{"active", "activating", "deactivating"} {
			t.Run(apps.app+"/"+state, func(t *testing.T) {
				cmd := exec.Command("bash", "-c", desktopStart, "desktop-start", apps.app)
				cmd.Env = append(os.Environ(), "HOME="+dir, "PATH="+dir+":"+os.Getenv("PATH"), "OTHER_UNIT="+apps.otherUnit, "OTHER_STATE="+state)
				out, err := cmd.CombinedOutput()
				if err == nil || !strings.Contains(string(out), "请先关闭 "+apps.otherName) || strings.Contains(string(out), "unexpected-sudo") {
					t.Fatalf("start allowed while the other application owns the display: %v %s", err, out)
				}
			})
		}
	}
}
