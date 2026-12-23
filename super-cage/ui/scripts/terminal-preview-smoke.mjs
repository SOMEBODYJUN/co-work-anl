// Use xterm's actual link handlers and the guest browser API fixture. No link
// is opened in a host browser and no development server is required.
import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const game = "C:\\dev\\islands", report = "D:\\analysis\\orders";
const gameURL = "http://localhost:5173/play", reportURL = "http://127.0.0.1:8888/report?token=fixture";
const { browser, page, errors, state } = await createWorkbench({
  mockWebSockets: false, viewport: { width: 1520, height: 906 },
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
  async beforeNavigate(page, state) {
    Object.assign(state.status, { ready: true, vm_running: true, projects: [game, report], keyboard: "windows" });
    state.settings.workspace = game;
    await page.addInitScript(() => Object.defineProperty(navigator, "platform", { value: "Win32" }));
    page.on("dialog", dialog => dialog.accept());
    await page.routeWebSocket("**/api/**", socket => {
      if (!socket.url().includes("/terminals/")) return socket.close();
      const id = new URL(socket.url()).pathname.split("/").at(-2);
      const gameTab = state.terminals.find(t => t.id === id)?.workspace === game;
      socket.send(Buffer.from(gameTab ? gameURL : "\x1b]8;;" + reportURL + "\x07Results\x1b]8;;\x07"));
    });
  },
});
page.setDefaultTimeout(10000);
const button = name => page.getByRole("button", { name, exact: true });
const source = page.getByRole("group", { name: "预览来源" });
const shell = () => page.getByRole("menuitem", { name: "普通终端", exact: true }).click();
const run = async (name, text, url) => {
  await button("在 " + name + " 新建终端").click();
  await shell();
  const row = page.locator(".terminal-lane:not([hidden]) .xterm-rows > div").filter({ hasText: text }).first();
  await row.waitFor();
  const rect = await row.boundingBox();
  await page.mouse.move(rect.x + 250, rect.y + rect.height * 1.5);
  await page.mouse.move(rect.x + 15, rect.y + rect.height / 2);
  await page.waitForFunction(() => !!document.querySelector(".xterm-cursor-pointer"));
  await page.mouse.click(rect.x + 15, rect.y + rect.height / 2);
  await source.getByText(new RegExp(name)).waitFor();
  assert.equal(state.tabs.at(-1).url, url);
};
try {
  await run("islands", "localhost", gameURL);
  await run("orders", "Results", reportURL);
  const saved = await page.evaluate(() => localStorage.getItem("cage-preview-sources"));
  assert.ok(saved && !saved.includes("fixture") && !saved.includes("analysis"));
  await page.getByRole("tab", { name: /islands ·/ }).first().click();
  await source.getByText(/islands · 终端 1/).waitFor();
  await button("并排看日志").click();
  await page.locator(".terminal-lane:not([hidden]) .current-title").filter({hasText:"终端 1"}).waitFor();
  const visibleLog = page.locator(".terminal-lane:not([hidden]) .current-title");
  await page.getByRole("tab", { name: /orders ·/ }).first().click();
  await source.getByText(/orders · 终端 2/).waitFor();
  await visibleLog.filter({ hasText: "终端 2" }).waitFor();
  await page.getByRole("tab", { name: /islands ·/ }).first().click();
  await visibleLog.filter({ hasText: "终端 1" }).waitFor();
  await button("返回终端").click();
  await page.locator('.terminal-lane[data-focused="true"]:not([hidden])').waitFor();
  await page.locator(".browser-chrome .expand-pane").click();
  await page.getByRole("tab", { name: /orders ·/ }).first().click();
  await source.getByText(/orders · 终端 2/).waitFor();
  await page.keyboard.press("Control+Shift+Enter");
  await shell();
  await page.locator(".terminal-lane:not([hidden]) .current-title").filter({hasText:"终端 3"}).waitFor();
  assert.equal(state.terminals[2].workspace, report);
  await button("工作台").click();
  await page.keyboard.press("Control+w");
  await page.evaluate(() => window.cageWorkbenchAction("closeTab"));
  assert.equal(await page.getByRole("dialog").count(), 0);
  assert.equal(state.terminals.length, 3);
  await page.reload();
  await page.getByRole("button", { name: "打开浏览器", exact: true }).first().click();
  await page.getByRole("tab", { name: /islands ·/ }).first().click();
  await source.getByText(/islands · 终端 1/).waitFor();
  assert.equal(state.terminals.length, 3, "reload must not start another process");
  assert.deepEqual(errors, []);
  console.log("PASS: game and report links keep their own terminal, split logs, project shortcuts and reload");
} catch (error) {
  console.error(errors, await page.locator("body").innerText(), state.tabs, state.terminals);
  throw error;
} finally { await browser.close(); }
