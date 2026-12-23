package workbench

import (
	"bytes"
	"context"
	"io"
	"os"
	"os/exec"
	"path/filepath"
	"strings"
	"syscall"
	"testing"
	"time"
)

func TestMicrophoneRequiresLivePipeBeforeSendingPCM(t *testing.T) {
	if _, err := os.Stat("/usr/bin/python3"); err != nil {
		t.Skip("needs guest Python 3")
	}
	for _, state := range []string{"missing", "regular", "orphan", "link", "live"} {
		t.Run(state, func(t *testing.T) {
			ctx, cancel := context.WithTimeout(context.Background(), 3*time.Second)
			defer cancel()
			dir := t.TempDir()
			path := filepath.Join(dir, "input")
			payload := bytes.Repeat([]byte{8, 9}, 480)
			var pipe *os.File
			switch state {
			case "regular":
				if err := os.WriteFile(path, []byte("unchanged"), 0600); err != nil {
					t.Fatal(err)
				}
			case "orphan", "link", "live":
				if err := syscall.Mkfifo(path, 0600); err != nil {
					t.Fatal(err)
				}
				if state == "orphan" {
					break
				}
				var err error
				pipe, err = os.OpenFile(path, os.O_RDONLY|syscall.O_NONBLOCK, 0)
				if err != nil {
					t.Fatal(err)
				}
				defer pipe.Close()
				if state == "link" {
					path = filepath.Join(dir, "link")
					if err := os.Symlink("input", path); err != nil {
						t.Fatal(err)
					}
				}
			}
			command := strings.Replace(audioInputCommand, "/var/lib/cage-audio/microphone.pcm", filepath.Base(path), 1)
			cmd := exec.CommandContext(ctx, "/bin/sh", "-c", command)
			cmd.Dir = dir
			cmd.Stdin = bytes.NewReader(payload)
			out, err := cmd.Output()
			if ctx.Err() != nil {
				t.Fatal("guest script blocked waiting for Pulse")
			}
			if state == "live" {
				if err != nil || readMicrophoneReady(bytes.NewReader(out)) != nil {
					t.Fatalf("not ready: %s %v", out, err)
				}
				got, err := io.ReadAll(pipe)
				if err != nil || !bytes.Equal(got, payload) {
					t.Fatal("PCM changed", err)
				}
				return
			}
			if err == nil || len(out) != 0 {
				t.Fatal("inactive pipe should not be acknowledged")
			}
			if state == "missing" {
				if _, err := os.Stat(path); !os.IsNotExist(err) {
					t.Fatal("stored microphone data to disk")
				}
			}
			if state == "regular" {
				if got, err := os.ReadFile(path); err != nil || string(got) != "unchanged" {
					t.Fatal("overwrote file", err)
				}
			}
		})
	}
}
