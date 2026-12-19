import test from "node:test";
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";

const source = await readFile(new URL("./views.jsx", import.meta.url), "utf8");

test("standalone Firefox explains its media paste limitation", () => {
  assert.match(source, /独立 Firefox 当前只支持文字粘贴/);
  assert.match(source, /切换到 Chromium 标签/);
  assert.match(source, /Firefox 页面自己的文件选择器/);
  assert.doesNotMatch(source, /await sendFiles\(payload, "desktop", "", \{ valid: active \}\)/);
  assert.doesNotMatch(source, /await sendImage\(payload, "desktop", "", \{ prepared \}\)/);
});
