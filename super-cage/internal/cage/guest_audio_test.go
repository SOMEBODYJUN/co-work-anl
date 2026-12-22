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
		"sudo install -d -m 0750 -o cage -g cage-audio /run/cage-audio /var/lib/cage-audio",
		"sudo chown --reference=/var/lib/cage-audio /var/lib/cage-audio/microphone.pcm",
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
