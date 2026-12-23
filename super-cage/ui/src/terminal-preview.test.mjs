import assert from "node:assert/strict";
import test from "node:test";
import { previewLink, previewTerminal, rememberPreview, forgetClosedPreviews } from "./terminal-preview.mjs";

const game = { kind: "terminal", id: "terminal:1", workspace: "/games/demo" };
const data = { ...game, id: "terminal:2", workspace: "/reports/demo" };
const page = { kind: "web", id: "web-1", url: "http://localhost:5173/play" };
const second = { ...page, id: "web-2" };
const tabs = [game, data, page, second];
const first = rememberPreview({}, page.id, previewLink(game, page.url));
const both = rememberPreview(first, second.id, previewLink(data, second.url));

test("two same-name projects and the same URL retain the terminal actually clicked", () => {
  assert.equal(previewTerminal(page, both, tabs), game);
  assert.equal(previewTerminal(second, both, tabs), data);
  assert.equal(previewTerminal({ ...page, id: "unrelated" }, both, tabs), null);
  assert.equal(previewTerminal(page, both, tabs.slice(1)), null);
  assert.equal(previewTerminal(page, both, [{ ...game, closed: true }]).closed, true);
});

test("only the exact local origin is associated, without persisting project paths or notebook secrets", () => {
  assert.deepEqual(previewLink(data, "http://127.0.0.1:8888/report?token=private#result"),
    { terminal: data.id, origin: "http://127.0.0.1:8888" });
  assert.equal(previewLink(game, "http://[::1]:4321/").origin, "http://[::1]:4321");
  for (const url of ["invalid", "about:blank", "https://example.org/", "http://me:pw@localhost:80/", "http://localhost.example/"])
    assert.equal(previewLink(game, url), null);
  for (const change of [{ url: "http://localhost:8888" }, { url: "https://localhost:5173" }, { incognito: true }, { login: true }, { kind: "editor" }])
    assert.equal(previewTerminal({ ...page, ...change }, both, tabs), null);
  assert.equal(previewTerminal({ ...page, url: page.url + "/2" }, both, tabs), game);
});

test("refresh can populate tabs in either order, closing a tab or terminal forgets only that pair", () => {
  assert.equal(forgetClosedPreviews(both, [], [page]), both);
  assert.deepEqual(forgetClosedPreviews(both, tabs, [game, data, page]), first);
  assert.deepEqual(forgetClosedPreviews(both, tabs, [game, second, page]), first);
  let links = both;
  for (let n = 0; n < 150; n++) links = rememberPreview(links, String(n), previewLink(game, page.url));
  assert.equal(Object.keys(links).length, 100);
});
