package workbench

import (
	"io"
	"strings"
	"testing"
)

type shortTerminalWriter struct {
	max int
	buf strings.Builder
}

func (w *shortTerminalWriter) Write(p []byte) (int, error) {
	n := w.max
	if n > len(p) {
		n = len(p)
	}
	_, _ = w.buf.Write(p[:n])
	return n, nil
}

func TestWriteTerminalInputRetriesShortWrites(t *testing.T) {
	w := &shortTerminalWriter{max: 2}
	if err := writeTerminalInput(w, "abcdef"); err != nil {
		t.Fatal(err)
	}
	if got := w.buf.String(); got != "abcdef" {
		t.Fatalf("got %q, want complete input", got)
	}
}

func TestWriteTerminalInputRejectsZeroWrite(t *testing.T) {
	w := &shortTerminalWriter{}
	if err := writeTerminalInput(w, "x"); err != io.ErrShortWrite {
		t.Fatalf("got %v, want io.ErrShortWrite", err)
	}
}
