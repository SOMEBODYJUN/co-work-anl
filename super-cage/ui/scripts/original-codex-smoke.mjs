import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";
import { startDisplay } from "./rfb-wire-fixture.mjs";

const display = await startDisplay(process.env.CAGE_UI_URL || "http://127.0.0.1:5198", {
  displayControl: true, sharedClipboard: true, incremental: true,
});
const project = "D:\\projects\\islands";
const session = "1234567890abcdef";
const target = "/api/chatgpt-desktop/vnc";
const landing = page => page.getByRole("heading", { name: "Codex", exact: true });
const open = page => page.getByRole("button", { name: "打开 Codex", exact: true });
const screen = page => page.locator("#desktop-panel-chatgpt canvas");
const workbench = page => page.locator(".developer-home");

async function scenario(start, exercise) {
  const requests = { starts: 0, appStarts: 0, desktop: 0, terminals: 0, updates: 0 };
  const fixture = await createWorkbench({
    url: display.url, mockWebSockets: false, waitForReady: false, windowsCageTools: false,
    clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
    async beforeNavigate(page, state) {
      const ready = start === "warm";
      let appRunning = ready;
      state.settings.workspace = ready ? project : "";
      state.terminals = ready ? [{ id: session, kind: "codex", title: "已有任务", workspace: project }] : [];
      Object.assign(state.status, {
        vm_running: ready, ready, guest_system: "debian-13", local_vm_storage: true,
        projects: ready ? [project] : [],
      });
      await page.addInitScript(({ project, session }) => {
        localStorage.setItem("cage.audio", '{"muted":true,"volume":1}');
        // An advanced layout and a previously used terminal must not affect the original app view.
        if (localStorage.getItem("cage-desktop-split") === null) localStorage.setItem("cage-desktop-split", "true");
        if (localStorage.getItem("cage-project-docks") === null) localStorage.setItem("cage-project-docks", JSON.stringify({ [project]: { id: "terminal:" + session, visible: true } }));
      }, { project, session });
      await page.route("**/api/environment/guest-systems", route => route.fulfill({ json: { fresh: false, codex_only: true } }));
      await page.route("**/api/start", async route => {
        requests.starts++;
        Object.assign(state.status, { vm_running: true, ready: start !== "components", environment_update_required: start === "components",
          job: { id: "start-debian", kind: "start", running: false } });
        await route.fulfill({ json: { id: "start-debian" } });
      });
      await page.route("**/api/environment/update", async route => {
        requests.updates++;
        Object.assign(state.status, { ready: true, environment_update_required: false,
          job: { id: "update-debian", kind: "environment-update", running: false } });
        await route.fulfill({ json: { id: "update-debian" } });
      });
      await page.route("**/api/terminals", route => {
        if (route.request().method() === "POST") requests.terminals++;
        return route.fallback();
      });
      await page.route("**/api/chatgpt-desktop", route => {
        requests.desktop++;
        return route.fulfill({ json: { installed: true, running: appRunning, managed: appRunning } });
      });
      await page.route("**/api/chatgpt-desktop/start", route => {
        requests.appStarts++;
        appRunning = true;
        state.status.job = { id: "guest-codex-window", kind: "chatgpt-desktop-start", running: false };
        return route.fulfill({ json: { id: "guest-codex-window" } });
      });
      await page.route("**/api/chatgpt-desktop/vnc-credentials", route => route.fulfill({ json: { password: "fixture", display_scale: 1 } }));
      await page.route("**/api/chatgpt-desktop/resize", route => route.fulfill({ json: { ok: true, scale: 1 } }));
    },
  });
  fixture.page.setDefaultTimeout(15000);
  try {
    await landing(fixture.page).waitFor();
    assert.equal(await fixture.page.getByRole("navigation", { name: "主导航" }).count(), 0);
    assert.equal(await workbench(fixture.page).count(), 0);
    assert.deepEqual(requests, { starts: 0, appStarts: 0, desktop: 0, terminals: 0, updates: 0 });
    await exercise(fixture.page, requests);
    assert.equal(requests.terminals, 0, "opening the original app should never launch a CLI terminal");
    assert.deepEqual(fixture.errors, []);
  } catch (error) {
    console.error("Original Codex failure", JSON.stringify({ start, requests, errors: fixture.errors,
      text: await fixture.page.locator(".workbench-main").innerText().catch(() => "page closed") }));
    throw error;
  } finally {
    await fixture.browser.close();
  }
}

