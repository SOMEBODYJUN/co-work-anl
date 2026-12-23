package cage

import (
	"context"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"syscall"
	"testing"
	"time"
)

// Exercise the actual Pulse module without hardware, user configuration,
// network or access to the local sound server.
func TestGuestPulseLoadsMicrophoneAfterStalePipe(t *testing.T) {
	pulse, err := exec.LookPath("pulseaudio")
	if err != nil || os.Getuid() == 0 {
		t.Skip("needs unprivileged PulseAudio")
	}
	dir := t.TempDir()
	_, script, ok := strings.Cut(guestAudio, "<<'PULSE'\n")
	if !ok {
		t.Fatal("Pulse script not found")
	}
	script, _, _ = strings.Cut(script, "\nPULSE\n")
	var lines []string
	for _, line := range strings.Split(script, "\n") {
		if !strings.Contains(line, "module-native-protocol-unix") {
			lines = append(lines, strings.ReplaceAll(line, "/var/lib/cage-audio/", ""))
		}
	}
	config := filepath.Join(dir, "audio.pa")
	if err := os.WriteFile(config, []byte(strings.Join(lines, "\n")+"\nlist-sources\nexit\n"), 0600); err != nil {
		t.Fatal(err)
	}
	_, cleanup, _ := strings.Cut(guestAudio, "ExecStartPre=")
	cleanup, _, _ = strings.Cut(cleanup, "\n")
	if cleanup != "/usr/bin/rm -f /var/lib/cage-audio/microphone.pcm" {
		t.Fatalf("unrecognized FIFO cleanup %q", cleanup)
	}
	stale := filepath.Join(dir, "microphone.pcm")
	if err := syscall.Mkfifo(stale, 0600); err != nil {
		t.Fatal(err)
	}
	remove := exec.Command("/usr/bin/rm", "-f", stale)
	remove.Dir = dir
	if err := remove.Run(); err != nil {
		t.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 5*time.Second)
	defer cancel()
	cmd := exec.CommandContext(ctx, pulse, "-n", "--daemonize=no", "--disable-shm=true",
		"--realtime=no", "--high-priority=no", "--use-pid-file=no", "--file="+config)
	cmd.Dir = dir
	cmd.Env = []string{"HOME=" + dir, "PULSE_RUNTIME_PATH=" + filepath.Join(dir, "runtime"),
		"PULSE_STATE_PATH=" + filepath.Join(dir, "state"), "LC_ALL=C"}
	output, err := cmd.CombinedOutput()
	if err != nil || !strings.Contains(string(output), "name: <cage_microphone>") || !strings.Contains(string(output), "s16le 1ch 48000Hz") {
		t.Fatalf("Pulse did not load mono microphone: %v\n%s", err, output)
	}
}
