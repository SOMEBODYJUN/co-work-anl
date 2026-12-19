import assert from "node:assert/strict";
import test from "node:test";
import { readFileSync } from "node:fs";

const source = name => readFileSync(new URL(`./${name}`, import.meta.url), "utf8");

test("custom dialogs stay in the close-modal and focus ownership boundary", () => {
  const modal = source("modal.jsx");
  const network = source("network-explanation.jsx");
  const tabs = source("workspace-tabs.jsx");
  const account = source("session-account.jsx");
  assert.match(modal, /data-browser-dialog/);
  assert.match(network, /aria-modal=\"true\" data-browser-dialog/);
  assert.match(network, /event\.key !== \"Tab\"/);
  assert.match(tabs, /data-browser-dialog/);
  assert.match(tabs, /cage-close-modal/);
  assert.match(account, /role=\"dialog\" aria-modal=\"true\" data-browser-dialog/);
  assert.match(account, /event\.key === \"Escape\"/);
});

test("privacy and mobile overlays restore focus after view or visibility changes", () => {
  const browserData = source("browser-data.jsx");
  const sheet = source("mobile-cli/sheet.jsx");
  const drawer = source("mobile-cli/workspace-drawer.jsx");
  assert.match(browserData, /previousPrivacyView/);
  assert.match(browserData, /\.bd-view-head \.icon-button/);
  assert.match(sheet, /previousFocus/);
  assert.match(sheet, /restore\.focus\(\{ preventScroll: true \}\)/);
  assert.match(drawer, /previousFocus/);
  assert.match(drawer, /restore\.focus\(\{ preventScroll: true \}\)/);
});
