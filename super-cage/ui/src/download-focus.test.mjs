import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const downloads = readFileSync(new URL("./browser-downloads.jsx", import.meta.url), "utf8");
const main = readFileSync(new URL("./main.jsx", import.meta.url), "utf8");

test("native download prompts are gated by the visible browser pane", () => {
  assert.match(downloads, /canPrompt = true/);
  assert.match(downloads, /!uploading &&\s*canPrompt &&/);
  assert.match(downloads, /\[downloads, uploading, canPrompt\]/);
  assert.match(main, /const canPromptDownload = browserShown && current\?\.kind !== "terminal" && windowVisible/);
  assert.match(main, /useDownloadNotifications\(downloads, notify, Boolean\(browser\.uploads\?\.length \|\| desktopFiles\.uploads\.length\), canPromptDownload\)/);
});
