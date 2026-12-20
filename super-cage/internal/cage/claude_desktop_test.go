package cage

import (
	"encoding/json"
	"net/http"
	"net/http/httptest"
	"os"
	"os/exec"
	"path/filepath"
	"strconv"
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
			fail, parameter, app   bool
		}{
			{"codex-callback", "codex://login?code=private-test-value", "/desktop-focus", "", false, false, false},
			{"failed-codex-callback", "codex://login?code=private-test-value", "", "", true, false, false},
			{"firefox-callback", "codex://login?code=private-test-value%2B42&state=local", "/desktop-focus", "", false, false, false},
			{"failed-firefox-callback", "codex://login?code=private-test-value", "/desktop-focus", "", true, false, false},
			{"closed-firefox-callback", "codex://login?code=private-test-value", "/desktop-focus", "", true, false, false},
			{"codex-device-login", "--codex-device-login", "/desktop-focus", "", false, false, false},
			{"codex-device-unavailable", "--codex-device-login", "/desktop-focus", "", true, false, false},
			{"web-link", "https://example.com/login", "/new", "", false, false, false},
			{"chatgpt-web-link", "https://chatgpt.com/help", "/new", "", false, false, true},
			{"chatgpt-conversation", "https://chatgpt.com/c/123?next=/auth/login", "/new", "", false, false, true},
			{"chatgpt-other-path", "https://chatgpt.com/auth/login-help", "/new", "", false, false, true},
			{"chatgpt-platform-docs", "https://platform.openai.com/docs", "/new", "", false, false, true},
			{"chatgpt-firefox-login", "https://auth.openai.com/oauth/authorize?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-missing-context", "https://auth.openai.com/oauth/authorize?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"codex-authorization-stdin", "https://auth.openai.com:443/oauth/authorize?state=private-test-value%2B42&redirect_uri=http%3A%2F%2Flocalhost", "", "", false, false, false},
			{"chatgpt-firefox-gio-login", "https://auth.openai.com/oauth/authorize?state=private-test-value%2B%23&redirect_uri=codex%3A%2F%2Flogin", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-gio-google", "https://accounts.google.com/o/oauth2/v2/auth?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-gio-http", "http://chatgpt.com/auth/login?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-gio-help", "https://chatgpt.com/help", "/new", "", false, false, true},
			{"chatgpt-firefox-default-port", "https://AUTH.OPENAI.COM:443/oauth/authorize?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-web-login", "https://CHATGPT.COM:443/auth/login/?state=private-test-value&next=%2Fcodex", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-web-signin", "https://chatgpt.com/api/auth/signin?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-web-provider", "https://chatgpt.com/api/auth/signin/openai?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-platform", "https://platform.openai.com/auth/login#private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-web-http", "http://chatgpt.com/auth/login?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-web-port", "https://platform.openai.com:8443/auth/login?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-userinfo", "https://example@chatgpt.com/auth/login?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-partial-line", "https://auth.openai.com/login\n?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-activating", "https://accounts.google.com/o/oauth2/v2/auth?state=private-test-value", "/desktop-focus", "", false, false, true},
			{"chatgpt-firefox-unavailable", "https://auth.openai.com/oauth/authorize?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-no-status", "https://auth.openai.com/oauth/authorize?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-stopping", "https://accounts.google.com/o/oauth2/v2/auth?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-http", "http://auth.openai.com/oauth/authorize?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"chatgpt-firefox-wrong-port", "https://accounts.google.com:8443/o/oauth2/v2/auth?state=private-test-value", "/desktop-focus", "", true, false, true},
			{"cli-login-argument", "https://auth.openai.com/oauth/authorize?state=private-test-value", "/login-open", strings.Repeat("a", 24), false, true, false},
			{"finish-cli-login-argument", "--finish-login", "/login-finish", strings.Repeat("a", 24), false, true, false},
		} {
			viaGIO := strings.Contains(tc.name, "-gio-")
			if viaGIO && identity != "cage" {
				continue // Only the desktop application runs in this session.
			}
			t.Run(identity+"/"+tc.name, func(t *testing.T) {
				viaAuthorizationStdin := tc.name == "codex-authorization-stdin"
				dir := t.TempDir()
				type request struct {
					Path, Auth, URL, Login, DesktopApp string
					RetryLogin, DeviceLogin            bool
				}
				requests := make(chan request, 2)
				server := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
					var body struct {
						URL         string `json:"url"`
						Login       string `json:"login"`
						DesktopApp  string `json:"desktop_app"`
						RetryLogin  bool   `json:"retry_login"`
						DeviceLogin bool   `json:"device_login"`
					}
					_ = json.NewDecoder(r.Body).Decode(&body)
					requests <- request{r.URL.Path, r.Header.Get("Authorization"), body.URL, body.Login, body.DesktopApp, body.RetryLogin, body.DeviceLogin}
					w.Write([]byte(`{"ok":true}`))
				}))
				defer server.Close()
				config := filepath.Join(dir, "control.json")
				if err := os.WriteFile(config, []byte(`{"token":"test-only"}`), 0600); err != nil {
					t.Fatal(err)
				}
				if strings.HasPrefix(tc.url, "codex://") {
					prepareChatGPTCallback(t, dir)
				}
				// Use the socket listener's actual URL check. Only stand in for
				// Firefox itself, so the desktop and listener must agree on routes.
				receiver := strings.NewReplacer("/run/cage-firefox", dir,
					"/usr/bin/firefox-esr", `"$HOME/firefox"`).Replace(firefoxControl)
				launcher := `#!/bin/sh
test "$#" -eq 2 && test "$1" = --new-tab && test "$2" = "$CALLBACK_URL" && test "$FIREFOX_UNAVAILABLE" = false
`
				for name, body := range map[string]string{"firefox": launcher, "control": receiver} {
					if err := os.WriteFile(filepath.Join(dir, name), []byte(body), 0700); err != nil {
						t.Fatal(err)
					}
				}
				sudo := `#!/bin/sh
if [ "$1" = -n ]; then
  if [ "$2" = systemctl ]; then shift; exec "$@"; fi
  if [ "$3" = cage-firefox ]; then
    test "$*" = '-n -u cage-firefox /usr/local/bin/cage-firefox-control open' || exit 1
    exec "$HOME/control" oauth
  fi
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
				runtime := ""
				if tc.app || tc.url == "--codex-device-login" || viaAuthorizationStdin {
					runtime = filepath.Join(dir, "cage-runtime")
					if err := os.Symlink(dir, runtime); err != nil {
						t.Fatal(err)
					}
					systemctl := `#!/bin/sh
case "$*" in
  'is-active cage-chatgpt-desktop.service')
    if [ "$TEST_CASE" = chatgpt-firefox-activating ]; then echo activating; exit 3; fi
    if [ "$TEST_CASE" = chatgpt-firefox-no-status ]; then exit 1; fi
    if [ "$TEST_CASE" = chatgpt-firefox-stopping ]; then echo deactivating; exit 3; fi
    echo active
    ;;
  'start cage-firefox.service') touch "$HOME/firefox-started" ;;
  *) exit 1 ;;
esac
`
					if err := os.WriteFile(filepath.Join(dir, "systemctl"), []byte(systemctl), 0755); err != nil {
						t.Fatal(err)
					}
					script = strings.ReplaceAll(script, "/run/cage-desktop", dir)
				}
				code := "0"
				if tc.fail {
					code = "1"
				}
				args := []string{"-c", script, "open"}
				if tc.parameter {
					args = append(args, "--login-id", tc.login)
				}
				args = append(args, tc.url)
				cmd := exec.Command("sh", args...)
				if viaAuthorizationStdin {
					cmd = exec.Command("sh", "-c", script, "open", "--codex-authorization")
					cmd.Stdin = strings.NewReader(tc.url + "\n")
				}
				if strings.HasSuffix(tc.name, "firefox-callback") {
					// Feed the real return handler as the socket service would.
					opener := filepath.Join(dir, "cage-open")
					if err := os.WriteFile(opener, []byte(script), 0700); err != nil {
						t.Fatal(err)
					}
					control := strings.Replace(firefoxControl, "/usr/local/bin/cage-open", opener, 1)
					cmd = exec.Command("bash", "-c", control, "control", "return")
					cmd.Stdin = strings.NewReader(tc.url + "\n")
				}
				env := append(os.Environ(), "PATH="+dir+":"+os.Getenv("PATH"), "TEST_NODE="+node, "TEST_IDENTITY="+identity, "CALLBACK_EXIT="+code, "CALLBACK_URL="+tc.url, "XDG_RUNTIME_DIR="+runtime, "HOME="+dir, "TMPDIR="+dir)
				if tc.name == "chatgpt-firefox-missing-context" {
					env = append(env, "XDG_RUNTIME_DIR=", "XDG_CURRENT_DESKTOP=")
				} else if identity == "cage" && tc.app {
					// The real desktop launches the opener via client_runtime.
					// Both paths are aliases by the time the app sees them.
					opener := filepath.Join(dir, "cage-open")
					if err := os.WriteFile(opener, []byte(script), 0700); err != nil {
						t.Fatal(err)
					}
					cmd = exec.Command("python3", "-I", "client_runtime.py", "/bin/sh", "-ec", `
test "$BROWSER" != "$HOME/cage-open"
test "$XDG_RUNTIME_DIR" != "$HOME/cage-runtime"
exec "$BROWSER" "$1"
`, "desktop", tc.url)
					env = append(env, "BROWSER="+opener)
					if viaGIO {
						cmd = chatGPTDesktopGIOCommand(t, runtime, dir)
					}
				}
				unavailable := tc.name == "chatgpt-firefox-unavailable" || tc.name == "codex-device-unavailable"
				if tc.url == "--codex-device-login" {
					env = append(env, "CALLBACK_URL=https://auth.openai.com/codex/device")
				}
				cmd.Env = append(env, "TEST_CASE="+tc.name, "FIREFOX_UNAVAILABLE="+map[bool]string{true: "true", false: "false"}[unavailable])
				out, err := cmd.CombinedOutput()
				if (err != nil) != tc.fail || strings.Contains(string(out), "private-test-value") {
					t.Fatalf("unexpected handoff status or output: %v: %s", err, out)
				}
				if strings.HasPrefix(tc.url, "codex://") {
					if calls, err := os.ReadFile(filepath.Join(dir, "app-calls")); err != nil || string(calls) != "received\n" {
						t.Fatalf("expected one intact callback at the app, got %q: %v", calls, err)
					}
				}
				if tc.app || tc.url == "--codex-device-login" || viaAuthorizationStdin {
					wantStart := viaAuthorizationStdin || tc.path == "/desktop-focus" && (!tc.fail || unavailable)
					if _, err := os.Stat(filepath.Join(dir, "firefox-started")); (err == nil) != wantStart {
						t.Fatalf("expected Firefox start %v: %v", wantStart, err)
					}
				}
				if tc.path == "" {
					select {
					case r := <-requests:
						t.Fatalf("failed handoff emitted focus: %+v", r)
					default:
					}
					return
				}
				select {
				case r := <-requests:
					wantURL := ""
					if tc.path == "/new" || tc.path == "/login-open" {
						wantURL = tc.url
					}
					wantApp := ""
					if tc.app || strings.HasPrefix(tc.url, "codex://") {
						wantApp = "chatgpt"
					}
					retry := tc.fail
					if strings.HasPrefix(tc.name, "chatgpt-firefox-") || tc.url == "--codex-device-login" || retry {
						wantApp = "firefox"
					}
					if r.Path != tc.path || r.Auth != "Bearer test-only" || r.URL != wantURL || r.Login != tc.login || r.DesktopApp != wantApp || r.RetryLogin != retry || r.DeviceLogin != (tc.url == "--codex-device-login") {
						t.Fatalf("unexpected request: %+v", r)
					}
					if len(requests) != 0 {
						t.Fatal("duplicate handoff notification")
					}
				default:
					t.Fatal("handoff notification missing")
				}
			})
		}
	}
}

// Exercise desktop registration and GIO under the same client runtime as the
// app, with an unrelated existing browser default. Stop before starting X11.
func chatGPTDesktopGIOCommand(t *testing.T, runtime, dir string) *exec.Cmd {
	t.Helper()
	if _, err := os.Stat("/usr/bin/gio"); err != nil {
		t.Skip("GIO unavailable")
	}
	const fixture = `
set -eu
export CAGE_DESKTOP_SESSION=1 XDG_CONFIG_HOME="$HOME/.config" XDG_CONFIG_DIRS="$HOME/system"
export XDG_DATA_HOME="$HOME/share" XDG_DATA_DIRS="$HOME/system" XDG_CURRENT_DESKTOP=Openbox LC_ALL=C
mkdir -p "$XDG_CONFIG_HOME" "$XDG_DATA_HOME/applications"
printf '%s\n' '[Desktop Entry]' Type=Application Name=Other Exec=/usr/bin/false \
  'MimeType=x-scheme-handler/http;x-scheme-handler/https;' > "$XDG_DATA_HOME/applications/other.desktop"
printf '%s\n' '[Default Applications]' 'x-scheme-handler/http=other.desktop;' \
  'x-scheme-handler/https=other.desktop;' > "$XDG_CONFIG_HOME/mimeapps.list"
cp "$XDG_CONFIG_HOME/mimeapps.list" "$HOME/original"
cat > "$HOME/gio-open" <<'HANDLER'
#!/bin/sh
XDG_RUNTIME_DIR= XDG_CURRENT_DESKTOP= "$HOME/cage-open" --chatgpt-web "$@"
echo "$?" > "$HOME/status"
HANDLER
chmod 0700 "$HOME/gio-open"
dbus-update-activation-environment() {
  cmp "$HOME/original" "$XDG_CONFIG_HOME/mimeapps.list"
  XDG_CURRENT_DESKTOP=Openbox /usr/bin/gio mime x-scheme-handler/https | sed -n '1p' | grep -q ': other.desktop$'
  GTK_USE_PORTAL=1 python3 -I client_runtime.py /usr/bin/gio open "$CALLBACK_URL"
  # GIO returns after spawning the handler. Wait for the actual handoff.
  for i in {1..250}; do
    if [[ -s "$HOME/status" ]]; then exit "$(<"$HOME/status")"; fi
    sleep .02
  done
  echo "GIO did not run the desktop handler" >&2
  exit 97
}
`
	session := strings.NewReplacer("/run/cage-desktop", runtime,
		"/usr/local/bin/cage-chatgpt-web", filepath.Join(dir, "gio-open")).Replace(desktopSession)
	return exec.CommandContext(t.Context(), "bash", "-c", fixture+session, "session", "chatgpt")
}

// Exercise the real Firefox return, cage-open, desktop handoff, Python runtime
// and HTTP focus notification. Only systemd, the app and guest users are faked.
func prepareChatGPTCallback(t *testing.T, dir string) {
	t.Helper()
	open := strings.NewReplacer("/run/cage-desktop", `"$HOME"`,
		"/usr/local/bin/client_runtime.py", "client_runtime.py", "/usr/bin/chatgpt", `"$HOME/app"`).Replace(chatgptDesktopOpen)
	const status = `#!/bin/sh
set -eu
test "$*" = "show -p ActiveState -p InvocationID cage-chatgpt-desktop.service"
printf 'ActiveState=active\nInvocationID=fixture\n'
`
	const app = `#!/bin/sh
set -eu
test "$#" -eq 1
test "$1" = "$CALLBACK_URL"
test "$DISPLAY" = :78
test "$DBUS_SESSION_BUS_ADDRESS" = unix:path=/fixture
test "$XDG_RUNTIME_DIR" -ef "$HOME"
test "$XAUTHORITY" -ef "$HOME/Xauthority"
test -z "${CAGE_FIREFOX_RETURN:-}"
echo received >> "$HOME/app-calls"
if [ "$TEST_CASE" = closed-firefox-callback ]; then rm "$HOME/app.pid"; exit 0; fi
exit "$CALLBACK_EXIT"
`
	for name, body := range map[string]string{
		"cage-chatgpt-open": open, "systemctl": status, "app": app, "app.pid": strconv.Itoa(os.Getpid()) + "\n",
		"bus-address": "unix:path=/fixture", "keyring-ready": "", "Xauthority": "",
	} {
		if err := os.WriteFile(filepath.Join(dir, name), []byte(body), 0700); err != nil {
			t.Fatal(err)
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
		"firefox-install": FirefoxInstallScript, "firefox-provision": firefoxComponents(), "firefox-session": firefoxSession, "firefox-control": firefoxControl,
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
