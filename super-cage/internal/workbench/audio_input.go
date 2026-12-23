package workbench

import (
	"context"
	"errors"
	"io"
	"net/http"
	"time"

	"github.com/gorilla/websocket"
)

// Open only an existing, live FIFO. In particular, do not create a regular
// recording on disk if Pulse has stopped and unlinked the pipe. The host
// must see the acknowledgement before it requests any audio frames.
const audioInputCommand = `exec /usr/bin/python3 -I -c '
import os, select, stat
fd = os.open("/var/lib/cage-audio/microphone.pcm", os.O_WRONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
if not stat.S_ISFIFO(os.fstat(fd).st_mode):
    raise SystemExit(1)
os.write(1, b"ready\n")
while data := os.read(0, 4096):
    if not select.select([], [fd], [], 3)[1]:
        raise SystemExit(1)
    if os.write(fd, data) != len(data):
        raise SystemExit(1)
'`

func readMicrophoneReady(r io.Reader) error {
	var reply [6]byte
	if _, err := io.ReadFull(r, reply[:]); err != nil {
		return err
	}
	if string(reply[:]) != "ready\n" {
		return errors.New("客机麦克风未就绪")
	}
	return nil
}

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
		if s.closing || s.guestUpdateRequired || s.micInputClients >= 1 {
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
	ws, err := s.upgrade(w, r)
	if err != nil {
		return
	}
	defer ws.Close()
	ws.SetReadLimit(64 << 10)
	command, err := s.linuxTemplate(audioInputCommand)
	if err != nil {
		return
	}
	cmd := s.sshCommand(ctx, "-T", s.sshTarget(), "--", command)
	stdin, err := cmd.StdinPipe()
	if err != nil {
		return
	}
	stdout, err := cmd.StdoutPipe()
	if err != nil {
		_ = stdin.Close()
		return
	}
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
	opening := time.AfterFunc(8*time.Second, cancel)
	err = readMicrophoneReady(stdout)
	if !opening.Stop() || err != nil {
		_ = ws.WriteControl(websocket.CloseMessage, websocket.FormatCloseMessage(websocket.CloseInternalServerErr, "microphone unavailable"), time.Now().Add(time.Second))
		return
	}
	_ = ws.SetWriteDeadline(time.Now().Add(2 * time.Second))
	if ws.WriteJSON(audioInputFormat) != nil {
		return
	}
	for {
		// Audio is continuous even during silence. Bound stalled windows and
		// SSH writes so one dead session cannot monopolize the microphone.
		_ = ws.SetReadDeadline(time.Now().Add(10 * time.Second))
		kind, data, err := ws.ReadMessage()
		if err != nil {
			return
		}
		if kind != websocket.BinaryMessage || len(data) == 0 || len(data) > 64<<10 || len(data)%2 != 0 {
			return
		}
		writing := time.AfterFunc(5*time.Second, cancel)
		_, err = stdin.Write(data)
		if !writing.Stop() || err != nil {
			return
		}
	}
}
