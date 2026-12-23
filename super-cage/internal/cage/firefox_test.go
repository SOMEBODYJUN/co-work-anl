package cage

import (
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"strconv"
	"strings"
	"testing"
)

func TestFirefoxFirstStartRegistersCallbackBeforeStartingBus(t *testing.T) {
	if _, err := os.Stat("/usr/bin/gio"); err != nil {
		t.Skip("GIO unavailable")
	}
	dir := t.TempDir()
	share := filepath.Join(dir, "share")
	apps := filepath.Join(share, "applications")
	if err := os.MkdirAll(apps, 0700); err != nil {
		t.Fatal(err)
	}
	components := firefoxComponents()
	if !strings.Contains(components, "\nExecStart=/usr/local/bin/cage-firefox-session\n") {
		t.Fatal("the service must isolate the notification socket before starting the bus")
	}
	_, body, _ := strings.Cut(components, "<<'CAGE_FIREFOX_DESKTOP'\n")
	entry, _, ok := strings.Cut(body, "\nCAGE_FIREFOX_DESKTOP\n")
	if !ok {
		t.Fatal("missing Firefox desktop handler")
	}
	const handler = "cage-firefox-codex.desktop"
	entry = strings.Replace(entry, "/usr/local/bin/cage-firefox-return", "/usr/bin/true", 1)
	if err := os.WriteFile(filepath.Join(apps, handler), []byte(entry+"\n"), 0600); err != nil {
		t.Fatal(err)
	}
	// Stop at the session bus. A real bus must not inherit the service's
	// readiness socket, and GIO must find the handler on the very first run.
	bus := filepath.Join(dir, "bus")
	if err := os.WriteFile(bus, []byte(`#!/bin/sh
set -eu
test -z "${NOTIFY_SOCKET+x}"
test "$1" = -- && test "$3" = /test/notify
exec /usr/bin/gio mime x-scheme-handler/codex
`), 0700); err != nil {
		t.Fatal(err)
	}
	env := []string{"HOME=" + dir, "XDG_DATA_DIRS=" + share, "XDG_CONFIG_DIRS=" + dir, "LC_ALL=C", "PATH=/usr/bin:/bin"}
	session := strings.Replace(firefoxSession, "/usr/bin/dbus-run-session", `"$TEST_BUS"`, 1)
	start := func() ([]byte, error) {
		cmd := exec.Command("bash", "-c", session, "session")
		cmd.Env = append(env, "TEST_BUS="+bus, "NOTIFY_SOCKET=/test/notify")
		return cmd.CombinedOutput()
	}
	check := func() {
		t.Helper()
		output, err := start()
		first, _, _ := strings.Cut(string(output), "\n")
		if err != nil || !strings.HasSuffix(first, ": "+handler) {
			t.Fatalf("GIO did not resolve the callback: %v: %s", err, output)
		}
	}
	check()

	// On a reused profile an Openbox-specific preference outranks the
	// generic default. Keep both intact for sessions outside Firefox.
	if err := os.WriteFile(filepath.Join(apps, "other.desktop"), []byte(strings.Replace(entry, "/usr/bin/true", "/usr/bin/false", 1)), 0600); err != nil {
		t.Fatal(err)
	}
	const old = "[Default Applications]\nx-scheme-handler/codex=other.desktop;\n"
	preferences := []string{filepath.Join(dir, ".config/mimeapps.list"), filepath.Join(dir, ".config/openbox-mimeapps.list")}
	for _, path := range preferences {
		if err := os.WriteFile(path, []byte(old), 0600); err != nil {
			t.Fatal(err)
		}
	}
	check()
	for _, path := range preferences {
		if data, err := os.ReadFile(path); err != nil || string(data) != old {
			t.Fatalf("changed existing preference %s: %v: %q", path, err, data)
		}
	}
	if err := os.Remove(filepath.Join(apps, handler)); err != nil {
		t.Fatal(err)
	}
	if output, err := start(); err == nil || strings.Contains(string(output), "other.desktop") {
		t.Fatalf("started the session with the fallback handler: %v: %s", err, output)
	}
}

