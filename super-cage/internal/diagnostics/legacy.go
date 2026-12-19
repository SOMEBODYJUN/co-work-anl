package diagnostics

import (
	"errors"
	"io"
	"os"
	"path/filepath"
)

// ImportLegacy consumes only the old Cage-owned logs. Limit reads so an old
// unbounded file cannot exhaust memory; omit a partial first line at the tail.
func (s *Store) importLegacy(profile string, remove bool) ([]string, error) {
	paths := []string{"control.log", filepath.Join("proxy", "runtime.log"), filepath.Join("proxy", "validation.log"), filepath.Join("state", "setup.log")}
	var imported []string
	for _, relative := range paths {
		path := filepath.Join(profile, relative)
		st, err := os.Lstat(path)
		if os.IsNotExist(err) {
			continue
		}
		if err != nil {
			return imported, err
		}
		if !st.Mode().IsRegular() {
			continue
		}
		if s.now().Sub(st.ModTime()) > s.retention {
			if remove {
				if err := os.Remove(path); err != nil {
					return imported, err
				}
			}
			continue
		}
		f, err := os.Open(path)
		if err != nil {
			return imported, err
		}
		const limit = 256 << 10
		if st.Size() > limit {
			_, _ = f.Seek(st.Size()-limit, io.SeekStart)
		}
		r := io.LimitReader(f, limit)
		if st.Size() > limit { // Discard the cut line before framing secret values.
			var one [1]byte
			for {
				n, e := r.Read(one[:])
				if n == 0 || e != nil || one[0] == '\n' {
					break
				}
			}
		}
		stream := s.Stream("legacy", "warn")
		_, err = io.Copy(stream, r)
		closeErr := stream.Close()
		fileErr := f.Close()
		if err = errors.Join(err, closeErr, fileErr); err != nil {
			return imported, err
		}
		if remove {
			if err = os.Remove(path); err != nil {
				return imported, err
			}
		} else {
			imported = append(imported, path)
		}
	}
	return imported, nil
}

// ImportLegacy consumes only the old Cage-owned logs after they have been
// written successfully into the current store.
func (s *Store) ImportLegacy(profile string) error {
	_, err := s.importLegacy(profile, true)
	return err
}

// ImportLegacyKeepSource imports old logs while preserving their source files.
// Offline export uses this so a failed bundle still leaves the original
// evidence available for a later retry.
func (s *Store) ImportLegacyKeepSource(profile string) ([]string, error) {
	return s.importLegacy(profile, false)
}

// RemoveLegacy removes only the fixed legacy files returned by
// ImportLegacyKeepSource. It is intentionally best effort so a cleanup failure
// never destroys an already-created diagnostic bundle or its last source copy.
func (s *Store) RemoveLegacy(paths []string) {
	for _, path := range paths {
		st, err := os.Lstat(path)
		if err != nil || !st.Mode().IsRegular() {
			continue
		}
		_ = os.Remove(path)
	}
}
