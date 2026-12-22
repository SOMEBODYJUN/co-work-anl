import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const root = new URL(".", import.meta.url);

test("desktop viewers stay mounted while the workbench view changes", async () => {
  const main = await readFile(new URL("main.jsx", root), "utf8");
  assert.match(main, /const \[desktopMounted, setDesktopMounted\] = useState\(false\)/);
  assert.match(main, /setDesktopMounted\(true\);\s*setDesktopOpen\(true\)/);
  assert.match(main, /\(desktopOpen \|\| desktopMounted\)/);
  assert.match(main, /visible=\{desktopOpen\}/);
});

test("hidden desktop viewers release their input target without unmounting", async () => {
  const workspace = await readFile(new URL("desktop-workspace.jsx", root), "utf8");
  assert.match(workspace, /className="desktop-workspace" hidden=\{!visible\}/);
  assert.match(workspace, /const shown = split \|\| active === id/);
  assert.match(workspace, /\(shown \|\| visited\.has\(id\)\)/);
  assert.match(workspace, /children\(id, visible && shown, target, jobsFor\(id\)\)/);
});

test("split displays keep distinct input and command targets", async () => {
  const source = path => readFile(new URL(path, root), "utf8");
  const main = await source("main.jsx");
  assert.match(main, /const focused = visible && app === desktopApp/);
  assert.match(main, /remoteRef=\{firefoxRemote\}/);
  assert.match(main, /remoteRef=\{chatgptRemote\}/);
  for (const view of ["firefox.jsx", "chatgpt-desktop.jsx"]) {
    assert.match(await source(view), /<RemoteView[\s\S]*?visible=\{visible\}\s+focused=\{focused\}/);
  }
  const workspace = await source("desktop-workspace.jsx");
  assert.match(workspace, /first \? gptCommands : firefoxCommands/);
  assert.match(workspace, /clientStorageKey\("cage-desktop-fraction"\)/);
  assert.match(main, /clientStorageKey\("cage-desktop-split"\)/);
});
