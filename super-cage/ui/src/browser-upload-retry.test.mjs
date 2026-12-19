import test from "node:test";
import assert from "node:assert/strict";
import { retryableNativeSelection } from "./browser-upload-retry.mjs";

const selection = { selection: "host-token", target: "browser", multiple: true, requestId: "old" };

test("a failed Windows native selection is reusable only for a fresh matching request", () => {
  assert.deepEqual(retryableNativeSelection(selection, { id: "new", multiple: true }, "windows"), selection);
  assert.equal(retryableNativeSelection(selection, { id: "old", multiple: true }, "windows"), null);
  assert.equal(retryableNativeSelection(selection, { id: "new", target: "desktop", multiple: true }, "windows"), null);
});

test("native selection retry is disabled outside the Windows host", () => {
  assert.equal(retryableNativeSelection(selection, { id: "new", multiple: true }, "darwin"), null);
  assert.equal(retryableNativeSelection(selection, { id: "new", multiple: true }, "linux"), null);
});
