import assert from "node:assert/strict";
import { test } from "node:test";
import { readFile } from "node:fs/promises";

test("browser input-reset releases held keys through the owner lease", async () => {
  const source = await readFile(new URL("../windows-browser.mjs", import.meta.url), "utf8");
  assert.match(source, /if \(operation === "input-reset"\) \{[\s\S]*?if \(inputOwner\) await releaseInput\(inputOwner\);/);
  assert.match(source, /async function releaseInput\(signal\)/);
  assert.match(source, /type: "keyUp"/);
});
