import test from "node:test";
import assert from "node:assert/strict";
import { retryableNativeSelection } from "./browser-upload-retry.mjs";

const selection = {
  selection: "host-token", target: "browser", multiple: true, requestId: "old",
  tabId: "tab-1", chooserId: "input-1", connectionId: "workbench",
};
const request = { id: "new", tabId: "tab-1", chooserId: "input-1", multiple: true, kind: "chooser" };

test("a failed Windows native selection is reusable only for a fresh matching request", () => {
  assert.equal(retryableNativeSelection(selection, request, "windows", "workbench"), selection);
  for (const change of [
    { id: "old" }, { target: "desktop" }, { multiple: false }, { kind: "paste" },
    { directory: true }, { tabId: "other" }, { chooserId: "new-page" },
    { tabId: undefined }, { chooserId: undefined },
  ]) {
    assert.equal(retryableNativeSelection(selection, { ...request, ...change }, "windows", "workbench"), null);
  }
  assert.equal(retryableNativeSelection(selection, request, "windows", "other"), null);
  assert.equal(retryableNativeSelection(
    { ...selection, chooserId: undefined }, { ...request, chooserId: undefined }, "windows", "workbench",
  ), null);
});

test("native selection retry is disabled outside the Windows host", () => {
  assert.equal(retryableNativeSelection(selection, request, "darwin", "workbench"), null);
  assert.equal(retryableNativeSelection(selection, request, "linux", "workbench"), null);
});
