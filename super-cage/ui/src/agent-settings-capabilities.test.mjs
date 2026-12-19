import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

test("native Windows Agent catalog explains and disables unsupported managed installs", async () => {
  const source = await readFile(new URL("./agent-settings.jsx", import.meta.url), "utf8");
  assert.match(source, /status\?\.guest_system === "windows-11"/);
  assert.match(source, /Windows 原生客机暂不支持 Cage 托管安装通用 Agent CLI/);
  assert.match(source, /nativeWindowsUnsupported\}/);
});
