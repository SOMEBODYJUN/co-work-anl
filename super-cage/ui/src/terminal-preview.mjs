import { isGuestLocalURL } from "./safety-state.mjs";

// This is a return address to the terminal the user clicked in. Ports can
// be reused, so never infer a project from a URL or from the selected folder.
export function previewLink(terminal, url) {
  if (!terminal?.workspace || terminal.kind !== "terminal" || terminal.pending ||
    terminal.terminalKind?.endsWith("-login") || !terminal.id?.startsWith("terminal:") ||
    !isGuestLocalURL(url) || url === "about:blank") return null;
  const address = new URL(url);
  if (address.username || address.password) return null;
  // A notebook's path, query and fragment may include private data.
  return { terminal: terminal.id, origin: address.origin };
}

export function previewTerminal(page, links, tabs) {
  if (page?.kind !== "web" || page.incognito || page.login || !Object.hasOwn(links, page.id)) return null;
  const source = links[page.id];
  const terminal = tabs.find(tab => tab.id === source?.terminal);
  const link = previewLink(terminal, page.url);
  return link && link.origin === source.origin ? terminal : null;
}

export function rememberPreview(links, id, link) {
  const next = { ...links };
  delete next[id];
  return Object.fromEntries([...Object.entries(next).slice(-99), [id, link]]);
}

export function forgetClosedPreviews(links, previous, tabs) {
  const ids = new Set(tabs.map(tab => tab.id));
  const closed = new Set(previous.filter(tab => !ids.has(tab.id)).map(tab => tab.id));
  if (!closed.size) return links;
  const entries = Object.entries(links);
  const live = entries.filter(([id, link]) => !closed.has(id) && !closed.has(link?.terminal));
  return entries.length === live.length ? links : Object.fromEntries(live);
}
