package cli

import (
	"context"
	"errors"
	"fmt"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"testing"

	agentvm "github.com/sylvinus/agent-vm"
	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/host"
	"github.com/sylvinus/agent-vm/internal/state"
	"github.com/sylvinus/agent-vm/internal/vm"
	"github.com/sylvinus/agent-vm/internal/vm/vmtest"
	"github.com/sylvinus/agent-vm/internal/vmname"
)

// setupRun runs setup against a fake, with the host's prerequisites taken
// as met, and returns what the guest was given to run.
func setupRun(t *testing.T, args ...string) (*testEnv, int, []string) {
	t.Helper()
	te := newTestEnv(t, vmtest.New())
	host.CPUs = func() int { return 64 }
	host.MemGiB = func() int { return 256 }
	var stdin []string
	te.fake.ShellFunc = func(name string, o vm.ShellOpts) int {
		b, _ := io.ReadAll(o.Stdin)
		stdin = append(stdin, string(b))
		return 0
	}
	code := te.setupBase(append([]string{"setup"}, args...))
	return te, code, stdin
}

// setupBase is setup without the host's prerequisites, which a test host
// may lack.
func (te *testEnv) setupBase(args []string) int {
	te.stdout.Reset()
	te.stderr.Reset()
	te.fake.Calls = nil
	saved := skipPrereqs
	skipPrereqs = true
	defer func() { skipPrereqs = saved }()
	return te.main(context.Background(), args)
}

func exportsOf(t *testing.T, stdin []string) map[string]string {
	t.Helper()
	if len(stdin) == 0 || !strings.HasSuffix(stdin[0], agentvm.SetupScript) {
		t.Fatalf("the setup script was not run: %q", stdin)
	}
	m := map[string]string{}
	for _, l := range strings.Split(strings.TrimSuffix(stdin[0], agentvm.SetupScript), "\n") {
		if k, v, ok := strings.Cut(strings.TrimPrefix(l, "export AGENT_VM_INSTALL_"), "="); ok {
			m[k] = v
		}
	}
	return m
}

func on(m map[string]string) string {
	var out []string
	for _, n := range software {
		if m[strings.ToUpper(strings.ReplaceAll(n, "-", "_"))] == "1" {
			out = append(out, n)
		}
	}
	return strings.Join(out, ",")
}

func TestSetupPreinstall(t *testing.T) {
	for _, c := range []struct {
		args []string
		want string
	}{
		{[]string{"--preinstall=default"}, "python,node,docker,chromium,gh,opencode,codex,vibe,mcp-chrome"},
		{[]string{"--preinstall", "--disk", "20"}, "python,node,docker,chromium,gh,opencode,codex,vibe,mcp-chrome"},
		{[]string{"--preinstall=none"}, ""},
		{[]string{"--preinstall=all"}, strings.Join(software, ",")},
		{[]string{"--preinstall=python, docker,codex"}, "python,node,docker,codex"},
		{[]string{"--preinstall=code-opencode"}, "opencode,code-server,code-opencode"},
		{[]string{"--preinstall=code-vibe"}, "code-server,code-vibe"},
		// Codex needs npm: node goes in, and it is said.
		{[]string{"--preinstall=codex"}, "node,codex"},
	} {
		te, code, stdin := setupRun(t, c.args...)
		if code != 0 {
			t.Fatalf("%q: %d %s", c.args, code, te.out())
		}
		if got := on(exportsOf(t, stdin)); got != c.want {
			t.Errorf("%q: %s, want %s", c.args, got, c.want)
		}
		if c.want == "node,codex" && !strings.Contains(te.out(), "Enabling Node.js because Codex CLI requires npm.") {
			t.Errorf("node not said: %s", te.out())
		}
	}
	for _, name := range []string{"Claude", "claude", "code-claude"} {
		te, code, _ := setupRun(t, "--preinstall="+name)
		if code != exitUsage || !strings.Contains(te.out(), "Unknown preinstall name: "+name+" (names are lowercase)") || te.fake.CallLog() != "" {
			t.Errorf("unknown name: %s", te.out())
		}
	}
	te, code, _ := setupRun(t, "--reset")
	if code != exitUsage || !strings.Contains(te.out(), "Unknown option: --reset") {
		t.Errorf("--reset: %s", te.out())
	}
	for _, args := range [][]string{{"--rm"}, {"--scratch"}, {"--ssh-port=2222"}, {"--disk", "10G"}, {"--disk"}, {"--unsafe-writable-git"}, {"--unsafe-disable-security-prompts"}} {
		if te, code, _ = setupRun(t, args...); code != exitUsage || te.fake.CallLog() != "" {
			t.Errorf("%q: %d %s", args, code, te.out())
		}
	}
	te, code, _ = setupRun(t, "--help")
	if code != 0 || te.stdout.String() != setupHelp {
		t.Error("--help")
	}
}