func TestFirefoxStopRequestsWindowCloseBeforeSignal(t *testing.T) {
	dir := t.TempDir()
	for name, body := range map[string]string{
		"browser.pid": "77\n",
		"wmctrl": `#!/bin/sh
set -eu
test "$DISPLAY" = :79 && test "$XAUTHORITY" = "$FIXTURE/Xauthority" || exit 1
case "$*" in
  -lp)
    echo '0x003 0 78 host other application'
    echo '0x011 0 77 host browser'
    echo '0x012 0 77 host pop-up'
    ;;
  *) echo "$*" >> "$FIXTURE/calls" ;;
esac
`,
		"tail": `#!/bin/sh
echo "wait $1" >> "$FIXTURE/calls"
test "$BLOCK" = no
`,
	} {
		if err := os.WriteFile(filepath.Join(dir, name), []byte(body), 0700); err != nil {
			t.Fatal(err)
		}
	}
	// Stub every interaction with the process and display, including kill.
	script := `kill() { echo "kill $*" >> "$FIXTURE/calls"; }
` + strings.NewReplacer("/run/cage-firefox", dir, "/usr/bin/wmctrl", dir+"/wmctrl", "/usr/bin/tail", dir+"/tail").Replace(firefoxControl)
	for _, blocked := range []string{"no", "yes"} {
		calls := filepath.Join(dir, "calls")
		_ = os.Remove(calls)
		cmd := exec.CommandContext(t.Context(), "bash", "-c", script, "control", "stop")
		cmd.Env = append(os.Environ(), "FIXTURE="+dir, "BLOCK="+blocked)
		if out, err := cmd.CombinedOutput(); err != nil {
			t.Fatalf("stop: %v: %s", err, out)
		}
		want := "-i -c 0x011\n-i -c 0x012\nwait --pid=77\n"
		if blocked == "yes" {
			want += "kill -TERM 77\nwait --pid=77\n"
		}
		if got, err := os.ReadFile(calls); err != nil || string(got) != want {
			t.Fatalf("blocked=%s: calls %q, want %q: %v", blocked, got, want, err)
		}
	}
}

