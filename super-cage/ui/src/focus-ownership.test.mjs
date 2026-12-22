import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const source = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "main.jsx"), "utf8");
const modalSource = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "modal.jsx"), "utf8");
const accountSource = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "account.jsx"), "utf8");

test("terminal input owns modifier chords before workbench shortcuts", () => {
  const desktopGuard = source.indexOf('if (desktopOpen && event.target.closest?.(".remote-view")) return;');
  const terminalGuard = source.indexOf('if (event.target.closest?.(".terminal-view")) return;');
  const shortcutDispatch = source.indexOf('if (k === "o") {', terminalGuard);
  const settingsShortcut = source.indexOf('if (k === "," &&');
  assert.ok(desktopGuard >= 0 && desktopGuard < settingsShortcut, "Ctrl+, inside a remote desktop belongs to the guest");
  assert.ok(terminalGuard > desktopGuard);
  assert.ok(shortcutDispatch > terminalGuard);
});

test("modal first focus includes a textarea", () => {
  assert.match(modalSource, /select:not\(\[disabled\]\),textarea:not\(\[disabled\]\)/);
});

test("account menu restores its trigger when it closes", () => {
  assert.match(accountSource, /const trigger = useRef\(\);/);
  assert.match(accountSource, /requestAnimationFrame\(\(\) => trigger\.current\?\.focus\(\)\)/);
});
