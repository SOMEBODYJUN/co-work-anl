package cage

import (
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

func TestAPTBootstrapUpgradeFailureAndRetry(t *testing.T) {
	for _, mode := range []string{"current", "upgrade", "download-failure", "stale-candidate", "unconfigured", "no-utils", "interrupted", "interrupted-current", "configure-failure"} {
		t.Run(mode, func(t *testing.T) {
			dir := t.TempDir()
			version := "3.0.3"
			if mode == "current" || mode == "interrupted-current" {
				version = "3.0.4"
			}
			updates := filepath.Join(dir, "updates")
			if err := os.Mkdir(updates, 0700); err != nil {
				t.Fatal(err)
			}
			journal := "0000.bak"
			if strings.HasPrefix(mode, "interrupted") || mode == "configure-failure" {
				journal = "0000"
			}
			if err := os.WriteFile(filepath.Join(updates, journal), []byte("pending"), 0600); err != nil {
				t.Fatal(err)
			}
			os.WriteFile(filepath.Join(dir, "version"), []byte(version), 0600)
			os.WriteFile(filepath.Join(dir, "os-release"), []byte("ID=debian\nVERSION_ID=13\n"), 0600)
			os.WriteFile(filepath.Join(dir, "sentinel"), []byte("personal data stays"), 0600)
			commands := map[string]string{
				"sudo": "#!/bin/sh\nexec \"$@\"\n",
				"dpkg-query": `#!/bin/sh
case "$*" in
 *apt-utils*)
  case "$MODE" in no-utils) exit 1;; unconfigured) echo 'install ok unpacked';; *) echo 'install ok installed';; esac;;
 *) cat "$FIXTURE/version";;
esac
`,
				"dpkg": `#!/bin/sh
if [ "$*" = "--configure -a" ]; then
  [ -f "$FIXTURE/updates/0000" ] || exit 93
  [ "$DEBIAN_FRONTEND" = noninteractive ] && [ "$APT_CONFIG" = "$FIXTURE/apt.conf" ] || exit 94
  if read -r line; then exit 95; fi
  [ "$MODE" != configure-failure ] || exit 73
  rm "$FIXTURE/updates/0000"
  exit $?
fi
[ "$2" != 3.0.3 ]
`,
				"apt-get": `#!/bin/sh
printf '%s\n' "$*" >> "$FIXTURE/requests"
[ ! -f "$FIXTURE/updates/0000" ] || exit 100
case "$*" in
 *Acquire::Retries=0*) ;; *) exit 92;;
esac
case "$*" in
 *'install '*)
  [ "$MODE" != download-failure ] || exit 100
  [ "$MODE" = stale-candidate ] || echo 3.0.4 > "$FIXTURE/version";;
esac
`,
			}
			for name, body := range commands {
				if err := os.WriteFile(filepath.Join(dir, name), []byte(body), 0755); err != nil {
					t.Fatal(err)
				}
			}
			script := strings.NewReplacer(
				". /etc/os-release", `. "$FIXTURE/os-release"`,
				"/var/lib/dpkg/updates", `"$FIXTURE/updates"`,
			).Replace(APTBootstrapScript)
			run := func() ([]byte, error) {
				cmd := exec.Command("sh", "-c", script+"\nprintf continued >> \"$FIXTURE/continued\"\n")
				cmd.Env = append(os.Environ(), "PATH="+dir+":"+os.Getenv("PATH"), "FIXTURE="+dir, "MODE="+mode, "TMPDIR="+dir, "CAGE_APT_CONFIG="+filepath.Join(dir, "apt.conf"))
				return cmd.CombinedOutput()
			}
			out, err := run()
			requests, _ := os.ReadFile(filepath.Join(dir, "requests"))
			if mode == "configure-failure" {
				if exit, ok := err.(*exec.ExitError); !ok || exit.ExitCode() != 73 || len(requests) != 0 {
					t.Fatalf("failed configuration must stop before APT: %v %s %s", err, out, requests)
				}
			}
			fail := mode == "download-failure" || mode == "stale-candidate" || mode == "configure-failure"
			if fail {
				if err == nil {
					t.Fatalf("failure continued: %s", out)
				}
				if _, err := os.Stat(filepath.Join(dir, "continued")); !os.IsNotExist(err) {
					t.Fatal("continued after failed bootstrap")
				}
				mode = "upgrade"
				if out, err := run(); err != nil {
					t.Fatalf("retry failed: %v %s", err, out)
				}
			} else if err != nil {
				t.Fatalf("%v %s", err, out)
			}
			if _, err := os.Stat(filepath.Join(updates, "0000")); !os.IsNotExist(err) {
				t.Fatal("pending dpkg journal was not recovered")
			}
			if version == "3.0.4" && len(requests) != 0 {
				t.Fatal("current version used network")
			}
			if strings.Contains(string(requests), "apt-utils") && (mode == "unconfigured" || mode == "no-utils") {
				t.Fatal("upgraded uninstalled apt-utils")
			}
			if data, _ := os.ReadFile(filepath.Join(dir, "sentinel")); string(data) != "personal data stays" {
				t.Fatal("personal data changed")
			}
		})
	}
}

func TestGuestInstallEntrypointsCheckAPTFirst(t *testing.T) {
	for name, script := range map[string]string{"lima": DebianPrepareScript, "services": GuestSetup, "start": DefaultConfig().StartScript(), "tools": ToolsUpdateScript()} {
		gate := strings.Index(script, "CAGE_APT_BOOTSTRAP")
		install := strings.Index(script, "apt-get install")
		if gate < 0 || (install >= 0 && gate > install) {
			t.Fatalf("%s installs before APT check", name)
		}
	}
}
