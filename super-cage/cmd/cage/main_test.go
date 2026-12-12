package main

import (
	"bytes"
	"crypto/sha256"
	"errors"
	"fmt"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"runtime"
	"slices"
	"strings"
	"testing"
	"unicode/utf16"

	"github.com/sylvinus/agent-vm/internal/cage"
	"github.com/sylvinus/agent-vm/internal/cli"
	"github.com/sylvinus/agent-vm/internal/version"
)

func TestEntryDropsInheritedUnsafeSwitchesBeforeDispatch(t *testing.T) {
	// A benign early-return command exercises the entry boundary without a VM,
	// Git configuration changes, or access to the user's Cage profile.
	unsafe := []string{
		"AGENT_VM_UNSAFE_OPEN_NETWORK",
		"AGENT_VM_UNSAFE_WRITABLE_GIT",
		"AGENT_VM_UNSAFE_DISABLE_SECURITY_PROMPTS",
	}
	for _, name := range unsafe {
		t.Setenv(name, "1")
	}
	t.Setenv("CLAUDE_CAGE_CONFIG", "/not-accessed-by-help/config.json")
	previous := os.Args
	os.Args = []string{"cage", "help"}
	t.Cleanup(func() { os.Args = previous })
	if code := run(); code != 0 {
		t.Fatalf("help returned %d", code)
	}
	for _, name := range unsafe {
		if _, exists := os.LookupEnv(name); exists {
			t.Errorf("%s survived the Cage entry point", name)
		}
	}
	if got := os.Getenv("CLAUDE_CAGE_CONFIG"); got != "/not-accessed-by-help/config.json" {
		t.Errorf("profile selection changed: %q", got)
	}
}

func TestGuestServiceStartStreamsScriptAndPreservesInteractiveInput(t *testing.T) {
	script := cage.DefaultConfig().StartScript()
	t.Logf("service payload: %d bytes, %d UTF-16 code units", len(script), len(utf16.Encode([]rune(script))))
	if len(utf16.Encode([]rune(script))) <= 32767 {
		t.Fatal("fixture no longer exercises the Windows command-line limit")
	}
	input := strings.NewReader("interactive input must remain available")
	var output, stderr bytes.Buffer
	stdio := cli.IO{Stdin: input, Stdout: &output, Stderr: &stderr}
	code := runGuestServiceStart(script, stdio, func(args []string, streams cli.IO) int {
		if !slices.Equal(args, []string{"run", "bash", "-s"}) {
			t.Fatalf("unexpected service command: %q", args)
		}
		// Use a real child process to verify transport on Windows without
		// executing guest provisioning against the host filesystem.
		cmd := exec.Command(os.Args[0], append([]string{"-test.run=^TestGuestServiceScriptCaptureProcess$", "--"}, args...)...)
		cmd.Env = append(os.Environ(), "CAGE_TEST_SCRIPT_CAPTURE=1")
		cmd.Stdin, cmd.Stdout, cmd.Stderr = streams.Stdin, streams.Stdout, streams.Stderr
		err := cmd.Run()
		var exit *exec.ExitError
		if errors.As(err, &exit) {
			return exit.ExitCode()
		}
		if err != nil {
			t.Fatal(err)
		}
		return 0
	})
	if code != 17 || output.String() != fmt.Sprintf("%x", sha256.Sum256([]byte(script))) {
		t.Fatalf("script transport or exit status changed: code=%d stdout=%q stderr=%q", code, output.String(), stderr.String())
	}
	remaining, err := io.ReadAll(stdio.Stdin)
	if err != nil || string(remaining) != "interactive input must remain available" {
		t.Fatalf("internal service startup consumed interactive stdin: %q, %v", remaining, err)
	}
}

func TestGuestServiceScriptCaptureProcess(t *testing.T) {
	if os.Getenv("CAGE_TEST_SCRIPT_CAPTURE") != "1" {
		t.Skip("helper process for script transport")
	}
	data, err := io.ReadAll(os.Stdin)
	if err != nil {
		os.Exit(18)
	}
	fmt.Printf("%x", sha256.Sum256(data))
	os.Exit(17)
}

