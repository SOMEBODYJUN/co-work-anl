package cage

import (
	"strings"
	"testing"
)

func TestGuestAudioProvisioningCreatesTheSessionUserBeforeOwnership(t *testing.T) {
	steps := []string{
		"sudo useradd --create-home --home-dir /home/cage --shell /bin/bash cage\n",
		"sudo useradd --create-home --home-dir /home/cage-browser --shell /bin/bash cage-browser\n",
		"getent group cage-audio >/dev/null || sudo groupadd --system cage-audio",
		"sudo install -d -m 0710 -o cage -g cage-firefox /var/lib/cage-firefox-audio",
		"sudo install -d -m 0750 -o cage -g cage-audio /run/cage-audio",
		"sudo install -d -m 0700 -o cage -g cage-audio /var/lib/cage-audio",
	}
	remaining := guestAudio
	for _, step := range steps {
		_, rest, ok := strings.Cut(remaining, step)
		if !ok {
			t.Fatalf("guest audio setup misses %q in order", step)
		}
		remaining = rest
	}
}

func TestGuestMicrophoneRequiresPulseCreatedSourceAndPrivateFirefoxSocket(t *testing.T) {
	if strings.Contains(guestAudio, "mkfifo") || strings.Contains(guestAudio, "-G cage-audio cage-firefox") {
		t.Fatal("do not pre-create Pulse's FIFO or grant Firefox the clipboard group")
	}
	for _, want := range []string{
		"ExecStartPre=/usr/bin/rm -f /var/lib/cage-audio/microphone.pcm",
		"test -p /var/lib/cage-audio/microphone.pcm",
		"socket=/var/lib/cage-firefox-audio/native auth-anonymous=0 auth-cookie-enabled=0 auth-group-enable=1 auth-group=cage-firefox",
		"sudo -u cage-firefox pactl --server=unix:/var/lib/cage-firefox-audio/native get-default-source",
	} {
		if !strings.Contains(guestAudio, want) {
			t.Fatalf("missing audio check %q", want)
		}
	}
	if !strings.Contains(firefoxSession, "export PULSE_SERVER=unix:/var/lib/cage-firefox-audio/native") {
		t.Fatal("Firefox cannot reach its audio endpoint")
	}
}
