import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

// The shipped UI and noVNC communicate over real RFB sockets. Only the guest
// applications and terminal process are fixtures; no account or live project.
const input = [];
const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  displayControl: true, sharedClipboard: true, resizePath: "/api/firefox/vnc", incremental: true,
  onTerminalMessage(message) { if (message.type === "input") input.push(message.data); },
});
const game = "D:\\项目\\游戏", analysis = "D:\\项目\\分析";
const streamCount = () => Object.entries(display.stats.paths || {}).filter(([path]) => path.includes("/terminals/")).reduce((total, [, count]) => total + count, 0);
let chatgpt = { installed: true, running: true, managed: true };
const { browser, page, state, errors } = await createWorkbench({
  url: display.url, mockWebSockets: false, viewport: { width: 1440, height: 900 },
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
  async beforeNavigate(page, state) {
    state.settings.workspace = game;
    Object.assign(state.status, { vm_running: true, ready: true, guest_system: "debian-13", projects: [game, analysis] });
    await page.route("**/api/chatgpt-desktop", route => route.fulfill({ json: chatgpt }));
    await page.route("**/api/firefox", route => route.fulfill({ json: { installed: true, running: true } }));
    for (const app of ["firefox", "chatgpt-desktop"]) {
      await page.route("**/api/" + app + "/vnc-credentials", route => route.fulfill({ json: { password: "fixture", display_scale: 1 } }));
    }
    await page.route("**/api/chatgpt-desktop/resize", async route => {
      const size = route.request().postDataJSON();
      display.resize(size, "/api/chatgpt-desktop/vnc");
      await route.fulfill({ json: { ok: true, scale: size.scale } });
    });
  },
});
page.setDefaultTimeout(12000);
const toolbar = page.getByRole("banner", { name: "项目工作区" });
const dock = page.locator('.developer-terminal-header');
const canvas = page.locator("#desktop-panel-chatgpt canvas");
const wait = async predicate => {
  for (let n = 0; n < 200; n++) {
    if (predicate()) return;
    await new Promise(resolve => setTimeout(resolve, 20));
  }
  assert.fail("fixture did not reach its expected state");
};
const terminalFocus = () => page.waitForFunction(() => Boolean(document.activeElement?.closest(".terminal-view")));
const guestFocus = () => page.waitForFunction(() => Boolean(document.activeElement?.closest("#desktop-panel-chatgpt .remote-view")));
const singleFillsStage = () => page.evaluate(() => {
  const stage = document.querySelector("#desktop-stage").getBoundingClientRect();
  const app = document.querySelector("#desktop-panel-chatgpt").getBoundingClientRect();
  return Math.abs(stage.bottom - app.bottom) < 1;
});