func TestFirefoxAuthorizationControlKeepsBrowserAndCallbackSeparate(t *testing.T) {
	dir := t.TempDir()
	launcher := filepath.Join(dir, "browser")
	callback := filepath.Join(dir, "callback")
	marker := filepath.Join(dir, "call")
	info := filepath.Join(dir, "info.html")
	if err := os.WriteFile(info, []byte(firefoxInfo), 0600); err != nil {
		t.Fatal(err)
	}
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
	control := strings.NewReplacer(
		"/run/cage-firefox", dir,
		"/usr/bin/firefox-esr", `"$TEST_FIREFOX_BROWSER"`,
		"/usr/local/bin/cage-open", `"$TEST_FIREFOX_RETURN"`,
		"/usr/local/share/cage-firefox/info.html", `"$TEST_FIREFOX_INFO"`,
	).Replace(firefoxControl)
	for _, tc := range []struct {
		name, action, url string
		pass              bool
	}{
		{"OpenAI", "oauth", "https://auth.openai.com/oauth/authorize?state=fixture&client_id=test", true},
		{"OpenAI default port", "oauth", "https://AUTH.OPENAI.COM:443/oauth/authorize?state=fixture", true},
		{"Google", "oauth", "https://accounts.google.com/o/oauth2/v2/auth?state=fixture", true},
		{"Google default port", "oauth", "https://accounts.google.com:443/o/oauth2/v2/auth?state=fixture", true},
		{"ChatGPT login", "oauth", "https://CHATGPT.COM:443/auth/login/?state=fixture", true},
		{"Platform login", "oauth", "https://platform.openai.com/auth/login#fixture", true},
		{"ChatGPT conversation", "oauth", "https://chatgpt.com/c/123?next=/auth/login", false},
		{"ChatGPT unrelated path", "oauth", "https://chatgpt.com/auth/login-help", false},
		{"Platform docs", "oauth", "https://platform.openai.com/docs", false},
		{"ChatGPT login wrong port", "oauth", "https://chatgpt.com:8443/auth/login", false},
		{"ChatGPT login suffix", "oauth", "https://chatgpt.com.example.com/auth/login", false},
		{"suffix", "oauth", "https://auth.openai.com.example.com/", false},
		{"userinfo", "oauth", "https://auth.openai.com@example.com/", false},
		{"http", "oauth", "http://auth.openai.com/", false},
		{"port", "oauth", "https://auth.openai.com:9443/", false},
		{"oversize", "oauth", "https://auth.openai.com/" + strings.Repeat("x", 8192), false},
		{"local diagnostics", "oauth", "file://" + info, true},
		{"other local file", "oauth", "file://" + filepath.Join(dir, "other.html"), false},
		{"local diagnostics with query", "oauth", "file://" + info + "?extra=1", false},
		{"callback", "return", "codex://login?code=code&state=fixture", true},
		{"wrong-callback", "return", "https://auth.openai.com/?code=test", false},
	} {
		t.Run(tc.name, func(t *testing.T) {
			_ = os.Remove(marker)
			cmd := exec.Command("bash", "-c", control, "control", tc.action)
			cmd.Stdin = strings.NewReader(tc.url + "\n")
			cmd.Env = append(os.Environ(), "TEST_FIREFOX_BROWSER="+launcher, "TEST_FIREFOX_RETURN="+callback, "TEST_FIREFOX_CALL="+marker, "TEST_FIREFOX_INFO="+info)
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

func TestFirefoxAuthorizationControlReusesRecentOAuthRequest(t *testing.T) {
	dir := t.TempDir()
	launcher := filepath.Join(dir, "browser")
	count := filepath.Join(dir, "count")
	if err := os.WriteFile(filepath.Join(dir, "browser.pid"), []byte(strconv.Itoa(os.Getpid())+"\n"), 0600); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(launcher, []byte("#!/bin/sh\ncount=${TEST_FIREFOX_COUNT}\nvalue=0; test -r \"$count\" && value=$(cat \"$count\"); value=$((value+1)); printf '%s\\n' \"$value\" > \"$count\"\n"), 0700); err != nil {
		t.Fatal(err)
	}
	control := strings.NewReplacer(
		"/run/cage-firefox", dir,
		"/usr/bin/firefox-esr", `"$TEST_FIREFOX_BROWSER"`,
	).Replace(firefoxControl)
	run := func() {
		t.Helper()
		cmd := exec.Command("bash", "-c", control, "control", "oauth")
		cmd.Stdin = strings.NewReader("https://auth.openai.com/oauth/authorize?state=repeat\n")
		cmd.Env = append(os.Environ(), "TEST_FIREFOX_BROWSER="+launcher, "TEST_FIREFOX_COUNT="+count)
		if output, err := cmd.CombinedOutput(); err != nil || string(output) != "ok\n" {
			t.Fatalf("oauth open failed: %v: %s", err, output)
		}
	}
	run()
	run()
	got, err := os.ReadFile(count)
	if err != nil || strings.TrimSpace(string(got)) != "1" {
		t.Fatalf("repeated OAuth request created another tab: %q: %v", got, err)
	}
}

func TestFirefoxServiceUsesBrowserResourceBudget(t *testing.T) {
	components := firefoxComponents()
	for _, want := range []string{"Slice=cage-browser.slice", "OOMScoreAdjust=250", "OOMPolicy=continue", "KillMode=mixed"} {
		if !strings.Contains(components, want) {
			t.Fatalf("Firefox service missing resource boundary %q", want)
		}
	}
}

func TestFirefoxServiceRestartsWithABoundedBurst(t *testing.T) {
	components := firefoxComponents()
	for _, want := range []string{"Restart=on-failure", "RestartSec=2s", "StartLimitIntervalSec=60", "StartLimitBurst=3"} {
		if !strings.Contains(components, want) {
			t.Fatalf("Firefox service missing bounded restart policy %q", want)
		}
	}
}

func TestFirefoxDisablesAndLocksTRRAtMachinePolicy(t *testing.T) {
	components := firefoxComponents()
	for _, want := range []string{
		"distribution/policies.json",
		`"DNSOverHTTPS":{"Enabled":false,"Locked":true}`,
		`"network.trr.mode":{"Value":5,"Status":"locked"}`,
		`"network.trr.uri":{"Value":"","Status":"locked"}`,
		`"network.trr.bootstrapAddress":{"Value":"","Status":"locked"}`,
	} {
		if !strings.Contains(components, want) {
			t.Fatalf("Firefox policy missing %q", want)
		}
	}
	if !strings.Contains(FirefoxInstallScript, "cage_install_firefox_policy") {
		t.Fatal("Firefox repair/install must reinstall its machine DNS policy")
	}
}

func TestFirefoxPickerExportsOnlyExplicitUnchangedFiles(t *testing.T) {
	if runtime.GOOS != "linux" {
		t.Skip("Linux guest picker")
	}
	if !strings.Contains(firefoxComponents(), "/usr/local/bin/cage-firefox-control download\nCAGE_FIREFOX_SUDOERS") {
		t.Fatal("missing fixed picker command")
	}
	cmd := exec.Command("bash", "-c", firefoxControl, "firefox-control", "download", "untrusted.csv")
	if err := cmd.Run(); err == nil {
		t.Fatal("accepted path outside picker")
	}
	python, err := exec.LookPath("python3")
	if err != nil {
		t.Skip("Python unavailable")
	}
	cmd = exec.Command(python, "-I", "-c", `
import io, json, sys
from pathlib import Path
script = sys.stdin.read()
scope = {'__name__': 'fixture'}
exec(script, scope)
serve = scope['serve']
root = Path.cwd()
folder = root / 'Downloads'
folder.mkdir()
(root / 'private.csv').write_bytes(b'private')
(folder / 'symlink.csv').symlink_to(root / 'private.csv')
(folder / 'other').mkdir()
for name in ['incomplete.csv.part','incomplete.csv','partial.crdownload','.hidden.txt']:
    (folder / name).write_bytes(b'in transit')
(folder / 'reserved.csv').touch()
out = io.BytesIO()
serve(folder, out, lambda _: 1/0)
assert json.loads(out.getvalue()) == {'empty':True}
chosen = folder / '分析.csv'
chosen.write_bytes(b'001,3\n')
other = folder / 'other.csv'
other.write_bytes(b'002,4\n')
out = io.BytesIO()
serve(folder, out, lambda names: None)
assert json.loads(out.getvalue()) == {'canceled':True}
def select(names):
    assert set(names) == {chosen.name,other.name}
    return chosen.name
out = io.BytesIO()
serve(folder,out,select)
header,data=out.getvalue().split(b'\n',1)
assert json.loads(header) == dict(name=chosen.name,size=6)
assert data == chosen.read_bytes()
def replace(names):
    other.replace(chosen)
    return chosen.name
out=io.BytesIO()
try:
    serve(folder,out,replace)
    raise AssertionError('selected file was replaced')
except ValueError:
    assert not out.getvalue()
`)
	cmd.Dir = t.TempDir()
	cmd.Stdin = strings.NewReader(firefoxDownloadPicker)
	if out, err := cmd.CombinedOutput(); err != nil {
		t.Fatalf("%v: %s", err, out)
	}
}
