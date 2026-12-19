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
  assert.match(workspace, /children\(id, visible && id === active, commands\)/);
});
