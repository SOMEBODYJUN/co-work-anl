package cage

import (
	"strings"
	"testing"
)

func TestFirefoxSessionPinsConfiguredLanguageInPersistentProfile(t *testing.T) {
	for _, want := range []string{
		`firefox_profile_root="${XDG_CONFIG_HOME:-$HOME/.config}/mozilla/firefox"`,
		`/usr/bin/firefox-esr "${profile_args[@]}" about:blank`,
		`user_pref("intl.accept_languages", "%s");`,
		`user_pref("intl.locale.requested", "%s");`,
		`user_pref("intl.regional_prefs.use_os_locales", false);`,
	} {
		if !strings.Contains(firefoxSession, want) {
			t.Fatalf("Firefox session does not pin browser language: missing %q", want)
		}
	}
	if strings.Contains(firefoxComponents(), "UnsetEnvironment=BROWSER PULSE_SERVER CAGE_LANGUAGE") {
		t.Fatal("Firefox service removed the configured browser language before session startup")
	}
}
