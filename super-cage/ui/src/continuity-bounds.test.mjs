import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const src = (name) => readFileSync(path.join(path.dirname(fileURLToPath(import.meta.url)), name), "utf8");

test("audio reconnect releases its opening guard after a stale handshake", () => {
  const source = src("audio-output.js");
  assert.match(source, /if \(!live\(\)\) \{ this\.opening = false; return; \}/);
  assert.match(source, /this\.opening = false;\s+if \(live\(\)\)/);
});

test("long-lived Codex and ChatGPT caches have explicit bounds", () => {
  assert.match(src("codex-terminal-header.jsx"), /OUTPUT_SEEN_LIMIT = 512/);
  assert.match(src("codex-terminal-header.jsx"), /outputSeen\.delete\(outputSeen\.keys\(\)\.next\(\)\.value\)/);
  assert.match(src("chatgpt-desktop.jsx"), /CHATGPT_STATUS_LIMIT = 8/);
  assert.match(src("chatgpt-desktop.jsx"), /chatgptStatus\.delete\(chatgptStatus\.keys\(\)\.next\(\)\.value\)/);
});
