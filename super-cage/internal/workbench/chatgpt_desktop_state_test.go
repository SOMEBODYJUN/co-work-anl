package workbench

import (
	"encoding/json"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"
)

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
