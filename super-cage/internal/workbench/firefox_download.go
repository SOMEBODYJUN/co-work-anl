package workbench

import (
	"bufio"
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"path/filepath"
	"strings"
	"time"

	"github.com/google/uuid"
)

// Keep the entire picker inside the isolated Firefox display. The trusted
// local window can request the picker but cannot specify a guest or host path.
func (s *Server) firefoxDownload(w http.ResponseWriter, r *http.Request) {
	if !s.firefoxSupported(w, r) || !readJSON(w, r, &struct{}{}) {
		return
	}
	ctx, cancel := context.WithTimeout(r.Context(), 30*time.Minute)
	defer cancel()
	cmd := s.sshCommand(ctx, "-T", s.sshTarget(), "--", "systemctl is-active --quiet cage-firefox.service && exec sudo -n -u cage-firefox /usr/local/bin/cage-firefox-control download")
	reader, writer := io.Pipe()
	defer reader.Close()
	cmd.Stdout = writer
	// A nonzero exit is a stream error even if all expected bytes arrived:
	// the guest checks the file identity one last time before publication.
	go func() { writer.CloseWithError(cmd.Run()) }()
	result, err := s.receiveFirefoxDownload(ctx, reader)
	if err != nil {
		http.Error(w, "取回失败。请确认 Firefox 仍在运行、下载已完成且不超过 2 GB、本机空间充足，然后重新选择文件。", http.StatusBadGateway)
		return
	}
	jsonReply(w, result)
}

func (s *Server) receiveFirefoxDownload(ctx context.Context, stream io.Reader) (any, error) {
	source := bufio.NewReader(stream)
	line, err := source.ReadSlice('\n')
	var selection struct {
		Canceled bool   `json:"canceled"`
		Empty    bool   `json:"empty"`
		Name     string `json:"name"`
		Size     int64  `json:"size"`
	}
	if err != nil || json.Unmarshal(line, &selection) != nil {
		return nil, errors.New("Firefox 未返回选择结果")
	}
	if selection.Canceled || selection.Empty {
		return map[string]bool{"canceled": selection.Canceled, "empty": selection.Empty}, nil
	}
	name := selection.Name
	if !browserFileName(name) || !filepath.IsLocal(name) || strings.ContainsAny(name, `<>:"|?*`) ||
		strings.TrimRight(name, " .") != name || selection.Size <= 0 || selection.Size > browserFileLimit {
		return nil, errors.New("请选择不超过 2 GB 的已完成下载")
	}
	item := browserDownloadInfo{ID: uuid.NewString(), Name: name, Target: "firefox"}
	if err := s.publishDownload(ctx, item, selection.Size, io.LimitReader(source, selection.Size+1)); err != nil {
		return nil, err
	}
	return readSavedDownload(s.profile, item.ID)
}
