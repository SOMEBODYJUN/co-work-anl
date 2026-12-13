// Account-login terminals (Claude, Codex and other agents) run outside any
// project: the server gives them no workspace. The sidebar lists terminals
// under their project, and the tab strip shows only browser tabs while the
// authorization page is open, so without these helpers the login terminal
// vanishes the moment its page opens and the code copied there has nowhere
// to go.
export const LOGIN_TERMINAL_KINDS = new Set(["claude-login", "codex-login", "agent-login"]);

// The login terminals no project in the sidebar lists.
export function orphanLoginTerminals(tabs, projects = [], projectGroups = []) {
  const folders = new Set();
  for (const path of projects || []) {
    const group = (projectGroups || []).find((item) => item.workspace === path);
    for (const folder of group?.folders || [path]) folders.add(folder);
  }
  return (tabs || []).filter((tab) =>
    tab?.kind === "terminal" &&
    LOGIN_TERMINAL_KINDS.has(tab.terminalKind) &&
    !folders.has(tab.workspace));
}

// The open login terminal an authorization page was opened from, or null
// once that terminal has ended or been closed.
export function loginReturnTerminal(returns, browserTabId, tabs) {
  const id = browserTabId ? returns?.[browserTabId] : "";
  if (!id || !tabs?.some((tab) => tab.id === browserTabId && tab.login)) return null;
  return tabs.find((tab) => tab.id === id && tab.kind === "terminal" && !tab.closed) || null;
}

// An event queued before the login reply can omit its new page. Keep the
// placeholder until an event includes the id or a fresh poll checks it.
export function browserAfterEvent(current, event) {
  const waiting = current.tabs.filter(tab => tab.pendingLogin && !event.tabs.some(item => item.id === tab.id));
  return waiting.length ? { ...event, tabs: [...event.tabs, ...waiting] } : event;
}

export function browserAfterPoll(atStart, current, result) {
  if (!result) return current;
  if (current === atStart) return result;
  // A stream event wins over a delayed poll. It may itself have been
  // missing a page, so resolve only placeholders present at request time.
  const checking = tab => tab.pendingLogin && atStart.tabs.includes(tab);
  if (!current.tabs.some(checking)) return current;
  const tabs = current.tabs.flatMap(tab => checking(tab) ? result.tabs.filter(item => item.id === tab.id) : [tab]);
  return { ...current, tabs };
}

// An HTTP reply can precede the first browser snapshot of a background
// login. Keep that association until its page disappears or its terminal ends.
export function pruneLoginReturns(returns, previous, tabs) {
  const entries = Object.entries(returns);
  if (!entries.length) return returns;
  const current = new Map(tabs.map((tab) => [tab.id, tab]));
  const live = entries.filter(([pageId, terminalId]) => {
    const terminal = current.get(terminalId);
    if (terminal?.kind !== "terminal" || terminal.closed) return false;
    const page = current.get(pageId);
    return page ? page.login : !previous.some((tab) => tab.id === pageId);
  });
  return live.length === entries.length ? returns : Object.fromEntries(live);
}
