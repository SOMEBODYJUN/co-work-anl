import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const views = fs.readFileSync(path.join(root, "views.jsx"), "utf8");
const favorites = fs.readFileSync(path.join(root, "browser-favorites.jsx"), "utf8");
const header = fs.readFileSync(path.join(root, "pane-headers.jsx"), "utf8");

test("terminal input reports a bounded notice when a disconnected send is dropped", () => {
  assert.match(views, /const reportInputDrop = \(error\) =>/);
  assert.match(views, /lastInputNotice < 1_500/);
  assert.match(views, /enqueue\(\(\) => send\(data\)\)\.catch\(reportInputDrop\)/);
});

test("favorite links can navigate the current browser tab", () => {
  assert.match(favorites, /onNavigate, shortcuts/);
  assert.match(favorites, /if \(onNavigate\) \{/);
  assert.match(header, /onNavigate=\{onNavigate\}/);
});

test("address drafts survive an unsolicited URL update until submit", () => {
  assert.match(header, /const \[addressDirty, setAddressDirty\] = useState\(false\)/);
  assert.match(header, /if \(!addressDirty\) setAddress\(url\)/);
  assert.match(header, /setAddressDirty\(true\)/);
});
