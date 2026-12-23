package workbench

import (
	"context"
	"errors"
	"io"
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestFirefoxDownloadRequiresOneCompleteStreamAndPreservesPreviousReports(t *testing.T) {
	s := testServer(t)
	workspace, err := filepath.EvalSymlinks(t.TempDir())
	if err != nil {
		t.Fatal(err)
	}
	if err = writePrivate(filepath.Join(s.profile, "environment.json"), map[string]string{"directory": workspace}); err != nil {
		t.Fatal(err)
	}
	dir := filepath.Join(workspace, "Downloads")
	if err := os.Mkdir(dir, 0700); err != nil {
		t.Fatal(err)
	}
	if err := os.WriteFile(filepath.Join(dir, "分析.csv"), []byte("old"), 0600); err != nil {
		t.Fatal(err)
	}
	ctx := context.Background()
	header := "{\"name\":\"分析.csv\",\"size\":4}\n"
	for _, source := range []io.Reader{
		strings.NewReader(header + "123"),
		strings.NewReader(header + "12345"),
		strings.NewReader("{\"name\":\"../test.csv\",\"size\":4}\n1234"),
		strings.NewReader("{\"name\":\"data:extra\",\"size\":4}\n1234"),
		strings.NewReader("{\"name\":\"large.csv\",\"size\":2147483649}\n"),
	} {
		if _, err = s.receiveFirefoxDownload(ctx, source); err == nil {
			t.Fatal("accepted an incomplete or invalid file")
		}
	}
	reader, writer := io.Pipe()
	go func() {
		_, _ = io.WriteString(writer, header+"1234")
		writer.CloseWithError(errors.New("file changed after final read"))
	}()
	if _, err := s.receiveFirefoxDownload(ctx, reader); err == nil {
		t.Fatal("published after failed guest identity check")
	}
	for _, state := range []string{"empty", "canceled"} {
		result, err := s.receiveFirefoxDownload(ctx, strings.NewReader("{\""+state+"\":true}\n"))
		if err != nil || !result.(map[string]bool)[state] {
			t.Fatalf("invalid %s response: %v %v", state, result, err)
		}
	}
	if files, err := os.ReadDir(dir); err != nil || len(files) != 1 {
		t.Fatalf("left partial downloads: %v %v", files, err)
	}
	result, err := s.receiveFirefoxDownload(ctx, strings.NewReader(header+"001\n"))
	if err != nil {
		t.Fatal(err)
	}
	saved := result.(SavedDownload)
	if saved.Name != "分析 (1).csv" || saved.Target != "firefox" || saved.Path != filepath.Join(dir, saved.Name) {
		t.Fatalf("wrong receipt %#v", saved)
	}
	for name, value := range map[string]string{"分析.csv": "old", saved.Name: "001\n"} {
		got, err := os.ReadFile(filepath.Join(dir, name))
		if err != nil || string(got) != value {
			t.Fatalf("%s: %q %v", name, got, err)
		}
	}
	item, err := s.downloadInfo(ctx, saved.ID)
	if err != nil || item.Path != saved.Path || item.Target != "firefox" {
		t.Fatalf("unavailable after shutdown: %#v %v", item, err)
	}
}
