import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

const firefoxPath = "/api/firefox/vnc";
const chatgptPath = "/api/chatgpt-desktop/vnc";
const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  extendedClipboard: true, requestClipboardOnPaste: true, sharedClipboard: true, displayControl: true,
  resizePath: firefoxPath,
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
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows" },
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
    // The Debian workbench status leaves the default guest system implicit.
    Object.assign(state.status, { ready: true, vm_running: true, keyboard: "mac" });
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
  await page.getByRole("button", { name: "独立 Firefox", exact: true }).click({ timeout: 60000 });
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
  const rejection = page.getByText(/独立 Firefox 当前只支持文字粘贴/).waitFor();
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

  const paths = [firefoxPath, chatgptPath];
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

  const toolbar = page.locator(".desktop-workspace-bar");
  const checkTabs = async width => {
    await page.setViewportSize({ width, height: 720 });
    const narrowHeight = (await toolbar.boundingBox()).height;
    const firefoxLeft = (await firefoxTab.boundingBox()).x;
    assert.ok(narrowHeight <= 48);
    await chatgptTab.click();
    assert.equal((await toolbar.boundingBox()).height, narrowHeight, "switching panes must not move the picture at narrow widths");
    assert.equal((await firefoxTab.boundingBox()).x, firefoxLeft, "selecting a different tab must not move the switch targets at " + width);
    await firefoxTab.click();
  };
  await checkTabs(620);
  await page.getByRole("button", { name: "收起侧栏", exact: true }).click();
  for (const width of [509, 561, 588, 620]) await checkTabs(width);
  await page.getByRole("button", { name: "展开侧栏", exact: true }).click();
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

  await page.setViewportSize({ width: 1440, height: 900 });
  await page.getByRole("button", { name: "并排显示 ChatGPT / Codex 和 Firefox" }).click();
  const split = page.locator('.desktop-workspace[data-split="true"]');
  await split.waitFor();
  const gptCanvas = desktop.locator("canvas");
  const firefoxCanvas = firefox.locator("canvas");
  await gptCanvas.waitFor();
  await firefoxCanvas.waitFor();
  const [left, right] = await Promise.all([desktop.boundingBox(), firefox.boundingBox()]);
  assert.ok(left.width > 320 && right.width > 320 && left.x + left.width <= right.x);
  await until(() => display.stats.resizes.some(size => size.path === firefoxPath && Math.abs(size.width - right.width) < 18));

  const typeInto = async (canvas, letter, path, otherPath) => {
    const otherCount = display.stats.keysByPath[otherPath]?.filter(key => key.symbol === letter.charCodeAt(0)).length || 0;
    await canvas.click({ position: { x: 40, y: 40 } });
    await page.keyboard.press(letter);
    await until(() => display.stats.keysByPath[path]?.some(key => key.symbol === letter.charCodeAt(0) && !key.down));
    assert.equal(display.stats.keysByPath[otherPath]?.filter(key => key.symbol === letter.charCodeAt(0)).length || 0, otherCount);
  };
  await typeInto(gptCanvas, "g", chatgptPath, firefoxPath);
  await typeInto(firefoxCanvas, "f", firefoxPath, chatgptPath);
  // Repeat Windows host dictation on the real standalone Firefox transport.
  const speech = "听写：下一轮跑游戏测试。";
  const count = display.stats.pastedTexts.length;
  for (let n = 0; n < 2; n++) {
    await page.keyboard.press("AltLeft");
    await page.keyboard.insertText(speech);
  }
  await until(() => display.stats.pastedTexts.length === count + 2);
  assert.deepEqual(display.stats.pastedTexts.slice(count), [speech, speech]);
  assert.ok(!display.stats.keysByPath[firefoxPath].some(key => key.symbol === 0xffe9));
  await focusIn("#desktop-panel-firefox .remote-view");

  // WebView2 may retain the same focused textarea across native window
  // switches. Only the new composition may commit after activation.
  await firefox.getByLabel("Firefox 输入").evaluate(element => {
    const compose = (type, data = "") => element.dispatchEvent(new CompositionEvent(type, { data, bubbles: true }));
    compose("compositionstart");
    window.dispatchEvent(new Event("cage-window-deactivated"));
    compose("compositionend", "旧窗口输入");
    compose("compositionstart");
    compose("compositionend", "切回后的输入");
  });
  await until(() => display.stats.pastedTexts.at(-1) === "切回后的输入");
  assert.deepEqual(display.stats.pastedTexts.slice(count + 2), ["切回后的输入"]);

  // An IME begin can complete after the user has moved from one pane to
  // another and back. Reject the stale commit even though the pane is active.
  const release = Promise.withResolvers();
  const messages = [];
  await page.route("**/api/input", async route => {
    const value = route.request().postDataJSON();
    if (value.mode !== "status") messages.push(value);
    if (value.mode === "begin") {
      await release.promise;
    }
    return route.fulfill({ json: { available: true, context: "a".repeat(32), rect: [10, 20, 1, 24] } }).catch(() => {});
  });
  await gptCanvas.click({ position: { x: 50, y: 50 } });
  await focusIn("#desktop-panel-chatgpt .remote-view");
  await page.keyboard.insertText("旧位置听写");
  await until(() => messages.some(item => item.mode === "begin"));
  await firefoxCanvas.click({ position: { x: 60, y: 60 } });
  await focusIn("#desktop-panel-firefox .remote-view");
  await gptCanvas.click({ position: { x: 80, y: 70 } });
  await focusIn("#desktop-panel-chatgpt .remote-view");
  release.resolve();
  await until(() => messages.length >= 2);
  assert.deepEqual(messages.map(item => item.mode), ["begin", "cancel"]);
  assert.equal(messages[0].session, messages[1].session);
  await page.keyboard.insertText("新位置听写");
  await until(() => messages.some(item => item.mode === "commit"));
  assert.deepEqual(messages.filter(item => item.mode === "commit").map(item => item.text), ["新位置听写"]);
  await firefoxCanvas.click({ position: { x: 40, y: 40 } });
  const divider = split.getByRole("separator");
  const previousWidth = (await desktop.boundingBox()).width;
  await divider.focus();
  await page.keyboard.press("ArrowRight");
  assert.ok((await desktop.boundingBox()).width > previousWidth);
  await split.getByRole("button", { name: "单独显示 Firefox" }).click();
  await gptCanvas.waitFor({ state: "hidden" });
  await firefoxCanvas.waitFor();
  await page.getByRole("button", { name: "并排显示 ChatGPT / Codex 和 Firefox" }).click();
  await gptCanvas.waitFor();
  assert.ok((await desktop.boundingBox()).width > previousWidth, "returning to split must retain the divider position");
  assert.deepEqual(paths.map(path => display.stats.paths[path]), originalConnections);
  assert.deepEqual(errors, []);
  console.log("PASS: Firefox startup and clipboard, concurrent panes, Alt dictation, interrupted input, independent keyboard focus and Firefox resize");
} finally {
  starting.resolve();
  statusDelay?.resolve();
  await browser.close();
  await display.close();
}

// The clipboard case uses a tiny, fixed ChatGPT framebuffer. Exercise both
// resize protocols in the same CI job after that browser has closed.
await import("./desktop-split-smoke.mjs");
