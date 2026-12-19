package workbench

import (
	"context"
	"io"
	"net/http"
	"time"

	"github.com/gorilla/websocket"
)

const audioInputCommand = "exec /usr/bin/dd iflag=fullblock of=/var/lib/cage-audio/microphone.pcm bs=960 status=none"

var audioInputFormat = struct {
	Format     string `json:"format"`
	SampleRate int    `json:"sample_rate"`
	Channels   int    `json:"channels"`
	Kind       string `json:"kind"`
}{"s16le", 48000, 1, "microphone"}

// audioInput accepts PCM only after the workbench has explicitly opened the
// microphone WebSocket. The guest side is a fixed FIFO-backed Pulse source;
// this handler never accepts a command, path, or arbitrary guest operation.
func (s *Server) audioInput(w http.ResponseWriter, r *http.Request) {
	s.mu.Lock()
	available := !s.closing && !s.guestUpdateRequired
	s.mu.Unlock()
	available = available && s.vmRunning()
	if available {
		s.mu.Lock()
		if s.micInputClients >= 1 {
			available = false
		} else {
			s.micInputClients++
		}
		s.mu.Unlock()
	}
	if !available {
		http.Error(w, "麦克风输入暂不可用或已经被另一窗口占用", http.StatusConflict)
		return
	}
	defer func() { s.mu.Lock(); s.micInputClients--; s.mu.Unlock() }()
	ctx, cancel := context.WithCancel(r.Context())
	defer cancel()
	ws, err := s.upgradeWithCompression(w, r, true)
	if err != nil {
		return
	}
	defer ws.Close()
	ws.SetReadLimit(128 << 10)
	_ = ws.SetWriteDeadline(time.Now().Add(2 * time.Second))
	command, err := s.linuxTemplate(audioInputCommand)
	if err != nil {
		return
	}
	cmd := s.sshCommand(ctx, "-T", s.sshTarget(), "--", command)
	stdin, err := cmd.StdinPipe()
	if err != nil {
		return
	}
	cmd.Stdout = io.Discard
	cmd.Stderr = io.Discard
	if err = cmd.Start(); err != nil {
		_ = stdin.Close()
		return
	}
	defer func() {
		cancel()
		_ = stdin.Close()
		_ = cmd.Wait()
	}()
	if ws.WriteJSON(audioInputFormat) != nil {
		return
	}
	for {
		kind, data, err := ws.ReadMessage()
		if err != nil {
			return
		}
		if kind != websocket.BinaryMessage || len(data) == 0 || len(data) > 64<<10 || len(data)%2 != 0 {
			return
		}
		if _, err = stdin.Write(data); err != nil {
			return
		}
	}
}
