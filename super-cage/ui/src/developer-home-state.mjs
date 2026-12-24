import { timestampMillis } from "./session-time.mjs";

// Only work that belongs to the selected project can appear beneath its title.
// An open CLI terminal and its saved session are one item, not two tasks.
export function developerProjectWork(workspace, groups, tabs, sessions) {
  const folders = groups.find(group => group.workspace === workspace || group.folders.includes(workspace))?.folders || [workspace];
  const terminals = tabs.filter(tab => tab.kind === "terminal" && !tab.closed && folders.includes(tab.workspace));
  const openSessions = new Set(terminals.map(tab => tab.cli_session_id).filter(Boolean));
  const recent = sessions
    .filter(session => folders.includes(session.workspace) && !openSessions.has(session.id))
    .map(session => session.title?.trim() ? session : { ...session, title: "新会话" })
    .sort((a, b) => Number(Boolean(b.active)) - Number(Boolean(a.active)) ||
      (timestampMillis(b.updated_at) || 0) - (timestampMillis(a.updated_at) || 0))
    .slice(0, 5);
  return { terminals, recent };
}
