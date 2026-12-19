import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const source = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "main.jsx"), "utf8");

test("terminal input owns modifier chords before workbench shortcuts", () => {
  const desktopGuard = source.indexOf('if (desktopOpen && event.target.closest?.(".remote-view")) return;');
  const terminalGuard = source.indexOf('if (event.target.closest?.(".terminal-view")) return;');
  const shortcutDispatch = source.indexOf('if (k === "o") {', terminalGuard);
  assert.ok(desktopGuard >= 0);
  assert.ok(terminalGuard > desktopGuard);
  assert.ok(shortcutDispatch > terminalGuard);
});