// wizardRun is setupRun on a terminal, answering the wizard.
func wizardRun(t *testing.T, answers ...string) (*testEnv, []string) {
	t.Helper()
	te := newTestEnv(t, vmtest.New(), answers...)
	host.CPUs = func() int { return 64 }
	host.MemGiB = func() int { return 256 }
	var stdin []string
	te.fake.ShellFunc = func(name string, o vm.ShellOpts) int {
		b, _ := io.ReadAll(o.Stdin)
		stdin = append(stdin, string(b))
		return 0
	}
	if code := te.setupBase([]string{"setup"}); code != 0 {
		t.Fatalf("%d %s", code, te.out())
	}
	return te, stdin
}

func TestSetupWizard(t *testing.T) {
	// Enter everywhere: the default set and resources.
	te, stdin := wizardRun(t)
	if got := on(exportsOf(t, stdin)); got != strings.Join(defaultSoftware, ",") {
		t.Errorf("default: %s", got)
	}
	if b := te.fake.VMs[vmname.Template]; b.CPUs != 1 || b.Memory != 3<<30 || b.Disk != 10<<30 {
		t.Errorf("default resources: %+v", b)
	}
	if !strings.Contains(te.out(), "  Resources: CPUs: 1, Memory: 3 GiB, Disk: 10 GiB\n") {
		t.Errorf("resources not shown: %s", te.out())
	}

	// Each component: only the Codex extension, whose Chrome
	// DevTools MCP needs Node.js; code-server makes the default memory 4.
	te, stdin = wizardRun(t,
		"n",               // the default set
		"n", "y", "n", "", // OpenCode, Codex, Vibe, Pi
		"y", "2", // code-server, extension only
		"n", "y", "n", "y", "", // Docker, Chromium, gh, Chrome MCP, Playwright MCP
		"n", "y", "", "", // Python, Ruby, Rust, Go
		"n", "15", "", "3") // resources
	if got := on(exportsOf(t, stdin)); got != "node,ruby,chromium,code-server,code-codex,mcp-chrome" {
		t.Errorf("picked: %s", got)
	}
	if b := te.fake.VMs[vmname.Template]; b.CPUs != 3 || b.Memory != 4<<30 || b.Disk != 15<<30 {
		t.Errorf("resources: %+v", b)
	}
	if !strings.Contains(te.out(), "Node.js 24: yes (Chrome DevTools MCP uses npx)") || !strings.Contains(te.out(), "  agent-vm code\n") ||
		strings.Contains(te.out(), "  agent-vm codex\n") {
		t.Errorf("output: %s", te.out())
	}

	// OpenCode as extension only (keeps the required OpenCode CLI)
	te, stdin = wizardRun(t,
		"n",               // the default set
		"y", "n", "n", "", // OpenCode, Codex, Vibe, Pi
		"y", "2", // code-server, extension only
		"n", "n", "n", // Docker, Chromium, gh
		"n", "n", "", "", "", // Python, Node, Ruby, Rust, Go
		"", // resources
	)
	if got := on(exportsOf(t, stdin)); got != "opencode,code-server,code-opencode" {
		t.Errorf("opencode extension: %s", got)
	}
	if !strings.Contains(te.out(), "OpenCode's extension needs its command line: it stays installed.") {
		t.Errorf("note not shown: %s", te.out())
	}
}

// code-server makes the default memory 4, but --memory wins. No terminal:
// no wizard, the default set.
func TestSetupWizardMemory(t *testing.T) {
	te := newTestEnv(t, vmtest.New(), "n", "", "", "", "", "y")
	host.CPUs = func() int { return 64 }
	host.MemGiB = func() int { return 256 }
	if te.setupBase([]string{"setup", "--memory", "2"}) != 0 {
		t.Fatal(te.out())
	}
	if b := te.fake.VMs[vmname.Template]; b.Memory != 2<<30 || !strings.Contains(te.out(), "code-server (VS Code") {
		t.Errorf("--memory with code-server: %+v %s", b, te.out())
	}

	te, code, stdin := setupRun(t)
	if code != 0 || strings.Contains(te.out(), "setup wizard") || on(exportsOf(t, stdin)) != strings.Join(defaultSoftware, ",") {
		t.Errorf("no terminal: %d %s", code, te.out())
	}
}

