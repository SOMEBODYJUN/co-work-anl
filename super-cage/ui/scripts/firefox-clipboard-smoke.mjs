import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  extendedClipboard: true, requestClipboardOnPaste: true, sharedClipboard: true, displayControl: true,
});
let text = "synthetic-authorization-code-1234";
let pendingRead;
const copied = [];
let statusDelay;
const { browser, page, state, errors } = await createWorkbench({
  url: display.url, mockWebSockets: false,
  nativeRequest: request => {
    if (request.action === "clipboardRevision") return 1;
    if (request.action === "clipboardSyncRead") return { text: "other desktop clipboard", revision: 1 };
    if (request.action === "clipboardReadContent") return pendingRead ?? { text };
    if (request.action === "clipboardSyncWrite") { copied.push(request.text); return { revision: 2 }; }
    return true;
  },
  async beforeNavigate(page, state) {
    Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13", keyboard: "mac" });
    await page.addInitScript(() => {
      window.CustomEvent = class extends window.CustomEvent {
        constructor(type, options) {
          super(type, options);
          if (type === "clipboard" && this.detail?.text === "unrequested selection") {
            window.testFirefoxSelectionReceived = true;
          }
        }
      };
    });
    await page.route("**/api/firefox", async route => {
      if (statusDelay) await statusDelay.promise;
      return route.fulfill({ json: { installed: true, running: true } }).catch(() => {});
    });
    await page.route("**/api/chatgpt-desktop", route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
    await page.route("**/api/chatgpt-desktop/vnc-credentials", route => route.fulfill({ json: { password: "fixture-only", display_scale: 1 } }));
    await page.route("**/api/firefox/vnc-credentials", route => route.fulfill({ json: { password: "fixture-only", display_scale: 1 } }));
  },
});
page.setDefaultTimeout(10000);
const until = async predicate => {
  for (let attempt = 0; attempt < 200; attempt++) {
    if (predicate()) return;
    await page.waitForTimeout(20);
  }
  assert(predicate(), "Firefox clipboard operation did not arrive");
};
try {
  await page.getByRole("button", { name: "独立 Firefox", exact: true }).click();
  const firefox = page.getByRole("region", { name: "独立 Firefox", exact: true });
  await firefox.getByText("正在连接画面", { exact: true }).waitFor({ state: "hidden" });
  await page.waitForFunction(() => window.cageSharedClipboardActive === true);
  await firefox.locator("canvas").click({ position: { x: 40, y: 40 } });
  display.stats.keys.length = 0;
  await page.keyboard.press("Control+v");
  await until(() => display.stats.pastedTexts.length === 1 && display.stats.keys.some(key => key.symbol === 118 && !key.down));
  assert.equal(display.stats.pastedTexts[0], text);

  text = "中文验证码🙂\nsecond line";
  await firefox.getByRole("button", { name: "粘贴文本", exact: true }).click();
  await until(() => display.stats.pastedTexts.length === 2);
  assert.equal(display.stats.pastedTexts[1], text.replace(/\n/g, "\r\n"));
  await firefox.getByLabel("Firefox 输入").evaluate(element => {
    const data = new DataTransfer();
    data.setData("text/plain", "001234");
    element.focus();
    element.dispatchEvent(new ClipboardEvent("paste", { bubbles: true, cancelable: true, clipboardData: data }));
  });
  await until(() => display.stats.pastedTexts.length === 3);
  assert.equal(display.stats.pastedTexts[2], "001234");
  text = "native-menu-paste";
  assert.equal(await page.evaluate(() => window.cageEditAction("paste")), true);
  await until(() => display.stats.pastedTexts.length === 4);
  assert.equal(display.stats.pastedTexts[3], text);
  assert.equal(display.stats.keys.filter(key => key.symbol === 118 && key.down).length, 4,
    "each text transfer must trigger exactly one paste");

  // A remote selection may change without the user asking to copy it.
  display.clipboard("unrequested selection");
  await page.waitForFunction(() => window.testFirefoxSelectionReceived);
  assert.deepEqual(copied, []);
  await page.keyboard.press("Control+c");
  await until(() => display.stats.keys.some(key => key.symbol === 99 && !key.down));
  display.clipboard("copied Firefox text");
  await until(() => copied.length === 1);
  assert.equal(copied[0], "copied Firefox text");

  // A screenshot on the host clipboard is rejected by the text-only pane.
  // Release Ctrl and queue Enter before the host has replied to the read.
  display.stats.keys.length = 0;
  let finishRead;
  pendingRead = new Promise(resolve => { finishRead = resolve; });
  await page.keyboard.press("Control+v");
  await page.keyboard.press("Enter");
  finishRead({ png: "synthetic-image" });
  await page.getByText("Firefox 目前支持粘贴文本，请复制文本后重试").waitFor();
  pendingRead = null;
  await page.keyboard.press("a");
  await until(() => display.stats.keys.some(key => key.symbol === 97 && !key.down));
  assert.deepEqual(display.stats.keys, [
    { symbol: 0xffe3, down: true }, { symbol: 0xffe3, down: false },
    { symbol: 97, down: true }, { symbol: 97, down: false },
  ], "a failed paste must release Ctrl and suppress the queued Enter");
  text = "084216";
  await page.keyboard.press("Control+v");
  await until(() => display.stats.pastedTexts.length === 5);
  assert.equal(display.stats.pastedTexts.at(-1), text);
  assert.deepEqual(state.requests.filter(request => request.method === "POST" && /^\/input|^\/browser\/(insert-text|clipboard)/.test(request.path)), []);

  const originalConnections = display.stats.paths["/api/firefox/vnc"];
  statusDelay = Promise.withResolvers();
  for (let count = 0; count < 2; count++) {
    await firefox.getByRole("button", { name: "返回 ChatGPT / Codex" }).click();
    const desktop = page.getByRole("region", { name: "ChatGPT / Codex" });
    await desktop.getByRole("button", { name: "切到 Firefox" }).click();
    await firefox.locator("canvas").waitFor();
    await firefox.getByText("正在连接画面", { exact: true }).waitFor({ state: "hidden" });
    assert.equal(display.stats.paths["/api/firefox/vnc"], originalConnections, "switching panes reused Firefox's display before the status response");
  }
  statusDelay.resolve();

  await page.route("**/api/firefox/info", route => route.fulfill({ json: { id: "firefox-info-test" } }));
  const infoRequest = page.waitForRequest(request => new URL(request.url()).pathname === "/api/firefox/info");
  await firefox.getByRole("button", { name: "浏览器信息", exact: true }).click();
  assert.equal((await infoRequest).method(), "POST");
  assert.deepEqual(errors, []);
  console.log("PASS: Firefox clipboard and warm display survive switching to ChatGPT and back");
} finally {
  statusDelay?.resolve();
  await browser.close();
  await display.close();
}
