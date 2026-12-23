package workbench

import (
	"encoding/json"
	"net/http"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

func TestCodexCageChatGPTDesktopRejectsActionsUntilGuestReady(t *testing.T) {
	s := testServer(t)
	s.preferences.Workspace = t.TempDir()
	dir := s.instanceDir()
	if err := os.MkdirAll(dir, 0o700); err != nil {
		t.Fatal(err)
	}
	cfg, err := loadConfig(s.configPath)
	if err != nil {
		t.Fatal(err)
	}
	if err := cfg.RecordRunningAt(dir); err != nil {
		t.Fatal(err)
	}
	if !s.vmRunning() {
		t.Fatal("test guest is not marked running")
	}
	// Hold the operation lock so a broken guard cannot run guest commands.
	s.op.Lock()
	defer s.op.Unlock()
	for _, action := range []string{"install", "start", "update"} {
		path := "/api/chatgpt-desktop/" + action
		w := request(s, http.MethodPost, path, s.origin, "{}", true)
		if w.Code != http.StatusConflict || !strings.Contains(w.Body.String(), "等待客机连接就绪") {
			t.Errorf("%s while connecting: HTTP %d %s", action, w.Code, w.Body)
		}
	}
	s.ready, s.guestUpdateRequired = true, true
	w := request(s, http.MethodPost, "/api/chatgpt-desktop/start", s.origin, "{}", true)
	if w.Code != http.StatusConflict || !strings.Contains(w.Body.String(), "更新环境组件") {
		t.Fatalf("start with old components: HTTP %d %s", w.Code, w.Body)
	}
}

func TestCodexCageChatGPTDesktopReportsBrokenLauncher(t *testing.T) {
	if _, err := exec.LookPath("python3"); err != nil {
		t.Skip("python3 is required for the guest status script")
	}
	dir := t.TempDir()
	launcher := filepath.Join(dir, "chatgpt")
	for name, script := range map[string]string{
		"dpkg-query": "#!/bin/sh\nprintf 'install ok installed\\n26.1209.32027\\n'\n",
		"systemctl":  "#!/bin/sh\nprintf 'inactive\\n'\nexit 3\n",
	} {
		if err := os.WriteFile(filepath.Join(dir, name), []byte(script), 0o755); err != nil {
			t.Fatal(err)
		}
	}
	t.Setenv("PATH", dir+string(os.PathListSeparator)+os.Getenv("PATH"))
	script := strings.ReplaceAll(chatgptDesktopSnapshot, "/usr/bin/chatgpt", launcher)
	tests := []struct {
		name string
		mode os.FileMode
	}{
		{name: "missing"},
		{name: "not executable", mode: 0o644},
		{name: "executable", mode: 0o755},
	}
	for _, tc := range tests {
		t.Run(tc.name, func(t *testing.T) {
			if tc.mode != 0 {
				if err := os.WriteFile(launcher, []byte("#!/bin/sh\n"), tc.mode); err != nil {
					t.Fatal(err)
				}
				if err := os.Chmod(launcher, tc.mode); err != nil {
					t.Fatal(err)
				}
			}
			output, err := exec.Command("sh", "-c", script).CombinedOutput()
			var state chatgptDesktopState
			if err != nil || json.Unmarshal(output, &state) != nil {
				t.Fatalf("status failed: %v\n%s", err, output)
			}
			if !state.Installed || state.Running || state.Version != "26.1209.32027" || state.RepairRequired != (tc.mode != 0o755) {
				t.Fatalf("unexpected status: %s", output)
			}
		})
	}
}

func TestChatGPTDesktopTransitionsAndFailureReasons(t *testing.T) {
	dir := t.TempDir()
	for command, body := range map[string]string{
		"dpkg-query": "printf 'install ok installed\\n1.2.3\\n'",
		"systemctl":  `if [ "$1" = is-active ]; then echo "$STATE"; else echo "$RESULT"; fi`,
	} {
		if err := os.WriteFile(filepath.Join(dir, command), []byte("#!/bin/sh\n"+body+"\n"), 0755); err != nil {
			t.Fatal(err)
		}
	}
	t.Setenv("PATH", dir+string(os.PathListSeparator)+os.Getenv("PATH"))
	script := strings.NewReplacer("/run/cage-desktop/keyring-ready", filepath.Join(dir, "ready"), "/usr/bin/chatgpt", "/bin/true").Replace(chatgptDesktopSnapshot)
	for _, tc := range []struct {
		state, result, transition, reason string
		unlocked, running                 bool
	}{
		{"activating", "", "", "", false, false},
		{"activating", "", "activating", "", true, false},
		{"reloading", "", "", "", true, true},
		{"deactivating", "", "deactivating", "", false, false},
		{"failed", "timeout", "", "timeout", false, false},
		{"failed", "oom-kill", "", "oom-kill", false, false},
		{"failed", "unrecognized details", "", "", false, false},
	} {
		t.Run(tc.state+"-"+tc.result, func(t *testing.T) {
			t.Setenv("STATE", tc.state)
			t.Setenv("RESULT", tc.result)
			if tc.unlocked {
				if err := os.WriteFile(filepath.Join(dir, "ready"), nil, 0600); err != nil {
					t.Fatal(err)
				}
				defer os.Remove(filepath.Join(dir, "ready"))
			}
			out, err := exec.CommandContext(t.Context(), "sh", "-c", script).CombinedOutput()
			var state chatgptDesktopState
			if err != nil || json.Unmarshal(out, &state) != nil || state.Running != tc.running || state.Managed != (tc.running && tc.unlocked) || state.Transition != tc.transition || state.FailureReason != tc.reason {
				t.Fatalf("unexpected snapshot: %q %v", out, err)
			}
		})
	}
}