func TestSetupFailures(t *testing.T) {
	for _, c := range []struct{ op, want string }{
		{"create", "Error: Failed to create base VM. Full log: "},
		{"start", "Error: Failed to start base VM. Full log: "},
		{"shell", "Error: Setup script failed. Full log: "},
	} {
		te := newTestEnv(t, vmtest.New())
		te.fake.FailOn = map[string]error{c.op: errors.New("boom")}
		if te.setupBase([]string{"setup", "--preinstall=none"}) != 1 || !strings.Contains(te.out(), c.want+te.state.Path("setup.log")) {
			t.Errorf("%s: %s", c.op, te.out())
		}
		if log, _ := os.ReadFile(te.state.Path("setup.log")); !strings.Contains(string(log), "boom") {
			t.Errorf("%s: log %q", c.op, log)
		}
		if _, err := os.Stat(te.state.Path(state.BaseVersion)); err == nil {
			t.Errorf("%s: ready marker", c.op)
		}
	}
	// A base that does not stop is not marked ready: Lima clones only a
	// stopped one.
	te := newTestEnv(t, vmtest.New())
	te.fake.Sticky[building] = true
	if te.setupBase([]string{"setup", "--preinstall=none"}) != 1 || !strings.Contains(te.out(), "the new base VM is set up but did not stop") {
		t.Errorf("running base: %s", te.out())
	}
	if _, err := os.Stat(te.state.Path(state.BaseVersion)); err == nil {
		t.Error("a running base was marked ready")
	}
}

// Said only to someone with VMs cloned from the previous base.
func TestSetupExistingNote(t *testing.T) {
	const note = "Existing VMs were not updated"
	te, _, _ := setupRun(t, "--preinstall=none")
	if strings.Contains(te.out(), note) {
		t.Errorf("no VM, but: %s", te.out())
	}
	te.fake.VMs["proj-deadbeef"] = &vm.Instance{Name: "proj-deadbeef", Status: vm.Stopped}
	if te.setupBase([]string{"setup", "--preinstall=none"}) != 0 || !strings.Contains(te.out(), note) {
		t.Errorf("with a VM: %s", te.out())
	}
}

func TestSetupBase(t *testing.T) {
	te, code, stdin := setupRun(t, "--preinstall=none", "--disk", "12", "--memory=5", "--cpus", "2")
	if code != 0 {
		t.Fatalf("%d %s", code, te.out())
	}
	base := te.fake.VMs[vmname.Template]
	if base == nil || base.Status != vm.Stopped || base.CPUs != 2 || base.Memory != 5<<30 || base.Disk != 12<<30 || len(base.Mounts) != 0 {
		t.Fatalf("base: %+v", base)
	}
	if !strings.HasPrefix(te.fake.CallLog(), "delete base-building\ncreate base-building template:debian-13\nstart base-building\nshell base-building bash -l\nstop base-building\ndelete base\nclone base-building base\ndelete base-building") {
		t.Errorf("calls:\n%s", te.fake.CallLog())
	}
	if len(stdin) != 1 {
		t.Errorf("guest stdin: %q", stdin)
	}
	if te.state.Read(state.BaseBuiltBy) == "" || te.state.Read(state.BaseVersion) == "" {
		t.Error("markers not written")
	}
	if !strings.Contains(te.out(), "Base VM ready.") || strings.Contains(te.out(), "agent-vm codex") {
		t.Errorf("output: %s", te.out())
	}
	// The user's setup.sh, CRs dropped, under zsh; a failure fails setup and
	// leaves no marker.
	os.WriteFile(te.state.Path("setup.sh"), []byte("echo x\r\n"), 0o644)
	var got []string
	te.fake.ShellFunc = func(name string, o vm.ShellOpts) int {
		b, _ := io.ReadAll(o.Stdin)
		got = append(got, strings.Join(o.Args, " ")+": "+string(b))
		if o.Args[0] == "zsh" {
			return 1
		}
		return 0
	}
	if te.setupBase([]string{"setup", "--preinstall=none"}) != 1 || !strings.Contains(te.out(), "Custom setup script failed") {
		t.Errorf("failing setup.sh: %s", te.out())
	}
	if len(got) != 2 || got[1] != "zsh -l: echo x\n" {
		t.Errorf("setup.sh: %q", got)
	}
	// The base from before is untouched.
	if _, err := os.Stat(te.state.Path(state.BaseVersion)); err != nil || te.fake.VMs[vmname.Template] == nil {
		t.Error("a failed setup took the base from before")
	}
	// Lima's override.yaml: nothing made.
	cfg := filepath.Join(LimaHome(te.state), "_config")
	os.MkdirAll(cfg, 0o755)
	os.WriteFile(filepath.Join(cfg, "override.yaml"), []byte("mounts: []\n"), 0o644)
	te.fake.Calls = nil
	if te.setupBase([]string{"setup", "--preinstall=none"}) != 1 || !strings.Contains(te.out(), "override.yaml adds to every VM's config") || te.fake.CallLog() != "" {
		t.Errorf("override.yaml: %s\n%s", te.out(), te.fake.CallLog())
	}
}

