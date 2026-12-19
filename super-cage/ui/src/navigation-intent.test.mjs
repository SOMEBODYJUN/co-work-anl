import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const source = fs.readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), "main.jsx"), "utf8");

test("tab selection invalidates every older activation reply", () => {
  assert.match(source, /const navigationRevision = \+\+desktopFocusRevision\.current;/);
  assert.match(source, /navigationRevision !== desktopFocusRevision\.current/);
});

test("slow tab, settings, terminal, and close operations capture a navigation revision", () => {
  const captures = [...source.matchAll(/const desktopRevision = \+\+desktopFocusRevision\.current;/g)];
  assert.equal(captures.length, 5);
  assert.match(source, /const openBrowserTab = async[\s\S]*?const desktopRevision = \+\+desktopFocusRevision\.current;/);
  assert.match(source, /const openBrowserSettings = async[\s\S]*?const desktopRevision = \+\+desktopFocusRevision\.current;/);
  assert.match(source, /const openInternalPage = async[\s\S]*?const desktopRevision = \+\+desktopFocusRevision\.current;/);
  assert.match(source, /const createTerminal = async[\s\S]*?const desktopRevision = \+\+desktopFocusRevision\.current;/);
  assert.match(source, /const closeTab = async[\s\S]*?const desktopRevision = \+\+desktopFocusRevision\.current;/);
});
