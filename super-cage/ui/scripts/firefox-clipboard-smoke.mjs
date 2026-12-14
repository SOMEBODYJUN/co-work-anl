import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  extendedClipboard: true, requestClipboardOnPaste: true, sharedClipboard: true, displayControl: true,
  size: { width: 240, height: 160 },
});
let text = "synthetic-authorization-code-1234";
let pendingRead;
let readStarted = false;
const copied = [];
let statusDelay;
let running = false;
let startCount = 0;
const starting = Promise.withResolvers();
const { browser, page, state, errors } = await createWorkbench({
  url: display.url, mockWebSockets: false,
  nativeRequest: request => {
    if (request.action === "clipboardRevision") return 1;
    if (request.action === "clipboardSyncRead") return { text: "other desktop clipboard", revision: 1 };
    if (request.action === "clipboardReadContent") {
      readStarted = true;
      return pendingRead ?? { text };
    }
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
      return route.fulfill({ json: { installed: true, running } }).catch(() => {});
    });
    await page.route("**/api/firefox/start", async route => {
      startCount++;
      await starting.promise;
      running = true;
      state.status.job = { id: "start-firefox", kind: "firefox-start", running: false };
      return route.fulfill({ json: { id: "start-firefox" } });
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
  assert(predicate(), "Firefox workbench fixture did not receive the expected event");
};
try {
  const firefoxTab = page.getByRole("tab", { name: "Firefox", exact: true });
  const chatgptTab = page.getByRole("tab", { name: "ChatGPT / Codex", exact: true });
  const desktop = page.getByRole("region", { name: "ChatGPT / Codex" });
  await page.getByRole("button", { name: "独立 Firefox", exact: true }).click();
  const firefox = page.getByRole("region", { name: "独立 Firefox", exact: true });
  await until(() => startCount === 1);
  await chatgptTab.click();
  await desktop.locator("canvas").waitFor();
  await desktop.getByText("正在连接画面", { exact: true }).waitFor({ state: "hidden" });
  await firefoxTab.click();
  assert.equal(startCount, 1, "switching away from a pending start must not submit another start");
  starting.resolve();
  await firefox.locator("canvas").waitFor();
  await firefox.getByText("正在连接画面", { exact: true }).waitFor({ state: "hidden" });
  await page.waitForFunction(() => window.cageSharedClipboardActive === true);
  await firefox.locator("canvas").click({ position: { x: 40, y: 40 } });
  display.stats.keys.length = 0;
  await page.keyboard.press("Control+v");
  await until(() => display.stats.pastedTexts.length === 1 && display.stats.keys.some(key => key.symbol === 118 && !key.down));
  assert.equal(display.stats.pastedTexts[0], text);

  text = "中文验证码🙂\nsecond line";
  await page.getByRole("button", { name: "粘贴文本", exact: true }).click();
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
  await firefox.getByLabel("Firefox 输入").focus();
  display.stats.keys.length = 0;
  let finishRead;
  readStarted = false;
  pendingRead = new Promise(resolve => { finishRead = resolve; });
  await page.keyboard.press("Control+v");
  await until(() => readStarted);
  await page.keyboard.press("Enter");
  const rejection = page.getByText("Firefox 目前支持粘贴文本，请复制文本后重试").waitFor();
  finishRead({ png: "synthetic-image" });
  await rejection;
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
  assert.deepEqual(state.requests.filter(request => request.method === "POST" && (
    /^\/browser\/(insert-text|clipboard)/.test(request.path) ||
    (request.path === "/input" && request.body?.mode !== "status")
  )), []);

  const paths = ["/api/firefox/vnc", "/api/chatgpt-desktop/vnc"];
  const originalConnections = paths.map(path => display.stats.paths[path]);
  assert.deepEqual(originalConnections, [1, 1]);
  statusDelay = Promise.withResolvers();
  for (let count = 0; count < 20; count++) {
    await chatgptTab.click();
    await desktop.locator("canvas").waitFor();
    await firefoxTab.click();
    await firefox.locator("canvas").waitFor();
  }
  assert.deepEqual(paths.map(path => display.stats.paths[path]), originalConnections, "both panes must reuse their original display connection");
  assert.equal(startCount, 1);
  const focusIn = selector => page.waitForFunction(selector => document.activeElement?.closest(selector), selector);
  await focusIn("#desktop-panel-firefox .remote-view");
  display.stats.keys.length = 0;
  await page.keyboard.press("a");
  await until(() => display.stats.keys.some(key => key.symbol === 97 && !key.down));
  await chatgptTab.click();
  await focusIn("#desktop-panel-chatgpt .remote-view");
  display.stats.keys.length = 0;
  await page.keyboard.press("Control+t");
  await until(() => display.stats.keys.some(key => key.symbol === 116 && !key.down));
  assert.ok(!state.requests.some(request => request.method === "POST" && request.path === "/browser/new"));

  display.stats.keys.length = 0;
  await page.keyboard.down("Control");
  await until(() => display.stats.keys.some(key => key.symbol === 0xffe3 && key.down));
  await page.keyboard.down("Shift");
  await page.keyboard.press("F6");
  await focusIn("#desktop-tab-chatgpt");
  await page.keyboard.up("Shift");
  await page.keyboard.up("Control");
  await until(() => [0xffe3, 0xffe1].every(symbol => display.stats.keys.some(key => key.symbol === symbol && !key.down)));
  await page.keyboard.press("ArrowRight");
  await focusIn("#desktop-tab-firefox");
  await page.keyboard.press("Enter");
  await focusIn("#desktop-panel-firefox .remote-view");
  statusDelay.resolve();

  await page.setViewportSize({ width: 620, height: 720 });
  const toolbar = page.locator(".desktop-workspace-bar");
  const narrowHeight = (await toolbar.boundingBox()).height;
  const firefoxLeft = (await firefoxTab.boundingBox()).x;
  assert.ok(narrowHeight <= 48);
  await chatgptTab.click();
  assert.equal((await toolbar.boundingBox()).height, narrowHeight, "switching panes must not move the picture at narrow widths");
  assert.equal((await firefoxTab.boundingBox()).x, firefoxLeft, "selecting a different tab must not move the switch targets");
  await firefoxTab.click();
  const more = page.getByLabel("更多操作");
  await more.focus();
  await page.keyboard.press("Enter");
  await page.getByRole("button", { name: "浏览器信息", exact: true }).waitFor();
  await page.keyboard.press("Escape");
  await focusIn(".desktop-workspace-more > summary");
  await page.getByRole("button", { name: "浏览器信息", exact: true }).waitFor({ state: "hidden" });

  await page.route("**/api/firefox/info", route => route.fulfill({ json: { id: "firefox-info-test" } }));
  const infoRequest = page.waitForRequest(request => new URL(request.url()).pathname === "/api/firefox/info");
  await more.click();
  await page.getByRole("button", { name: "浏览器信息", exact: true }).click();
  assert.equal((await infoRequest).method(), "POST");
  assert.deepEqual(errors, []);
  console.log("PASS: one-click Firefox start, clipboard, keyboard and 20 warm round trips between desktop apps");
} finally {
  starting.resolve();
  statusDelay?.resolve();
  await browser.close();
  await display.close();
}