// TestStatelessCommandsNeedNoProfile covers what an installer or a packaging
// script runs before a profile exists: these commands must answer without
// reading, creating or logging into the Cage profile.
func TestStatelessCommandsNeedNoProfile(t *testing.T) {
	if version.Version == "" {
		t.Fatal("this test build has no version")
	}
	cases := []struct {
		name       string
		args       []string
		wantCode   int
		wantStdout string
		wantStderr string
	}{
		{name: "help", args: []string{"help"}, wantStdout: "Codex Cage"},
		{name: "short help", args: []string{"-h"}, wantStdout: "Codex Cage"},
		{name: "retired command", args: []string{"claude"}, wantCode: 2, wantStderr: "cage codex"},
		{name: "login arguments", args: []string{"login", "extra"}, wantCode: 2, wantStderr: "Usage: cage login"},
		{name: "setup help", args: []string{"setup", "--help"}, wantStdout: "Usage: cage setup"},
		{name: "fixed tools", args: []string{"setup", "--preinstall=all"}, wantCode: 2, wantStderr: "base tools"},
		{name: "fixed tools separate value", args: []string{"setup", "--preinstall", "default"}, wantCode: 2, wantStderr: "base tools"},
		{name: "version", args: []string{"version"}, wantStdout: version.Version},
		{name: "long version", args: []string{"--version"}, wantStdout: version.Version},
		{name: "short version", args: []string{"-V"}, wantStdout: version.Version},
		{name: "version gate met", args: []string{"version", "--min", "0.0.0"}},
		{name: "version gate missed", args: []string{"version", "--min", "99.0.0"}, wantCode: 1, wantStderr: "Update it:  update Codex Cage"},
		{name: "licenses", args: []string{"licenses"}, wantStdout: "MIT License"},
		{name: "licenses usage", args: []string{"licenses", "x"}, wantCode: 2, wantStderr: "Usage: cage licenses"},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			profileDir := filepath.Join(t.TempDir(), "profile")
			home := t.TempDir()
			t.Setenv("CLAUDE_CAGE_CONFIG", filepath.Join(profileDir, "config.json"))
			t.Setenv("HOME", home)

			previous := os.Args
			os.Args = append([]string{"cage"}, tc.args...)
			t.Cleanup(func() { os.Args = previous })

			code, stdout, stderr := captureRun(t, run)
			if code != tc.wantCode {
				t.Fatalf("exit %d, want %d (stdout %q, stderr %q)", code, tc.wantCode, stdout, stderr)
			}
			if tc.wantStdout != "" && !strings.Contains(stdout, tc.wantStdout) {
				t.Errorf("stdout %q does not contain %q", stdout, tc.wantStdout)
			}
			if tc.wantStderr != "" && !strings.Contains(stderr, tc.wantStderr) {
				t.Errorf("stderr %q does not contain %q", stderr, tc.wantStderr)
			}
			// The license texts name agent-vm as an upstream; messages must not.
			if strings.Contains(stderr, "agent-vm") {
				t.Errorf("a Cage message names agent-vm: %q", stderr)
			}
			if _, err := os.Stat(profileDir); !errors.Is(err, os.ErrNotExist) {
				t.Errorf("profile directory was created: %v", err)
			}
			if _, err := os.Stat(filepath.Join(home, ".claude-cage")); !errors.Is(err, os.ErrNotExist) {
				t.Errorf("home profile was created")
			}
		})
	}
}

