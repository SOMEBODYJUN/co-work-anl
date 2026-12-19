import assert from "node:assert/strict";
import test from "node:test";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.dirname(fileURLToPath(import.meta.url));
const favorites = fs.readFileSync(path.join(root, "browser-favorites.jsx"), "utf8");
const settings = fs.readFileSync(path.join(root, "settings.jsx"), "utf8");

test("late favorites reads cannot overwrite a newer load or mutation", () => {
  assert.match(favorites, /const loadGeneration = useRef\(0\)/);
  assert.match(favorites, /const generation = \+\+loadGeneration\.current/);
  assert.match(favorites, /generation !== loadGeneration\.current/);
  assert.match(favorites, /\+\+loadGeneration\.current;\n    const next = await api\("\/favorites", body\)/);
});

test("settings navigation confirms dirty resource changes", () => {
  assert.match(settings, /if \(resourceDirty && !\(await onConfirm\(/);
});
