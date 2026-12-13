package workbench

import (
	"path"
	"strings"
)

// Public entry points of the upstream clients excluded from Codex Cage. Check
// before dispatch and forwarding so an older workload cannot reopen them.
func retiredClientRoute(requestPath string) bool {
	requestPath = path.Clean(requestPath)
	for _, prefix := range []string{
		"/api/claude-accounts", "/api/claude-desktop", "/api/claude-science",
		"/api/macos/claude", "/api/mobile/desktop", "/api/agents",
		"/api/agent-clis/custom", "/api/t3code", "/api/magpie", "/api/herdr", "/api/orca", externalSessionRoute,
		"/api/client/" + externalSessionClientPath,
	} {
		if requestPath == prefix || strings.HasPrefix(requestPath, prefix+"/") {
			return true
		}
	}
	return false
}