try {
  await page.getByRole("region", { name: "工作区工具" }).getByRole("button", { name: "ChatGPT / Codex", exact: true }).click();
  await canvas.waitFor();
  await wait(() => display.stats.frames > 0);
  assert.ok(await singleFillsStage(), "a single application must fill the available stage");
  const project = toolbar.getByRole("combobox", { name: "当前 Cage 项目" });
  assert.equal(await project.inputValue(), game);

  await toolbar.getByRole("button", { name: "项目终端", exact: true }).click();
  await dock.waitFor();
  await terminalFocus();
  const firstGameTerminal = await dock.getByRole("combobox").inputValue();
  assert.ok(await canvas.isVisible(), "Codex must remain visible while a project command runs");
  await wait(() => state.terminals.length === 1);
  assert.equal(state.terminals[0].workspace, game);
  await page.keyboard.type("pwd");
  await wait(() => input.join("").includes("pwd"));

  // Return to the same guest, rather than switching app IDs. This catches
  // stale focus ownership in both single-application and split modes.
  await canvas.click();
  await guestFocus();
  const before = input.length;
  display.stats.keys.length = 0;
  await page.keyboard.press("x");
  await wait(() => display.stats.keys.some(key => key.down && key.symbol === 120));
  assert.equal(input.length, before, "guest typing must not reach the dock");
  await page.locator(".terminal-lane:visible .terminal-view").click();
  await terminalFocus();

  // The Windows shell intercepts this shortcut before the DOM sees it.
  await page.evaluate(() => window.cageWorkbenchAction("newTerminal"));
  await wait(() => state.terminals.length === 2);
  await terminalFocus();
  assert.ok(await canvas.isVisible());
  assert.ok(await singleFillsStage(), "opening the dock must leave the app filling its own stage");
  const initial = await dock.boundingBox();
  const grip = page.getByRole("separator", { name: "调整项目终端高度" });
  const handle = await grip.boundingBox();
  await page.mouse.move(handle.x + handle.width / 2, handle.y + handle.height / 2);
  await page.mouse.down();
  await page.mouse.move(handle.x + handle.width / 2, handle.y - 70, { steps: 6 });
  await page.mouse.up();
  await terminalFocus();
  assert.ok((await dock.boundingBox()).y < initial.y - 30, "the terminal must resize without covering the app");

  await dock.getByRole("combobox").selectOption(firstGameTerminal);
  await terminalFocus();
  const connections = streamCount();
  await page.getByRole("button", { name: "收起项目终端", exact: true }).click();
  await dock.waitFor({ state: "hidden" });
  await toolbar.getByRole("button", { name: "项目终端", exact: true }).click();
  await dock.waitFor();
  await terminalFocus();
  assert.equal(await dock.getByRole("combobox").inputValue(), firstGameTerminal, "the dock toggle must reopen the exact selected terminal");
  assert.equal(state.terminals.length, 2, "reopening the panel must reuse its shell");
  assert.equal(streamCount(), connections, "hiding a terminal must retain its original stream");
  assert.equal(state.requests.filter(request => request.path.startsWith("/terminals/") && request.method === "DELETE").length, 0);

  // A login requested from a dock terminal may open in the background, but
  // its slow reply must not take over after the user has left that terminal.
  const authorization = Promise.withResolvers();
  await page.route("**/api/firefox/codex-device", async route => {
    await authorization.promise;
    await route.fulfill({ json: { opened: true } });
  });
  display.terminalOutput("\r\nhttps://auth.openai.com/codex/device\r\n");
  const link = page.locator(".terminal-lane:visible .xterm-rows > div").filter({ hasText: "auth.openai.com/codex/device" }).first();
  await link.waitFor();
  const location = await link.boundingBox();
  await page.mouse.move(location.x + 250, location.y + location.height * 1.5);
  await page.mouse.move(location.x + 20, location.y + location.height / 2);
  await page.waitForFunction(() => Boolean(document.querySelector(".xterm-cursor-pointer")));
  const loginRequest = page.waitForRequest("**/api/firefox/codex-device");
  await page.mouse.down();
  await page.mouse.up();
  await loginRequest;
  await page.getByRole("button", { name: "收起项目终端", exact: true }).click();
  await dock.waitFor({ state: "hidden" });
  const loginReply = page.waitForResponse("**/api/firefox/codex-device");
  authorization.resolve();
  await (await loginReply).finished();
  await page.evaluate(() => new Promise(resolve => requestAnimationFrame(() => requestAnimationFrame(resolve))));
  assert.ok(await canvas.isVisible(), "a late dock login must preserve the app the user returned to");
  assert.equal(await page.locator("#desktop-panel-firefox").isVisible(), false);
  await toolbar.getByRole("button", { name: "项目终端", exact: true }).click();
  await dock.waitFor();

  // Opening B's editor directly does not select its sidebar heading. Carry
  // that visible context back into desktop tools and hide A's retained dock.
  await page.getByRole("button", { name: "打开 分析 的编辑器", exact: true }).click();
  await page.getByRole("tab", { name: "文件 · 分析", exact: true }).waitFor();
  assert.equal(await project.inputValue(), analysis);
  await toolbar.getByRole("button", { name: "进入 ChatGPT / Codex", exact: true }).click();
  assert.equal(await project.inputValue(), analysis, "entering a desktop app must preserve the visible editor's project");
  await dock.waitFor({ state: "hidden" });
  await toolbar.getByRole("button", { name: "项目终端", exact: true }).click();
  await dock.waitFor();
  await wait(() => state.terminals.length === 3);
  assert.equal(state.terminals[2].workspace, analysis);
  assert.match(await dock.getByRole("combobox").inputValue(), /^terminal:/);

  // A slow request cannot reopen a panel after a different project is chosen.
  const delayed = Promise.withResolvers();
  let held = false;
  const holdTerminal = async route => {
    if (route.request().method() !== "POST" || held) return route.fallback();
    held = true;
    await delayed.promise;
    return route.fallback();
  };
  await page.route("**/api/terminals", holdTerminal);
  const request = page.waitForRequest(request => request.url().endsWith("/api/terminals") && request.method() === "POST");
  await page.getByRole("button", { name: "新建面板终端", exact: true }).click();
  await request;
  await project.selectOption(game);
  delayed.resolve();
  await wait(() => state.terminals.length === 4);
  await page.unroute("**/api/terminals", holdTerminal);
  assert.equal(await project.inputValue(), game);
  assert.equal(await dock.getByRole("combobox").inputValue(), firstGameTerminal, "returning to the game restores its dock and ignores the late reply from analysis");

  assert.equal(await toolbar.getByRole("navigation", { name: "应用入口" }).count(), 0, "desktop tabs own app switching while a desktop is open");
  await page.getByRole("tab", { name: "Firefox", exact: true }).click();
  const split = page.getByRole("button", { name: "并排显示 ChatGPT / Codex 和 Firefox", exact: true });
  await split.click();
  await dock.waitFor();
  await page.locator(".terminal-lane:visible .terminal-view").click();
  await terminalFocus();
  await canvas.click();
  await guestFocus();

  // Recovery changes layout only. It must not silently start another app,
  // claim the Firefox page is the official client, or discard the failure.
  chatgpt = { installed: true, running: false, failed: true, failure_reason: "exit-code" };
  await page.reload();
  await page.getByRole("region", { name: "工作区工具" }).getByRole("button", { name: "并排显示 ChatGPT / Codex 和 Firefox", exact: true }).click();
  await page.getByRole("heading", { name: "ChatGPT 启动失败", exact: true }).waitFor();
  await page.getByRole("button", { name: "继续使用 Firefox", exact: true }).click();
  await page.locator('.desktop-workspace[data-split="false"] #desktop-panel-firefox').waitFor();
  assert.equal(await page.locator("#desktop-panel-chatgpt").isVisible(), false);

  for (const width of [1280, 900, 670, 420]) {
    await page.setViewportSize({ width, height: 850 });
    if (width <= 670 && await page.getByRole("button", { name: "收起侧栏", exact: true }).isVisible())
      await page.getByRole("button", { name: "收起侧栏", exact: true }).click();
    const bounds = await toolbar.locator("button, select").evaluateAll(elements => elements.map(element => {
      const rect = element.getBoundingClientRect();
      return { left: rect.left, right: rect.right, width: rect.width };
    }));
    assert.ok(bounds.every(box => box.width > 0 && box.left >= 0 && box.right <= width + 1), `toolbar must fit at ${width}px`);
  }
  assert.deepEqual(errors, []);
  console.log("PASS: developer project context, concurrent terminal, native command, focus transfer, resizing, task retention, delayed replies, and app recovery");
} catch (failure) {
  console.error("Developer workspace failure", JSON.stringify({ errors, text: await page.locator(".workbench-main").innerText(),
    panels: await page.locator(".developer-stage [data-panel]").evaluateAll(elements => elements.map(element => ({ id: element.id, hidden: element.hidden, height: element.getBoundingClientRect().height }))) }));
  throw failure;
} finally {
  await browser.close();
  await display.close();
}