func TestCageCustomSetupUsesBashRegardlessOfGuestLoginShell(t *testing.T) {
	te, code, _ := setupRun(t, "--preinstall=none")
	if code != 0 {
		t.Fatal(te.out())
	}
	t.Setenv("CLAUDE_CAGE_CONFIG", filepath.Join(t.TempDir(), "config.json"))
	if err := os.WriteFile(te.state.Path("setup.sh"), []byte("set -euo pipefail\nlocal_marker=ready\n"), 0600); err != nil {
		t.Fatal(err)
	}
	var commands []string
	te.fake.ShellFunc = func(_ string, options vm.ShellOpts) int {
		_, _ = io.Copy(io.Discard, options.Stdin)
		commands = append(commands, strings.Join(options.Args, " "))
		return 0
	}
	if result := te.setupBase([]string{"setup", "--preinstall=none"}); result != 0 {
		t.Fatalf("%d: %s", result, te.out())
	}
	if len(commands) != 2 || commands[1] != "bash -l" {
		t.Fatalf("Cage script ran in the guest login shell: %v", commands)
	}
}

func TestCageBaseToolsMatchContainer(t *testing.T) {
	t.Setenv("CLAUDE_CAGE_CONFIG", filepath.Join(t.TempDir(), "config.json"))
	te, code, scripts := setupRun(t, "--preinstall="+CageBaseTools)
	if code != 0 {
		t.Fatalf("VM setup failed: %s", te.out())
	}
	if !strings.Contains(te.out(), "Codex Cage workbench") || strings.Contains(te.out(), "agent-vm code") || strings.Contains(te.out(), "--reset") {
		t.Fatalf("unexpected instructions after Cage setup: %s", te.out())
	}
	flags := exportsOf(t, scripts)
	if got := on(flags); got != "python,node,chromium,gh,code-server" {
		t.Fatalf("unexpected selection for fresh installs: %s", got)
	}
	if !strings.HasSuffix(scripts[0], CageBaseToolExports()+agentvm.SetupScript) {
		t.Fatal("VM and container base scripts differ")
	}
	// Only a resumed build should request unconditional configuration.
	prelude, _, ok := strings.Cut(scripts[0], cage.DebianPrepareScript)
	if !ok || strings.Contains(prelude, "CAGE_SETUP_RESUME=1") {
		t.Fatal("fresh installation attempted to recover a previous transaction")
	}
}

func TestCageSetupResumesExistingBuild(t *testing.T) {
	t.Setenv("CLAUDE_CAGE_CONFIG", filepath.Join(t.TempDir(), "config.json"))
	te := newTestEnv(t, vmtest.New())
	te.fake.VMs[building] = &vm.Instance{Name: building, Status: vm.Stopped, CPUs: 2, Memory: 4 << 30, Disk: 24 << 30}
	var script string
	te.fake.ShellFunc = func(_ string, options vm.ShellOpts) int {
		data, _ := io.ReadAll(options.Stdin)
		script = string(data)
		return 0
	}
	if code := te.setupBase([]string{"setup", "--preinstall=none"}); code != 0 {
		t.Fatalf("resume failed: %s", te.out())
	}
	log := te.fake.CallLog()
	if strings.Contains(log, "create base-building") || !strings.Contains(log, "clone base-building base") {
		t.Fatalf("partial build was recreated instead of resumed: %s", log)
	}
	prelude, _, ok := strings.Cut(script, cage.APTBootstrapScript)
	if !ok || !strings.Contains(prelude, "CAGE_SETUP_RESUME=1") || !strings.Contains(prelude, "dpkg --configure -a") {
		t.Fatal("resumed setup did not recover dpkg before the APT bootstrap")
	}
}

