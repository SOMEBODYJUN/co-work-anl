import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const guestProbe = Promise.withResolvers();
const { browser, page, state, errors } = await createWorkbench({
  viewport: { width: 1366, height: 768 },
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows", connection: { state: "disconnected" } },
  async beforeNavigate(page, state) {
    state.settings.workspace = "D:\\项目\\游戏";
    Object.assign(state.status, {
      guest_system: "debian-13", local_vm_storage: true,
      projects: [state.settings.workspace, "D:\\项目\\分析"],
    });
    await page.route("**/api/environment/guest-systems", async route => {
      await guestProbe.promise;
      return route.fulfill({ json: { fresh: false, codex_only: true } });
    });
    await page.route("**/api/start", async route => {
      state.starts = (state.starts || 0) + 1;
      Object.assign(state.status, {
        vm_running: true, ready: false, environment_update_required: true,
        job: { id: "start", kind: "start", running: false },
      });
      return route.fulfill({ json: { id: "start" } });
    });
    await page.route("**/api/environment/update", async route => {
      state.status.ready = true;
      state.status.environment_update_required = false;
      state.status.job = { id: "update", kind: "environment-update", running: false };
      return route.fulfill({ json: { id: "update" } });
    });
    for (const app of ["chatgpt-desktop", "firefox"]) {
      await page.route("**/api/" + app, route => route.fulfill({ json: { installed: true, running: true, managed: true } }));
    }
  },
});
page.setDefaultTimeout(12000);

try {
  const actions = page.getByRole("region", { name: "打开工作区", exact: true });
  const nav = page.getByRole("navigation", { name: "主导航" });
  const home = nav.getByRole("button", { name: "工作台", exact: true });
  const environment = page.locator(".home-environment");
  const start = environment.getByRole("button", { name: "启动 Codex Cage 环境", exact: true });
  await environment.getByText("正在检查本机环境…", { exact: true }).waitFor();
  assert.doesNotMatch(await environment.innerText(), /首次启动会下载/);
  guestProbe.resolve();
  await environment.getByText(/启动已安装的环境后/).waitFor();
  assert.match(await environment.innerText(), /启动已安装的环境/);
  assert.doesNotMatch(await environment.innerText(), /首次启动会下载/);
  assert.equal(await actions.count(), 0);
  assert.equal(await page.getByRole("navigation", { name: "工作区切换" }).count(), 0);
  assert.equal(state.starts, undefined);

  await start.click();
  const update = environment.getByRole("button", { name: "更新环境组件", exact: true });
  await update.waitFor();
  assert.equal(await actions.count(), 0);
  await update.click();
  const confirm = page.getByRole("dialog", { name: "更新环境组件？", exact: true });
  await confirm.getByRole("button", { name: "更新组件", exact: true }).click();

  await actions.waitFor();
  assert.equal(state.starts, 1);
  const openChatGPT = actions.getByRole("button", { name: /^打开 ChatGPT \/ Codex/ });
  const split = actions.getByRole("button", { name: "并排显示 ChatGPT / Codex 和 Firefox", exact: true });
  await openChatGPT.click();
  const desktop = page.locator(".desktop-workspace");
  await page.locator('.desktop-workspace[data-split="false"]').waitFor();
  await page.getByRole("region", { name: "ChatGPT / Codex", exact: true }).waitFor();

  await home.click();
  await split.click();
  await page.locator('.desktop-workspace[data-split="true"]').waitFor();
  await page.getByRole("region", { name: "独立 Firefox", exact: true }).waitFor();
  assert.equal(await desktop.getAttribute("data-split"), "true");
  await home.click();

  await page.setViewportSize({ width: 670, height: 700 });
  await actions.waitFor();
  for (const button of [openChatGPT, split]) {
    const bounds = await button.boundingBox();
    assert.ok(bounds && bounds.x >= 0 && bounds.x + bounds.width <= 670 && bounds.y + bounds.height <= 700);
  }
  assert.equal(await environment.getByRole("button", { name: "新建终端", exact: true }).isEnabled(), true);
  await page.getByRole("button", { name: "收起侧栏", exact: true }).click();
  await environment.getByRole("button", { name: "内置浏览器", exact: true }).waitFor();
  await environment.getByRole("button", { name: "独立 Firefox", exact: true }).click();
  await page.locator('.desktop-workspace[data-split="false"]').waitFor();
  await page.getByRole("region", { name: "独立 Firefox", exact: true }).waitFor();
  assert.deepEqual(errors, []);
  console.log("PASS: Windows home distinguishes an installed environment, prioritizes guest updates, and opens ChatGPT or both panes in one click");
} finally {
  await browser.close();
}
