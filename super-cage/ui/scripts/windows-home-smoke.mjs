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
  const actions = page.getByRole("region", { name: "工作区工具", exact: true });
  const continueWork = page.getByRole("button", { name: "继续工作", exact: true });
  const nav = page.getByRole("navigation", { name: "主导航" });
  const home = nav.getByRole("button", { name: "工作台", exact: true });
  const environment = page.locator(".home-environment");
  const environmentState = page.getByRole("region", { name: "环境状态", exact: true });
  await environment.getByText("正在检查本机环境…", { exact: true }).waitFor();
  assert.doesNotMatch(await environment.innerText(), /首次启动会下载/);
  guestProbe.resolve();
  await environmentState.getByText("环境已停止", { exact: true }).waitFor();
  assert.doesNotMatch(await environmentState.innerText(), /首次启动会下载/);
  await continueWork.waitFor({ state: "visible" });
  assert.equal(await continueWork.isEnabled(), true);
  assert.equal(await environment.getByRole("button", { name: "启动 Codex Cage 环境", exact: true }).count(), 0);
  assert.equal(await page.locator(".desktop-home-actions").count(), 0);
  await page.locator(".developer-home-project h1").getByText("游戏", { exact: true }).waitFor();
  assert.match(await page.locator(".developer-home-path").innerText(), /D:\\项目\\游戏/);
  assert.equal(await page.getByRole("navigation", { name: "工作区切换" }).count(), 0);
  assert.equal(state.starts, undefined);

  await continueWork.click();
  const update = environment.getByRole("button", { name: "更新环境组件", exact: true });
  await update.waitFor();
  assert.equal(await continueWork.isEnabled(), false);
  await update.click();
  const confirm = page.getByRole("dialog", { name: "更新环境组件？", exact: true });
  await confirm.getByRole("button", { name: "更新组件", exact: true }).click();

  await actions.waitFor();
  assert.equal(state.starts, 1);
  const openChatGPT = actions.getByRole("button", { name: "ChatGPT / Codex", exact: true });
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
  assert.equal(await actions.getByRole("button", { name: "新建终端", exact: true }).isEnabled(), true);
  await page.getByRole("button", { name: "收起侧栏", exact: true }).click();
  await actions.getByRole("button", { name: "内置浏览器", exact: true }).waitFor();
  await actions.getByRole("button", { name: "独立 Firefox", exact: true }).click();
  await page.locator('.desktop-workspace[data-split="false"]').waitFor();
  await page.getByRole("region", { name: "独立 Firefox", exact: true }).waitFor();
  assert.deepEqual(errors, []);
  console.log("PASS: Windows developer home centers the actual project, resumes installed work, preserves guest update gates, and keeps compact app tools usable in narrow windows");
} finally {
  await browser.close();
}