func TestCageSetupInterruptedPackageConfiguration(t *testing.T) {
	if _, err := exec.LookPath("dpkg"); err != nil {
		t.Skip("requires dpkg")
	}
	t.Setenv(cage.ConfigEnv, filepath.Join(t.TempDir(), "config.json"))
	prelude, _, ok := strings.Cut(cageInstallEnv(true), cage.APTBootstrapScript)
	if !ok {
		t.Fatal("missing APT bootstrap")
	}
	// Run the guest's prelude against a private dpkg database. The pending
	// package has no files or maintainer scripts. No sudo or network is used.
	root := t.TempDir()
	db := filepath.Join(root, "var/lib/dpkg")
	for path, content := range map[string]string{
		"status": "", "info/guest-tool.list": "",
		"updates/0000": "Package: guest-tool\nStatus: install ok unpacked\nArchitecture: all\nVersion: 1\nMaintainer: Test <test@example.invalid>\nDescription: interrupted installation\n\n",
	} {
		name := filepath.Join(db, path)
		if err := os.MkdirAll(filepath.Dir(name), 0755); err != nil {
			t.Fatal(err)
		}
		if err := os.WriteFile(name, []byte(content), 0600); err != nil {
			t.Fatal(err)
		}
	}
	run := func() ([]byte, error) {
		cmd := exec.Command("sh")
		cmd.Env = append(os.Environ(), "FIXTURE="+root)
		cmd.Stdin = strings.NewReader(`sudo() {
  if read -r line; then exit 92; fi
  case "$*" in
    'env DEBIAN_FRONTEND=noninteractive dpkg --configure -a')
      dpkg --root="$FIXTURE" --log="$FIXTURE/dpkg.log" --force-not-root --configure -a ;;
    *' apt-get '*' -qq check')
      grep -qx 'Status: install ok installed' "$FIXTURE/var/lib/dpkg/status" ;;
    *) exit 91 ;;
  esac
}
` + prelude + "echo ready-for-apt\n")
		return cmd.CombinedOutput()
	}
	out, err := run()
	status, _ := os.ReadFile(filepath.Join(db, "status"))
	if err != nil || !strings.Contains(string(out), "ready-for-apt") || !strings.Contains(string(status), "Status: install ok installed") {
		t.Fatalf("recovery failed: %v %s %s", err, out, status)
	}
	if err := os.WriteFile(filepath.Join(db, "updates/0000"), []byte("broken journal\n"), 0600); err != nil {
		t.Fatal(err)
	}
	if out, err := run(); err == nil || strings.Contains(string(out), "ready-for-apt") {
		t.Fatalf("continued after dpkg failed: %v %s", err, out)
	}
}

