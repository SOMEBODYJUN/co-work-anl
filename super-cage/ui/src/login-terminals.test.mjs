import test from "node:test";
import assert from "node:assert/strict";
import { browserAfterEvent, browserAfterPoll, loginReturnTerminal, orphanLoginTerminals, pruneLoginReturns } from "./login-terminals.mjs";

const login = { id: "terminal:a", kind: "terminal", terminalKind: "agent-login", workspace: "" };
const shell = { id: "terminal:b", kind: "terminal", terminalKind: "shell", workspace: "" };
const inProject = { id: "terminal:c", kind: "terminal", terminalKind: "claude-login", workspace: "/home/cage/projects/quant" };
const page = { id: "tab-1", kind: "web", login: true };

test("login terminals outside every project stay listed", () => {
  const tabs = [login, shell, inProject, page];
  assert.deepEqual(orphanLoginTerminals(tabs, ["/home/cage/projects/quant"], []).map((tab) => tab.id), ["terminal:a"]);
  assert.deepEqual(orphanLoginTerminals(tabs, [], []).map((tab) => tab.id), ["terminal:a", "terminal:c"]);
});

test("a project group's extra folders count as the project", () => {
  const extra = { ...inProject, workspace: "/home/cage/data" };
  const groups = [{ workspace: "/home/cage/projects/quant", folders: ["/home/cage/projects/quant", "/home/cage/data"] }];
  assert.deepEqual(orphanLoginTerminals([extra], ["/home/cage/projects/quant"], groups), []);
});

test("the authorization page leads back to its open login terminal", () => {
  const returns = { "tab-1": "terminal:a" };
  assert.equal(loginReturnTerminal(returns, "tab-1", [login, page]), login);
  assert.equal(loginReturnTerminal(returns, "tab-2", [login, page]), null);
  assert.equal(loginReturnTerminal(returns, "tab-1", [login]), null);
  assert.equal(loginReturnTerminal(returns, "tab-1", [login, { ...page, login: false }]), null);
  assert.equal(loginReturnTerminal(returns, "tab-1", [{ ...login, closed: true }, page]), null);
  assert.equal(loginReturnTerminal(returns, "tab-1", [page]), null);
  assert.equal(loginReturnTerminal(undefined, "tab-1", [login]), null);
});

test("a return survives an unseen page but expires when the page or terminal closes", () => {
  const returns = { "tab-1": login.id };
  const open = [login, page];
  assert.equal(pruneLoginReturns(returns, [login], [login, shell]), returns);
  assert.equal(pruneLoginReturns(returns, [login], open), returns);
  assert.deepEqual(pruneLoginReturns(returns, open, [login]), {});
  assert.deepEqual(pruneLoginReturns(returns, open, [page]), {});
  assert.deepEqual(pruneLoginReturns(returns, open, [page, { ...login, closed: true }]), {});
  assert.deepEqual(pruneLoginReturns(returns, open, [login, { ...page, login: false }]), {});
});

test("a login reply survives older polls and events only until its page is published", () => {
  const before = { tabs: [] };
  const acknowledged = { tabs: [{ ...page, pendingLogin: true }] };
  const stale = { tabs: [], active: "" };
  assert.equal(browserAfterPoll(before, acknowledged, stale), acknowledged);
  const waiting = browserAfterEvent(acknowledged, stale);
  assert.deepEqual(waiting.tabs, acknowledged.tabs);
  assert.equal(browserAfterPoll(waiting, waiting, null), waiting);
  const published = { tabs: [page], active: page.id };
  assert.equal(browserAfterEvent(waiting, published), published);
  assert.equal(browserAfterEvent(published, stale), stale);
  assert.equal(browserAfterPoll(waiting, stale, published), stale, "a closed page cannot return through a delayed poll");
  const regular = { tabs: [{ ...page, login: false }] };
  assert.equal(browserAfterEvent(waiting, regular), regular);
});

test("a fresh poll checks only its pending logins and keeps newer stream metadata", () => {
  const first = { ...page, pendingLogin: true };
  const second = { ...first, id: "tab-2" };
  const other = { id: "tab-3", kind: "web", title: "Latest" };
  const start = { tabs: [first] };
  const current = browserAfterEvent({ tabs: [first, second] }, { tabs: [other], active: other.id });
  const found = browserAfterPoll(start, current, { tabs: [page], active: page.id });
  assert.deepEqual(found, { tabs: [other, page, second], active: other.id });
  const gone = browserAfterPoll(start, current, { tabs: [] });
  assert.deepEqual(gone, { tabs: [other, second], active: other.id });
  const empty = { tabs: [] };
  assert.equal(browserAfterPoll(start, start, empty), empty);
});

test("Chromium login focus is recognized without a native window marker", async () => {
  const { browserFocusIsLogin } = await import("./login-terminals.mjs");
  assert.equal(browserFocusIsLogin({ focus: true, active: "tab-1", tabs: [{ id: "tab-1", login: true }] }), true);
  assert.equal(browserFocusIsLogin({ focus: true, active: "tab-1", tabs: [{ id: "tab-1", login: false }] }), false);
  assert.equal(browserFocusIsLogin({ focus: true, active: "tab-1", tabs: [{ id: "tab-2", login: true }] }), false);
});

test("login popup inherits its opener terminal return mapping", async () => {
  const { extendLoginReturns } = await import("./login-terminals.mjs");
  assert.deepEqual(extendLoginReturns({ "tab-1": "terminal:a" }, [
    { id: "tab-1", login: true },
    { id: "popup-1", login: true, openerId: "tab-1" },
    { id: "popup-2", login: true, openerId: "popup-1" },
  ]), {
    "tab-1": "terminal:a", "popup-1": "terminal:a", "popup-2": "terminal:a",
  });
});

test("a poll-only browser snapshot also supplies the popup return mapping", async () => {
  const { browserAfterPoll, extendLoginReturns } = await import("./login-terminals.mjs");
  const initial = { tabs: [{ id: "tab-1", login: true }] };
  const snapshot = { tabs: [{ id: "tab-1", login: true }, { id: "popup-1", login: true, openerId: "tab-1" }] };
  const current = browserAfterPoll(initial, initial, snapshot);
  assert.deepEqual(extendLoginReturns({ "tab-1": "terminal:a" }, current.tabs), {
    "tab-1": "terminal:a", "popup-1": "terminal:a",
  });
});
