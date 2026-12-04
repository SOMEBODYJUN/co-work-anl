package workbench

import (
	"encoding/json"
	"fmt"
	"net/http"
	"net/http/httptest"
	"os"
	"path/filepath"
	"runtime"
	"strings"
	"testing"

	"github.com/google/uuid"
	"github.com/sylvinus/agent-vm/internal/guestos"
	"github.com/sylvinus/agent-vm/internal/hostimage"
)

func TestLinuxGuestChoicesMatchSupportedHostArchitectures(t *testing.T) {
	for _, host := range []struct {
		platform, arch string
		available      bool
	}{
		{"darwin", "arm64", true}, {"windows", "amd64", true}, {"linux", "amd64", true},
		{"darwin", "amd64", true}, {"windows", "arm64", false}, {"linux", "arm64", false},
	} {
		got := linuxGuestSystems(host.platform, host.arch)
		available := len(got) == 2 && got[0] == guestos.Debian13 && got[1] == guestos.Ubuntu2204
		if available != host.available {
			t.Fatalf("%s/%s: %v", host.platform, host.arch, got)
		}
	}
}

func TestDebian13CatalogPlanPreservesArchitecture(t *testing.T) {
	for _, arch := range []string{"amd64", "arm64"} {
		plan, err := linuxGuestImagePlan(t.Context(), t.TempDir(), guestos.Debian13, arch)
		if err != nil || plan.Host.System != guestos.Debian13 || plan.Host.Version != "13" || plan.Host.Arch != arch || !strings.Contains(plan.URL, "debian-13-") || plan.Bytes <= 0 {
			t.Fatalf("%s: %+v %v", arch, plan, err)
		}
	}
}

func TestUbuntuCatalogPlanPreservesArchitectureAndResumeChoice(t *testing.T) {
	for _, arch := range []string{"amd64", "arm64"} {
		plan, err := linuxGuestImagePlan(t.Context(), t.TempDir(), guestos.Ubuntu2204, arch)
		if err != nil || plan.Host.Arch != arch || !strings.Contains(plan.URL, "-"+arch+".img") || plan.Bytes <= 0 {
			t.Fatalf("%s: %+v %v", arch, plan, err)
		}
	}
	if len(linuxGuestSystems(runtime.GOOS, runtime.GOARCH)) == 0 {
		t.Skip("catalog construction verified; Linux guest resume is unsupported on this host")
	}
	s := testServer(t)
	plan, err := linuxGuestImagePlan(t.Context(), s.profile, guestos.Ubuntu2204, runtime.GOARCH)
	if err != nil {
		t.Fatal(err)
	}
	install := guestos.Installation{Version: 1, ID: uuid.New(), System: guestos.Ubuntu2204, Source: plan, SourceKind: guestos.LinuxImageSource}
	if err := guestos.SaveInstallation(s.profile, install); err != nil {
		t.Fatal(err)
	}
	view, err := s.guestInstallView()
	if err != nil || view.Pending == nil || view.Pending.SourceKind != guestos.LinuxImageSource || !view.Reselect {
		t.Fatalf("cross-host resume: %+v %v", view, err)
	}
	if err := os.MkdirAll(filepath.Join(s.profile, "state", "lima", "base-building"), 0700); err != nil {
		t.Fatal(err)
	}
	view, err = s.guestInstallView()
	if err != nil || view.Reselect {
		t.Fatalf("started disk can be reselected: %+v %v", view, err)
	}
}

func TestLinuxSelectionUsesInstallerAndRequiresTrustedDesktop(t *testing.T) {
	if len(linuxGuestSystems(runtime.GOOS, runtime.GOARCH)) == 0 {
		t.Skip("Linux guest installation is unsupported on this host")
	}
	for _, system := range []string{guestos.Debian13, guestos.Ubuntu2204} {
		for _, trusted := range []bool{false, true} {
			s := testServer(t)
			// Keep accepted work from touching a real VM or network in this admission test.
			s.op.Lock()
			body := fmt.Sprintf(`{"guest_system":%q}`, system)
			r := httptest.NewRequest(http.MethodPost, "/api/start", strings.NewReader(body))
			r.Header.Set("Content-Type", "application/json")
			if trusted {
				r.AddCookie(&http.Cookie{Name: s.cookieName() + "-desktop", Value: trustedViewProof(s.token)})
			}
			w := httptest.NewRecorder()
			s.start(w, r)
			job := s.jobs.snapshot()
			s.jobs.cancelRunning()
			s.op.Unlock()
			s.jobs.workers.Wait()
			if trusted {
				var response Job
				if w.Code != http.StatusOK || json.Unmarshal(w.Body.Bytes(), &response) != nil || response.Kind != "guest-install" || job.Kind != "guest-install" {
					t.Fatalf("%s went through generic startup: %d %s", system, w.Code, w.Body.String())
				}
			} else if w.Code == http.StatusOK {
				t.Fatalf("untrusted page started %s installation", system)
			}
		}
	}
}

func TestUbuntuBoundSystemCannotBeStartedAsDebian(t *testing.T) {
	s := testServer(t)
	plan, err := linuxGuestImagePlan(t.Context(), s.profile, guestos.Ubuntu2204, runtime.GOARCH)
	if err != nil {
		t.Fatal(err)
	}
	plan.Path = filepath.Join(s.profile, "ubuntu.img")
	if err := hostimage.WriteLinuxTemplate(filepath.Join(s.profile, "state"), plan); err != nil {
		t.Fatal(err)
	}
	w := request(s, http.MethodPost, "/api/start", s.origin, `{"guest_system":"debian-13"}`, true)
	if w.Code != http.StatusConflict || s.jobs.snapshot().ID != "" {
		t.Fatalf("changed existing Ubuntu: %d %s", w.Code, w.Body.String())
	}
}
