import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const views = fs.readFileSync(path.join(root, "views.jsx"), "utf8");
const favorites = fs.readFileSync(path.join(root, "browser-favorites.jsx"), "utf8");
const header = fs.readFileSync(path.join(root, "pane-headers.jsx"), "utf8");
const tabs = fs.readFileSync(path.join(root, "workspace-tabs.jsx"), "utf8");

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

test("terminal keeps one web-link provider as login domains change", () => {
  assert.doesNotMatch(views, /terminal\.loadAddon\(new WebLinksAddon\(activateLogin, \{ urlRegex: codexDeviceLink \}\)\)/);
  const provider = views.indexOf("const addon = new WebLinksAddon(activateLogin, { urlRegex: terminalWebLinkRegex(hosts) });");
  assert.ok(provider >= 0);
  assert.equal(views.match(/new WebLinksAddon\(/g)?.length, 1);
  assert.ok(views.indexOf("return () => { addon.dispose(); };", provider) > provider);
});

test("all-tabs result restores the search trigger focus", () => {
  const result = tabs.indexOf("setAllOpen(false);\n                        onSelect(tab.id);");
  assert.ok(result >= 0);
  assert.match(tabs.slice(result, result + 180), /requestAnimationFrame\(\(\) => trigger\.current\?\.focus\(\)\)/);
});

test("tab action menus focus their first action and restore the trigger", () => {
  assert.match(tabs, /const panel = document\.querySelector\("\.workspace-tab-menu"\)/);
  assert.match(tabs, /panel\?\.querySelector\("button:not\(\[disabled\]\)"\)/);
  assert.match(tabs, /if \(trigger\.current\?\.isConnected\) trigger\.current\.focus\(\)/);
});
