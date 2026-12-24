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
    // Exercise the same durable focus path as a real 16-hex-digit terminal.
    await page.route("**/api/terminals", async route => {
      if (route.request().method() !== "POST") return route.fallback();
      const n = state.terminals.length + 1;
      const tab = { id: n.toString(16).padStart(16, "0"), title: "终端 " + n, workspace: route.request().postDataJSON().workspace };
      state.terminals.push(tab);
      return route.fulfill({ json: tab });
    });
    page.on("dialog", dialog => dialog.accept());
    await page.routeWebSocket("**/api/**", socket => {
      if (!socket.url().includes("/terminals/")) return socket.close();
      const id = new URL(socket.url()).pathname.split("/").at(-2);
      const gameTab = state.terminals.find(t => t.id === id)?.workspace === game;
      socket.send(Buffer.from(gameTab ? gameURL : "\x1b]8;;" + reportURL + "\x07Results\x1b]8;;\x07"));
    });
  },
});
page.setDefaultTimeout(20000);
const button = name => page.getByRole("button", { name, exact: true });
const source = page.getByRole("group", { name: "预览来源" });
const shell = () => page.getByRole("menuitem", { name: "普通终端", exact: true }).click();
const clickLink = async (name, text) => {
  await button("在 " + name + " 新建终端").click();
  await shell();
  const row = page.locator(".terminal-lane:not([hidden]) .xterm-rows > div").filter({ hasText: text }).first();
  await row.waitFor();
  const rect = await row.boundingBox();
  await page.mouse.move(rect.x + 250, rect.y + rect.height * 1.5);
  await page.mouse.move(rect.x + 15, rect.y + rect.height / 2);
  await page.waitForFunction(() => !!document.querySelector(".xterm-cursor-pointer"));
  await page.mouse.click(rect.x + 15, rect.y + rect.height / 2);
};
const run = async (name, text, url) => {
  await clickLink(name, text);
  await source.getByText(new RegExp(name)).waitFor();
  assert.equal(await page.evaluate(() => localStorage.getItem("cage-terminal-focus")), null);
  assert.equal(state.tabs.at(-1).url, url);
};
try {
  const homeMenu = async () => {
    await page.keyboard.press("Control+Shift+Enter");
    await page.getByRole("menuitem", { name: "普通终端", exact: true }).waitFor();
    assert.equal(await page.locator('[data-terminal-location="developer-home"]').getAttribute("aria-expanded"), "true");
    await page.keyboard.press("Escape");
  };
  await page.locator('[data-terminal-location="developer-home"]:enabled').waitFor();
  await homeMenu();
  await run("islands", "localhost", gameURL);
  await page.reload();
  await button("打开浏览器").first().click();
  await source.getByText(/islands · 终端 1/).waitFor();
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
  await button("返回终端").click();
  await page.locator('.terminal-lane[data-focused="true"]:not([hidden])').waitFor();
  await button("打开浏览器").first().click();
  await page.getByRole("tab", { name: /islands ·/ }).first().click();
  await source.getByText(/islands · 终端 1/).waitFor();
  await page.keyboard.press("Control+Shift+Enter");
  await shell();
  await page.locator(".terminal-lane:not([hidden]) .current-title").filter({hasText:"终端 3"}).waitFor();
  assert.equal(state.terminals[2].workspace, game);
  await button("工作台").click();
  await homeMenu();
  await page.keyboard.press("Control+w");
  await page.evaluate(() => window.cageWorkbenchAction("closeTab"));
  assert.equal(await page.getByRole("dialog").count(), 0);
  assert.equal(state.terminals.length, 3);
  await page.reload();
  await page.getByRole("button", { name: "打开浏览器", exact: true }).first().click();
  await page.getByRole("tab", { name: /islands ·/ }).first().click();
  await source.getByText(/islands · 终端 1/).waitFor();
  assert.equal(state.terminals.length, 3, "reload must not start another process");
  // The HTTP response and the later browser poll must both honour Home.
  const pending = Promise.withResolvers();
  const resume = Promise.withResolvers();
  await page.route("**/api/browser/new", async route => {
    pending.resolve();
    await resume.promise;
    return route.fallback();
  }, { times: 1 });
  await clickLink("orders", "Results");
  await pending.promise;
  await button("工作台").click();
  const created = page.waitForResponse("**/api/browser/new");
  resume.resolve();
  await created;
  const poll = await page.waitForResponse("**/api/browser/tabs");
  assert.equal((await poll.json()).active, state.tabs.at(-1).id);
  await page.waitForResponse("**/api/status");
  assert.equal(await source.count(), 0, "a late preview must not steal focus from Home");
  await button("打开浏览器").first().click();
  await page.getByRole("tab", { name: /orders ·/ }).last().click();
  await source.getByText(/orders · 终端 4/).waitFor();
  assert.deepEqual(errors, []);
  console.log("PASS: game and report links keep their own terminal, split logs, project shortcuts and reload");
} catch (error) {
  console.error(errors, await page.locator("body").innerText(), state.tabs, state.terminals);
  throw error;
} finally { await browser.close(); }