async function expectOriginal(page) {
  await screen(page).waitFor();
  assert.equal(await page.locator('.desktop-workspace[data-split="false"]').count(), 1);
  assert.equal(await page.getByRole("banner", { name: "项目工作区" }).count(), 0);
  assert.equal(await page.getByRole("combobox", { name: "面板终端" }).count(), 0);
  assert.equal(await page.getByRole("navigation", { name: "主导航" }).count(), 0);
  assert.ok(display.stats.paths[target] > 0, "the viewer must connect to the guest's official app desktop stream");
}

try {
  await scenario("warm", async (page, requests) => {
    await open(page).click();
    await expectOriginal(page);
    assert.equal(requests.starts, 0);
    assert.equal(requests.appStarts, 0);
    const tools = page.locator(".desktop-compact-bar");
    await tools.getByRole("button", { name: "打开音量控制", exact: true }).click();
    const volume = await tools.getByRole("slider", { name: "环境音量", exact: true }).boundingBox();
    const toolbar = await tools.boundingBox();
    assert.ok(volume && toolbar && volume.y >= toolbar.y + toolbar.height,
      "the volume control moved from the footer must open below the compact toolbar");
    await screen(page).click();
    await page.waitForFunction(() => document.activeElement?.closest(".remote-view"));
    const shortcut = {
      openProject: 111, newTab: 116, newTerminal: 0xff0d, closeTab: 119, settings: 44,
    };
    for (const [command, symbol] of Object.entries(shortcut)) {
      display.stats.keys.length = 0;
      await page.evaluate(name => window.cageNativeAction(name), command);
      for (let attempt = 0; display.stats.keys.length < (command === "newTerminal" ? 6 : 4) && attempt < 100; attempt++)
        await new Promise(resolve => setTimeout(resolve, 20));
      const keys = display.stats.keys.filter(key => key.path === target || key.path === undefined);
      assert.ok(keys.some(key => key.symbol === symbol && key.down), `${command} must reach the guest`);
      assert.ok(keys.some(key => key.symbol === symbol && !key.down), `${command} must release the key in the guest`);
      assert.equal(await page.getByRole("dialog").count(), 0);
      assert.ok(await screen(page).isVisible());
    }
    await page.getByRole("button", { name: "Cage 工具", exact: true }).click();
    await workbench(page).waitFor();
    await workbench(page).getByRole("button", { name: "原版 Codex", exact: true }).click();
    await landing(page).waitFor();
    await open(page).click();
    await expectOriginal(page);
  });
  await scenario("cold", async (page, requests) => {
    await open(page).evaluate(button => { button.click(); button.click(); });
    await expectOriginal(page);
    assert.equal(requests.starts, 1);
    assert.equal(requests.appStarts, 1);
  });
  await scenario("components", async (page, requests) => {
    await open(page).click();
    const update = page.getByRole("button", { name: "更新环境组件", exact: true });
    await update.waitFor();
    assert.equal(requests.desktop, 0);
    assert.equal(requests.updates, 0);
    await update.click();
    await page.getByRole("dialog", { name: "更新环境组件？", exact: true }).getByRole("button", { name: "更新组件", exact: true }).click();
    await open(page).waitFor();
    assert.equal(await screen(page).count(), 0);
    await open(page).click();
    await expectOriginal(page);
    assert.equal(requests.starts, 1);
    assert.equal(requests.appStarts, 1);
    assert.equal(requests.updates, 1);
  });
  console.log("PASS: original Codex opens the existing Debian guest desktop without a project or CLI terminal, receives host shortcuts, and observes the component update gate");
} finally {
  await display.close();
}