// captureRun redirects the process streams for the entry point, which writes
// through os.Stdout, os.Stderr and cli.Stdio.
func captureRun(t *testing.T, fn func() int) (int, string, string) {
	t.Helper()
	directory := t.TempDir()
	stdout, err := os.Create(filepath.Join(directory, "stdout"))
	if err != nil {
		t.Fatal(err)
	}
	stderr, err := os.Create(filepath.Join(directory, "stderr"))
	if err != nil {
		t.Fatal(err)
	}
	previousStdout, previousStderr := os.Stdout, os.Stderr
	os.Stdout, os.Stderr = stdout, stderr
	defer func() { os.Stdout, os.Stderr = previousStdout, previousStderr }()

	code := fn()
	for _, file := range []*os.File{stdout, stderr} {
		if err := file.Close(); err != nil {
			t.Fatal(err)
		}
	}
	out, err := os.ReadFile(stdout.Name())
	if err != nil {
		t.Fatal(err)
	}
	errOut, err := os.ReadFile(stderr.Name())
	if err != nil {
		t.Fatal(err)
	}
	return code, string(out), string(errOut)
}
func TestCageContainerBaseTools(t *testing.T) {
	script, err := containerInstallScript("tools")
	if err != nil {
		t.Fatal(err)
	}
	for _, name := range []string{"PYTHON", "NODE", "CHROMIUM", "GH", "CODE_SERVER"} {
		if !strings.Contains(script, "export AGENT_VM_INSTALL_"+name+"=1\n") {
			t.Errorf("fresh cloud environments would omit %s", name)
		}
	}
	for _, retired := range []string{"INSTALL_CLAUDE", "INSTALL_CODE_CLAUDE", "cage_install_tool claude", "claude.ai/install.sh", "anthropic.claude-code"} {
		if strings.Contains(script, retired) {
			t.Errorf("base installation still contains %q", retired)
		}
	}
	for _, name := range []string{"CODEX", "CODE_CODEX", "OPENCODE", "VIBE", "PI"} {
		if !strings.Contains(script, "export AGENT_VM_INSTALL_"+name+"=0\n") {
			t.Errorf("unexpected preinstalled client %s", name)
		}
	}
}

func TestCodexGuestCommand(t *testing.T) {
	for _, tc := range []struct {
		args []string
		want []string
	}{
		{[]string{"login"}, []string{"login", "--device-auth"}},
		{[]string{"codex"}, nil},
		{[]string{"codex", "exec", "fix lint errors", "--json"}, []string{"exec", "fix lint errors", "--json"}},
		{[]string{"codex", "--reset", "--rm"}, []string{"--reset", "--rm"}},
	} {
		got := codexGuestCommand(tc.args)
		want := append([]string{"/usr/local/bin/cage-codex-account", "auto"}, tc.want...)
		if !slices.Equal(got, want) {
			t.Errorf("%q: got %q, want %q", tc.args, got, want)
		}
	}
}

// Exercise the guest helper with an isolated HOME and a local substitute for
// the CLI. No package installation, account or network access is needed.
func TestCodexGuestDeviceLoginAndLaunch(t *testing.T) {
	if runtime.GOOS == "windows" {
		t.Skip("the guest helper runs on Linux")
	}
	python, err := exec.LookPath("python3")
	if err != nil {
		t.Skip("python3 unavailable")
	}
	home := t.TempDir()
	bin := filepath.Join(home, ".local", "bin")
	if err := os.MkdirAll(bin, 0700); err != nil {
		t.Fatal(err)
	}
	helper, err := filepath.Abs(filepath.Join("..", "..", "internal", "cage", "codex-account.py"))
	if err != nil {
		t.Fatal(err)
	}
	run := func(args ...string) (string, error) {
		argv := codexGuestCommand(args)
		cmd := exec.Command(python, append([]string{"-I", "-B", helper}, argv[1:]...)...)
		// Do not inherit routing settings from the checkout or its parents.
		// The substitute only prints arguments. All state stays in home.
		cmd.Dir = "/"
		cmd.Env = []string{"HOME=" + home, "PATH=" + bin, "TMPDIR=" + home}
		out, err := cmd.CombinedOutput()
		return string(out), err
	}
	var exit *exec.ExitError
	if out, err := run("login"); !errors.As(err, &exit) || exit.ExitCode() != 127 {
		t.Fatalf("missing CLI: %v %q", err, out)
	}
	if err := os.WriteFile(filepath.Join(bin, "codex"), []byte("#!/bin/sh\nprintf '%s\\n' \"$@\"\n"), 0700); err != nil {
		t.Fatal(err)
	}
	if out, err := run("login"); err != nil || out != "login\n--device-auth\n" {
		t.Fatalf("device login: %v %q", err, out)
	}
	if out, err := run("codex", "exec", "fix lint errors", "--json"); err != nil || out != "exec\nfix lint errors\n--json\n" {
		t.Fatalf("guest launch: %v %q", err, out)
	}
}
