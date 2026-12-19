//go:build windows

package workbench

import "io/fs"

// Windows has no portable inode field in os.FileInfo. The size and mtime still
// provide the fallback version, while the open-file identity check protects
// the current read from a path swap.
func mobileFileIdentity(fs.FileInfo) uint64 { return 0 }
