//go:build !windows

package workbench

import (
	"io/fs"
	"syscall"
)

// mobileFileIdentity changes when an atomic replacement installs a new inode.
// It supplements size and mtime so a replaced file cannot keep the same mobile
// read version merely by restoring its timestamp.
func mobileFileIdentity(info fs.FileInfo) uint64 {
	st, ok := info.Sys().(*syscall.Stat_t)
	if !ok {
		return 0
	}
	return uint64(st.Dev) ^ uint64(st.Ino)
}