func TestCageSetupRepairsTruncatedNodeSourceBeforePackageRecovery(t *testing.T) {
	t.Setenv(cage.ConfigEnv, filepath.Join(t.TempDir(), "config.json"))
	const source = "deb [arch=arm64 signed-by=/etc/apt/keyrings/nodesource.asc] https://deb.nodesource.com/node_24.x nodistro "
	const pin = "Package: nodejs\nPin: origin deb.nodesource.com\nPin-Priority: "
	for _, tc := range []struct {
		name, source, pin       string
		resume, remove, symlink bool
	}{
		{"interrupted", source, pin, true, true, false},
		{"complete", source + "main\n", pin + "600\n", true, false, false},
		{"custom", "deb https://example.invalid stable main\n", pin + "60", true, false, false},
		{"unrelated-damage", source[:25] + "x", "Package: nodejs\nPin: custom", true, false, false},
		{"symlink", source[:25], pin + "600", true, false, true},
		{"fresh", source, pin, false, false, false},
	} {
		t.Run(tc.name, func(t *testing.T) {
			prelude, _, ok := strings.Cut(cageInstallEnv(tc.resume), cage.APTBootstrapScript)
			if !ok {
				t.Fatal("missing APT bootstrap")
			}
			prelude = strings.NewReplacer(
				"/etc/apt/sources.list.d/nodesource.list", "fixture.list",
				"/etc/apt/preferences.d/nodejs", "fixture.pin",
				". /etc/os-release", "ID=fixture; VERSION_ID=13",
			).Replace(prelude)
			cmd := exec.Command("sh")
			cmd.Dir = t.TempDir()
			cmd.Env = append(os.Environ(), "NODE_LIST="+tc.source, "NODE_PIN="+tc.pin,
				fmt.Sprintf("REMOVE=%t", tc.remove), fmt.Sprintf("LINK=%t", tc.symlink))
			cmd.Stdin = strings.NewReader(`set -e
printf '%s' "$NODE_LIST" > fixture.list
printf '%s' "$NODE_PIN" > fixture.pin
if [ "$LINK" = true ]; then
  mv fixture.list linked.list
  ln -s linked.list fixture.list
fi
assert_files() {
  if [ "$REMOVE" = true ]; then
    [ ! -e fixture.list ] && [ ! -e fixture.pin ] || return 1
  else
    printf '%s' "$NODE_LIST" | cmp - fixture.list || return 1
    printf '%s' "$NODE_PIN" | cmp - fixture.pin || return 1
    if [ "$LINK" = true ]; then [ -L fixture.list ] || return 1; fi
  fi
}
dpkg() { [ "$*" = --print-architecture ] && printf 'arm64\n'; }
sudo() {
  case "$*" in
    'rm -f fixture.list'|'rm -f fixture.pin') "$@" ;;
    'env DEBIAN_FRONTEND=noninteractive dpkg --configure -a'|*' apt-get '*' -qq check') assert_files || return 93 ;;
    *) return 99 ;;
  esac
}
` + prelude + "\nassert_files\n")
			if out, err := cmd.CombinedOutput(); err != nil {
				t.Fatalf("NodeSource recovery before dpkg: %v\n%s", err, out)
			}
		})
	}
}

func TestCageSetupPreservesBuildOnInspectionFailure(t *testing.T) {
	t.Setenv("CLAUDE_CAGE_CONFIG", filepath.Join(t.TempDir(), "config.json"))
	te := newTestEnv(t, vmtest.New())
	te.fake.VMs[building] = &vm.Instance{Name: building, Status: vm.Stopped}
	te.fake.Err = errors.New("inspection temporarily unavailable")
	if code := te.setupBase([]string{"setup", "--preinstall=" + CageBaseTools}); code != 1 || !strings.Contains(te.out(), "Retry setup to resume") {
		t.Fatalf("inspection failure: %d %s", code, te.out())
	}
	if log := te.fake.CallLog(); log != "" {
		t.Fatalf("setup attempted to modify an unreadable build: %s", log)
	}
	te.fake.Err = nil
	if code := te.setupBase([]string{"setup", "--preinstall=" + CageBaseTools}); code != 0 || strings.Contains(te.fake.CallLog(), "create base-building") {
		t.Fatalf("retry did not resume the build: %d %s", code, te.out())
	}
}

func TestCageSetupPreservesDiskWhenVMConfigIsMissing(t *testing.T) {
	for _, name := range []string{building, vmname.Template} {
		t.Run(name, func(t *testing.T) {
			t.Setenv("CLAUDE_CAGE_CONFIG", filepath.Join(t.TempDir(), "config.json"))
			te := newTestEnv(t, vmtest.New())
			dir := filepath.Join(LimaHome(te.state), name)
			if err := os.MkdirAll(dir, 0700); err != nil {
				t.Fatal(err)
			}
			path := filepath.Join(dir, "diffdisk")
			if err := os.WriteFile(path, []byte("retained"), 0600); err != nil {
				t.Fatal(err)
			}
			code := te.setupBase([]string{"setup", "--preinstall=none"})
			if data, err := os.ReadFile(path); err != nil || string(data) != "retained" {
				t.Fatalf("lost existing VM file: %v, %q", err, data)
			}
			if code != 1 || !strings.Contains(te.out(), "lima.yaml") || strings.Contains(te.fake.CallLog(), "delete "+name+"\n") {
				t.Fatalf("replaced existing disk: %d %s %s", code, te.fake.CallLog(), te.out())
			}
		})
	}
}
