package cage

import (
	"strings"
	"testing"
)

func TestGuestAudioProvisioningCreatesTheSessionUserBeforeOwnership(t *testing.T) {
	user := "for account in cage cage-browser; do\n  if ! id \"$account\" >/dev/null 2>&1; then\n    sudo useradd --create-home --shell /bin/bash \"$account\"\n  fi\ndone"
	group := "getent group cage-audio >/dev/null || sudo groupadd --system cage-audio"
	chown := "sudo chown cage:cage-audio /var/lib/cage-audio/microphone.pcm"
	userAt := strings.Index(guestAudio, user)
	groupAt := strings.Index(guestAudio, group)
	chownAt := strings.Index(guestAudio, chown)
	if userAt < 0 || groupAt < 0 || chownAt < 0 || userAt > groupAt || groupAt > chownAt {
		t.Fatalf("guest audio must create cage before its group and ownership: user=%d group=%d chown=%d", userAt, groupAt, chownAt)
	}
}
