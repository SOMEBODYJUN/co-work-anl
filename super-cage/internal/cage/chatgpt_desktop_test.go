package cage

import (
	"crypto/sha256"
	"fmt"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

func TestChatGPTDesktopCallbackWaitsForOriginalSession(t *testing.T) {
	const callback = "codex://login?code=synthetic%2Bfixture&state=local"
	const fixture = `
case "$SCENARIO" in
  missing-pid) ;;
  bad-pid) echo 0 > "$HOME/app.pid" ;;
  app-exited) echo 2147483647 > "$HOME/app.pid" ;;
  exit-before-delivery|exit-during-delivery)
    /bin/sleep 10 </dev/null >/dev/null 2>&1 &
    primary=$!
    trap 'kill "$primary" 2>/dev/null || true; wait "$primary" 2>/dev/null || true' EXIT
    echo "$primary" > "$HOME/app.pid" ;;
  *) echo "$$" > "$HOME/app.pid" ;;
esac
systemctl() {
  [[ "$*" = "show -p ActiveState -p InvocationID cage-chatgpt-desktop.service" ]] || exit 97
  local state=active invocation=first previous=no
  if [[ -s "$HOME/polls" ]]; then previous=yes; fi
  echo poll >> "$HOME/polls"
  case "$SCENARIO" in
    starting|restarted|failed)
      if [[ ! -f "$HOME/waited" ]]; then state=activating
      elif [[ "$SCENARIO" = restarted ]]; then invocation=second
      elif [[ "$SCENARIO" = failed ]]; then state=failed
      fi ;;
    timeout) state=activating ;;
    stopping) state=deactivating ;;
    unavailable) return 1 ;;
    unknown) invocation= ;;
    stopping-before-delivery) if [[ "$previous" = yes ]]; then state=deactivating; fi ;;
    restarted-before-delivery) if [[ "$previous" = yes ]]; then invocation=second; fi ;;
    restarted-during-delivery) if [[ -f "$HOME/received" ]]; then invocation=second; fi ;;
    exit-before-delivery)
      if [[ "$previous" = yes ]]; then
        # SIGTERM alone can race the next kill -0 in the callback.
        kill "$primary"
        timeout 2 tail --pid="$primary" -s .01 -f /dev/null || exit 98
      fi ;;
    missing-status-during-delivery) if [[ -f "$HOME/received" ]]; then return 1; fi ;;
  esac
  printf 'InvocationID=%s\nActiveState=%s\n' "$invocation" "$state"
}
sleep() { touch "$HOME/waited"; }
`
	const app = `#!/bin/sh
set -eu
test "$#" -eq 1
test "$DBUS_SESSION_BUS_ADDRESS" = "unix:path=/fixture"
test "$DISPLAY" = :78
test "$XDG_RUNTIME_DIR" = "$HOME"
test "$XAUTHORITY" = "$HOME/Xauthority"
printf '%s\n' "$1" >> "$HOME/received"
case "$SCENARIO" in
  launch-failed) echo "$1" >&2; exit 1 ;;
  launch-hung) exec sleep 2 ;;
  exit-during-delivery)
    primary=$(cat "$HOME/app.pid")
    kill "$primary"
    timeout 2 tail --pid="$primary" -s .01 -f /dev/null ;;
  replaced-during-delivery) echo "$$" > "$HOME/app.pid" ;;
esac
`
	for _, tc := range []struct {
		name  string
		polls int
		pass  bool
	}{
		{"active", 3, true}, {"starting", 4, true},
		{"restarted", 2, false}, {"failed", 2, false}, {"stopping", 1, false},
		{"timeout", 41, false}, {"unavailable", 1, false}, {"unknown", 1, false},
		{"locked", 1, false}, {"empty-bus", 1, false},
		{"missing-pid", 1, false}, {"bad-pid", 1, false}, {"app-exited", 1, false},
		{"stopping-before-delivery", 2, false}, {"restarted-before-delivery", 2, false},
		{"restarted-during-delivery", 3, false}, {"launch-failed", 2, false}, {"launch-hung", 2, false},
		{"exit-before-delivery", 2, false}, {"exit-during-delivery", 3, false},
		{"replaced-during-delivery", 3, false}, {"missing-status-during-delivery", 3, false},
	} {
		t.Run(tc.name, func(t *testing.T) {
			dir := t.TempDir()
			files := map[string]string{"app": app, "keyring-ready": "", "bus-address": "unix:path=/fixture"}
			if tc.name == "locked" {
				delete(files, "keyring-ready")
			}
			if tc.name == "empty-bus" {
				files["bus-address"] = ""
			}
			for name, body := range files {
				if err := os.WriteFile(filepath.Join(dir, name), []byte(body), 0700); err != nil {
					t.Fatal(err)
				}
			}
			script := strings.NewReplacer("/run/cage-desktop", `"$HOME"`,
				"/usr/bin/python3 -I /usr/local/bin/client_runtime.py /usr/bin/chatgpt", `"$HOME/app"`).Replace(chatgptDesktopOpen)
			if tc.name == "launch-hung" {
				script = strings.Replace(script, "/usr/bin/timeout -k 1 6 ", "/usr/bin/timeout -k 1 .2 ", 1)
			}
			cmd := exec.CommandContext(t.Context(), "bash", "-c", fixture+script)
			cmd.Env = append(os.Environ(), "HOME="+dir, "SCENARIO="+tc.name)
			cmd.Stdin = strings.NewReader(callback + "\n")
			if out, err := cmd.CombinedOutput(); (err == nil) != tc.pass || len(out) != 0 {
				t.Fatalf("callback: %v, output %q", err, out)
			}
			if polls, err := os.ReadFile(filepath.Join(dir, "polls")); err != nil || strings.Count(string(polls), "\n") != tc.polls {
				t.Fatalf("expected %d service reads, got %q: %v", tc.polls, polls, err)
			}
			received, err := os.ReadFile(filepath.Join(dir, "received"))
			delivered := tc.pass || strings.HasSuffix(tc.name, "-during-delivery") || tc.name == "launch-failed" || tc.name == "launch-hung"
			if delivered && (err != nil || string(received) != callback+"\n") || !delivered && !os.IsNotExist(err) {
				t.Fatalf("unexpected delivery %q: %v", received, err)
			}
		})
	}
}

func TestChatGPTDesktopPackageMaintenance(t *testing.T) {
	const packageBody = "ChatGPT package fixture"
	digest := fmt.Sprintf("%x", sha256.Sum256([]byte(packageBody)))
	for _, tc := range []struct {
		name      string
		action    string
		arch      string
		installed string
		wantLog   string
		wantError bool
	}{
		{"unsigned-index", "install", "amd64", "", "index", true},
		{"wrong-origin", "install", "amd64", "", "index uri", true},
		{"missing-digest", "install", "amd64", "", "index uri", true},
		{"apt-index-escaped", "install", "amd64", "", "index uri source-dir source-key source-list download refresh deps prefetch install", false},
		{"apt-index-mismatch", "install", "amd64", "", "index uri", true},
		{"partial-source-key", "update", "amd64", "26.1", "index uri source-dir source-key", true},
		{"partial-source-list", "update", "amd64", "26.1", "index uri source-dir source-key source-list", true},
		{"changed-payload", "update", "amd64", "26.1", "index uri source-dir source-key source-list download", true},
		{"failed-download", "update", "amd64", "26.1", "index uri source-dir source-key source-list download", true},
		{"failed-refresh", "update", "amd64", "26.1", "index uri source-dir source-key source-list download refresh", true},
		{"other-service-running", "install", "amd64", "", "other", true},
		{"app-starting", "install", "amd64", "26.2", "starting", true},
		{"app-state-unavailable", "install", "amd64", "26.2", "unavailable", true},
		{"firefox-busy", "install", "amd64", "", "firefox-state", true},
		{"firefox-missing", "update", "amd64", "26.2", "firefox-state refresh firefox-install firefox-reinstall index uri source-dir source-key source-list", false},
		{"firefox-broken", "install", "amd64", "", "firefox-state refresh firefox-install firefox-reinstall", true},
		{"failed-dependencies", "update", "amd64", "26.1", "index uri source-dir source-key source-list download refresh prefetch", true},
		{"missing-service", "update", "amd64", "26.1", "index uri source-dir source-key source-list download refresh prefetch stop check-unit install", false},
		{"stop-failed", "update", "amd64", "26.1", "index uri source-dir source-key source-list download refresh prefetch stop check-unit", true},
		{"service-state-unavailable", "update", "amd64", "26.1", "index uri source-dir source-key source-list download refresh prefetch stop check-unit", true},
		{"up-to-date", "update", "amd64", "26.2", "index uri source-dir source-key source-list", false},
		{"newer-install", "install", "amd64", "26.3", "index uri source-dir source-key source-list", false},
		{"newer-broken", "update", "amd64", "26.3", "index uri source-dir source-key source-list", true},
		{"missing-executable", "update", "amd64", "26.2", "index uri source-dir source-key source-list download refresh prefetch-reinstall stop install-reinstall", false},
		{"not-executable", "update", "amd64", "26.2", "index uri source-dir source-key source-list download refresh prefetch-reinstall stop install-reinstall", false},
		{"still-missing", "install", "amd64", "", "index uri source-dir source-key source-list download refresh deps prefetch install", true},
		{"interrupted-update", "update", "amd64", "26.2", "configure index uri source-dir source-key source-list", false},
		{"configuration-failed", "install", "amd64", "26.1", "configure", true},
		{"update", "update", "arm64", "26.1", "index uri source-dir source-key source-list download refresh prefetch stop install", false},
		{"install", "install", "amd64", "", "index uri source-dir source-key source-list download refresh deps prefetch install", false},
		{"repair", "install", "amd64", "26.2", "index uri source-dir source-key source-list download refresh deps prefetch-reinstall install-reinstall", false},
	} {
		t.Run(tc.name, func(t *testing.T) {
			dir := t.TempDir()
			log := filepath.Join(dir, "log")
			realAPT, version := "", "26.2"
			if strings.HasPrefix(tc.name, "apt-index-") {
				var err error
				realAPT, err = exec.LookPath("apt-get")
				if err != nil {
					t.Skip("requires apt-get")
				}
				version = "26.2+1~rc1"
			}
			for _, name := range []string{"apt-get", "sudo", "systemctl", "flock", "dpkg", "dpkg-query", "dpkg-deb"} {
				if err := os.WriteFile(filepath.Join(dir, name), []byte(chatgptMaintenanceCommand), 0755); err != nil {
					t.Fatal(err)
				}
			}
			if tc.installed != "" {
				if err := os.WriteFile(filepath.Join(dir, "installed"), []byte(tc.installed), 0600); err != nil {
					t.Fatal(err)
				}
				mode := os.FileMode(0700)
				if tc.name == "not-executable" {
					mode = 0600
				}
				if tc.name != "newer-broken" && tc.name != "missing-executable" {
					if err := os.WriteFile(filepath.Join(dir, "chatgpt"), nil, mode); err != nil {
						t.Fatal(err)
					}
				}
			}
			if !strings.HasPrefix(tc.name, "firefox-") {
				if err := os.WriteFile(filepath.Join(dir, "firefox-esr"), nil, 0700); err != nil {
					t.Fatal(err)
				}
			}
			keyPath := filepath.Join(dir, "expected.asc")
			if err := os.WriteFile(keyPath, []byte(chatgptRepositoryKey), 0600); err != nil {
				t.Fatal(err)
			}
			const sourceKey = "cage-chatgpt-archive-keyring.asc"
			const sourceList = "cage-chatgpt.list"
			for _, name := range []string{sourceKey, sourceList} {
				if err := os.WriteFile(filepath.Join(dir, name), []byte("previous"), 0644); err != nil {
					t.Fatal(err)
				}
			}
			script := ChatGPTDesktopInstallScript()
			if tc.action == "update" {
				script = ChatGPTDesktopUpdateScript()
			}
			// Retain the production checksum/retry logic and emulate its curl subprocess.
			stub := `
cage_curl_download() {
  printf 'download\n' >> "$TEST_LOG"
  test "${*: -3:1}" = "https://persistent.oaistatic.com/codex-app-prod/linux/deb/pool/main/c/chatgpt/chatgpt_${TEST_VERSION}_$TEST_ARCH.deb" || return 97
  case "$TEST_CASE" in
    failed-download) printf '403'; return 22 ;;
    changed-payload) printf '%s' 'different bytes' > "$1" ;;
    *) printf '%s' "$TEST_PAYLOAD" > "$1" ;;
  esac
  printf '200'
}
`
			script = strings.TrimSuffix(script, ChatGPTDesktopProvisionScript())
			script = strings.Replace(script, chatgptDesktopInstall, stub+chatgptDesktopInstall, 1)
			script = strings.NewReplacer("/usr/bin/chatgpt", `"$HOME/chatgpt"`, "/usr/bin/firefox-esr", `"$HOME/firefox-esr"`,
				"/etc/claude-cage/environment", "/dev/null").Replace(script)
			cmd := exec.CommandContext(t.Context(), "bash", "-s")
			cmd.Stdin = strings.NewReader(script)
			cmd.Env = append(os.Environ(), "HOME="+dir, "TMPDIR="+dir, "PATH="+dir+":"+os.Getenv("PATH"),
				"CAGE_APT_CONFIG=/dev/null", "TEST_KEY="+keyPath, "TEST_LOG="+log, "TEST_CASE="+tc.name, "TEST_ARCH="+tc.arch,
				"TEST_PAYLOAD="+packageBody, "TEST_DIGEST="+digest, "TEST_REAL_APT="+realAPT, "TEST_VERSION="+version)
			out, err := cmd.CombinedOutput()
			if (err != nil) != tc.wantError {
				t.Fatalf("unexpected result: %v\n%s", err, out)
			}
			commands, err := os.ReadFile(log)
			if err != nil {
				t.Fatalf("missing log: %v\n%s", err, out)
			}
			if got := strings.Join(strings.Fields(string(commands)), " "); got != tc.wantLog {
				t.Fatalf("commands = %q, want %q\n%s", got, tc.wantLog, out)
			}
			wantSource := map[string]string{sourceKey: "previous", sourceList: "previous"}
			if strings.Contains(tc.wantLog, "source-list") && !strings.HasPrefix(tc.name, "partial-source-") {
				wantSource[sourceKey] = chatgptRepositoryKey
				wantSource[sourceList] = "deb [arch=" + tc.arch + " signed-by=/usr/share/keyrings/" + sourceKey + "] https://persistent.oaistatic.com/codex-app-prod/linux/deb stable main\n"
			}
			for name, want := range wantSource {
				if got, err := os.ReadFile(filepath.Join(dir, name)); err != nil || string(got) != want {
					t.Fatalf("wrong repository file %s: %v, %q", name, err, got)
				}
				if left, _ := filepath.Glob(filepath.Join(dir, name+".*")); len(left) != 0 {
					t.Fatalf("repository staging files left behind: %v", left)
				}
			}
		})
	}
}

const chatgptMaintenanceCommand = `#!/bin/sh
set -eu
record() { printf '%s\n' "$1" >> "$TEST_LOG"; }
case "${0##*/}" in
  flock) exit 0 ;;
  systemctl)
    case "$1" in
      is-active)
        case " $* " in
          *' cage-claude-desktop.service '*)
            if [ "$TEST_CASE" = other-service-running ]; then record other; echo active; exit 0; fi
            ;;
          *' cage-chatgpt-desktop.service '*)
            if [ "$TEST_CASE" = app-starting ]; then record starting; echo activating; exit 3; fi
            if [ "$TEST_CASE" = app-state-unavailable ]; then record unavailable; exit 1; fi
            ;;
        esac
        echo inactive
        exit 3
        ;;
      show)
        if [ "$*" = "show -p ActiveState --value cage-firefox.service" ]; then
          record firefox-state
          if [ "$TEST_CASE" = firefox-busy ]; then echo active; else echo inactive; fi
          exit 0
        fi
        record check-unit
        case "$TEST_CASE" in
          missing-service) printf 'LoadState=not-found\nActiveState=inactive\n'; exit 4 ;;
          stop-failed) printf 'LoadState=loaded\nActiveState=active\n' ;;
          service-state-unavailable) exit 1 ;;
          *) exit 99 ;;
        esac
        ;;
      *) exit 99 ;;
    esac
    ;;
  dpkg)
    case "$1" in
      --print-architecture) printf '%s' "$TEST_ARCH" ;;
      --compare-versions)
        case "$3" in gt) test "${2#*.}" -gt "${4#*.}" ;; ge) test "${2#*.}" -ge "${4#*.}" ;; *) exit 99 ;; esac
        ;;
      *) exit 99 ;;
    esac
    ;;
  dpkg-query)
    if [ "$3" = firefox-esr ]; then
      shift 2
      for package in "$@"; do echo installed; done
      exit 0
    fi
    test -f "$HOME/installed" || exit 1
    if [ "$TEST_CASE" = interrupted-update ] && [ ! -f "$HOME/configured" ]; then
      printf 'install ok unpacked\t%s' "$(cat "$HOME/installed")"
      exit 0
    fi
    printf 'install ok installed\t%s' "$(cat "$HOME/installed")"
    ;;
  dpkg-deb)
    test "$(cat "$2")" = "$TEST_PAYLOAD"
    case "$3" in
      Architecture) printf '%s' "$TEST_ARCH" ;;
      Package) printf 'chatgpt' ;;
      Version) printf '%s' "$TEST_VERSION" ;;
      *) exit 99 ;;
    esac
    ;;
  apt-get)
    case " $* " in
      *' -o Acquire::AllowInsecureRepositories=false '*'-o Acquire::AllowDowngradeToInsecureRepositories=false '*) ;;
      *) exit 98 ;;
    esac
    case " $* " in
      *' APT::Update::Error-Mode=any update '*)
        record index
        cmp "$TMPDIR/openai.asc" "$TEST_KEY"
        grep -F "deb [arch=$TEST_ARCH signed-by=$TMPDIR/openai.asc] https://persistent.oaistatic.com/codex-app-prod/linux/deb stable main" "$TMPDIR/openai.list"
        test "$TEST_CASE" != unsigned-index
        if [ -n "$TEST_REAL_APT" ]; then
          # Supply a private index in place of the network update. Let the
          # guest's actual apt-get select the digest and format the URI.
          file_version=$TEST_VERSION
          if [ "$TEST_CASE" = apt-index-mismatch ]; then file_version=26.2+2~rc1; fi
          cat >"$TMPDIR/lists/persistent.oaistatic.com_codex-app-prod_linux_deb_dists_stable_main_binary-${TEST_ARCH}_Packages" <<PACKAGE
Package: chatgpt
Architecture: $TEST_ARCH
Version: $TEST_VERSION
Filename: pool/main/c/chatgpt/chatgpt_${file_version}_$TEST_ARCH.deb
Size: 23
SHA256: $TEST_DIGEST
SHA512: $TEST_DIGEST$TEST_DIGEST
Description: test package

PACKAGE
        fi
        ;;
      *" --print-uris download chatgpt:$TEST_ARCH ")
        record uri
        if [ -n "$TEST_REAL_APT" ]; then exec "$TEST_REAL_APT" -o APT::Architecture="$TEST_ARCH" "$@"; fi
        origin=https://persistent.oaistatic.com/codex-app-prod/linux/deb
        digest="SHA256:$TEST_DIGEST"
        case "$TEST_CASE" in
          wrong-origin) origin=https://example.invalid ;;
          missing-digest) digest=MD5Sum:abc ;;
        esac
        file="chatgpt_26.2_$TEST_ARCH.deb"
        printf "'%s/pool/main/c/chatgpt/%s' %s 23 %s\n" "$origin" "$file" "$file" "$digest"
        ;;
      *) exit 99 ;;
    esac
    ;;
  sudo)
    case " $* " in
      *' apt-get '*' install '*) case " $* " in *' --no-remove '*) ;; *) exit 97 ;; esac ;;
    esac
    case " $* " in
      *' install -d -m 0755 /usr/share/keyrings /etc/apt/sources.list.d '*) record source-dir ;;
      ' mktemp /usr/share/keyrings/cage-chatgpt-archive-keyring.asc.XXXXXX '|' mktemp /etc/apt/sources.list.d/cage-chatgpt.list.XXXXXX ')
        staged=$(mktemp "$HOME/${2##*/}")
        printf '%s/%s\n' "${2%/*}" "${staged##*/}" ;;
      ' install -m 0644 '*)
        case "$5" in
          /usr/share/keyrings/cage-chatgpt-archive-keyring.asc*) part=source-key ;;
          /etc/apt/sources.list.d/cage-chatgpt.list*) part=source-list ;;
          *) exit 99 ;;
        esac
        record "$part"
        dest="$HOME/${5##*/}"
        if [ "$TEST_CASE" = "partial-$part" ]; then printf 'partial' >"$dest"; exit 1; fi
        install -m 0644 "$4" "$dest"
        ;;
      ' mv -f '*)
        mv -f "$HOME/${3##*/}" "$HOME/${4##*/}" ;;
      ' rm -f '*)
        shift 2
        for file in "$@"; do rm -f "$HOME/${file##*/}"; done ;;
      *' dpkg --configure -a ')
        case "$TEST_CASE" in
          interrupted-update) record configure; touch "$HOME/configured" ;;
          configuration-failed) record configure; exit 1 ;;
        esac
        ;;
      *' systemctl stop cage-chatgpt-desktop.service ')
        record stop
        case "$TEST_CASE" in missing-service|stop-failed|service-state-unavailable) exit 1 ;; esac
        ;;
      *' --reinstall firefox-esr ')
        record firefox-reinstall
        if [ "$TEST_CASE" != firefox-broken ]; then touch "$HOME/firefox-esr"; chmod 755 "$HOME/firefox-esr"; fi
        ;;
      *' firefox-esr dbus-x11 '*) record firefox-install ;;
      *' --download-only '*)
        case " $* " in *' --reinstall '*) record prefetch-reinstall ;; *) record prefetch ;; esac
        test "$TEST_CASE" != failed-dependencies
        ;;
      *' --no-download '*) echo 'APT cannot resolve the local package with --no-download' >&2; exit 100 ;;
      *'/chatgpt.deb ')
        case " $* " in *' --reinstall '*) record install-reinstall ;; *) record install ;; esac
        printf '%s' "$TEST_VERSION" > "$HOME/installed"
        if [ "$TEST_CASE" != still-missing ]; then touch "$HOME/chatgpt"; chmod 755 "$HOME/chatgpt"; fi
        ;;
      *' APT::Update::Error-Mode=any update '*) record refresh; test "$TEST_CASE" != failed-refresh ;;
      *' install '*) record deps ;;
      *) exit 99 ;;
    esac
    ;;
esac
`
