import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const root = dirname(dirname(fileURLToPath(import.meta.url)));
const source = readFileSync(join(root, "guest-clipboard-windows", "ClipboardAgent.cs"), "utf8");

test("Windows clipboard retries an unchanged sequence with bounded backoff", () => {
  assert.match(source, /if \(sequence != retrySequence\)/);
  assert.match(source, /if \(DateTime\.UtcNow < nextRetry\) return;/);
  assert.match(source, /if \(retryAttempt < ClipboardRetryLimit\)/);
  assert.match(source, /nextRetry = DateTime\.UtcNow\.AddMilliseconds\(delay\)/);
  assert.match(source, /observed = sequence; retryAttempt = 0; nextRetry = DateTime\.MinValue;/);
});
