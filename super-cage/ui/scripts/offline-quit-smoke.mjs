import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const calls = [];
const view = {
  mode: "local", desktop_gateway: true, connection_id: "test-local-view",
  connection: { state: "connected" },
};
const { page, browser, errors } = await createWorkbench({
  clientContext: view,
  nativeRequest: async (request) => { calls.push(request); return null; },
});
const quit = () => page.evaluate(() => window.cageNativeAction("quit"));
const windowsQuit = () => page.evaluate(() => window.cageWindowsQuit());
const exits = () => calls.filter(({ action }) => action === "quitNow").length;
const refused = (route) => route.abort("connectionrefused");
const stops = [];
page.on("request", (request) => {
  if (new URL(request.url()).pathname === "/api/stop") stops.push(request);
});
try {
  await page.exposeFunction("testDesktopExits", exits);
  // An environment switch or its dialog must never swallow the Windows X.
  await page.evaluate(() => {
    const modal = document.createElement("section");
    modal.dataset.environmentDialog = "";
    document.body.appendChild(modal);
  });
  assert.equal(await windowsQuit(), "fallback");
  await page.evaluate(() => document.querySelector("[data-environment-dialog]").remove());
  assert.equal(exits(), 0);

  // Lose the gateway while the workbench still shows the previous environment.
  await page.route("**/api/**", refused);
  await page.locator(".connection-banner").waitFor();
  assert.equal(await windowsQuit(), "fallback");
  assert.equal(exits(), 0);
  await quit();
  const dialog = page.getByRole("dialog", { name: "退出 Codex Cage" });
  await dialog.getByRole("button", { name: "取消" }).click();
  assert.equal(exits(), 0);
  await quit();
  await dialog.getByRole("button", { name: "仅退出桌面应用" }).click();
  // Polled here: a predicate that returns a promise is truthy at once, so it would not wait for the call.
  for (let i = 0; i < 200 && exits() !== 1; i++) await new Promise((resolve) => setTimeout(resolve, 25));
  assert.equal(exits(), 1);

  // Initial context cannot be loaded on reopening the page.
  await page.reload();
  await page.getByRole("alert").getByRole("button", { name: "重新连接" }).waitFor();
  assert.equal(await windowsQuit(), "fallback");
  assert.equal(exits(), 1);
  await quit();
  assert.equal(exits(), 2);

  // Gateway is alive, but its selected CLI controller has exited.
  view.connection = { state: "failed", error_code: "connection_lost" };
  await page.unroute("**/api/**", refused);
  await page.reload();
  await page.getByRole("heading", { name: "重新连接本机工作台" }).waitFor();
  assert.equal(await windowsQuit(), "fallback");
  assert.equal(exits(), 2);
  await page.evaluate(() => window.cageNativeAction("quitKeepingEnvironment"));
  assert.equal(exits(), 3);
  view.connection = { state: "connected" };
  await page.reload();
  await page.waitForFunction(() => window.cageWorkbenchCanQuit?.());
  assert.equal(await windowsQuit(), "handled");
  await page.waitForFunction(async () => (await window.testDesktopExits()) === 4);
  assert.equal(stops.length, 0);
  assert.deepEqual(errors, []);
} finally {
  await browser.close();
}

// One failed stop, then a successful stop followed by a failed account lock.
// Retrying the close must not send another stop or quit an unverified VM.
for (const keep of [false, true]) {
  const calls = [];
  let locks = 0, stops = 0;
  const { page, browser, errors } = await createWorkbench({
    clientContext: { ...view, client_platform: "windows", server_platform: "windows" },
    nativeRequest: async ({ action }) => { calls.push(action); return null; },
    beforeNavigate: async (page, state) => {
      Object.assign(state.status, { ready: true, vm_running: true, guest_system: "debian-13" });
      await page.route("**/api/stop", route => {
        const id = "stop-" + ++stops;
        state.status.job = { id, kind: "stop", running: false, error: stops === 1 ? "无法停止测试环境" : "" };
        if (stops > 1) state.status.ready = state.status.vm_running = false;
        return route.fulfill({ json: { id } });
      });
      await page.route("**/api/account/suspend", route => ++locks === 1
        ? route.fulfill({ status: 500, body: "本机账户无法锁定" })
        : route.fulfill({ json: {} }));
    },
  });
  try {
    await page.waitForFunction(() => window.cageWorkbenchCanQuit?.());
    assert.equal(await page.evaluate(() => window.cageWindowsQuit()), "handled");
    const dialog = page.getByRole("dialog", { name: "退出 Codex Cage" });
    await dialog.getByRole("button", { name: keep ? "保留运行并退出" : "停止环境并退出" }).click();
    const failed = page.getByRole("dialog", { name: "未能完成退出" });
    if (!keep) {
      await failed.getByText("无法停止测试环境").waitFor();
      assert.equal(locks, 0);
      assert.equal(calls.includes("quitNow"), false);
      await failed.getByRole("button", { name: "重试停止并退出" }).click();
    }
    const retry = failed.getByRole("button", { name: "重试退出", exact: true });
    await retry.waitFor();
    assert.equal(locks, 1);
    assert.equal(calls.includes("quitNow"), false);
    await retry.click();
    await failed.waitFor({ state: "hidden" });
    await page.waitForFunction(() => !document.querySelector('[role="dialog"]'));
    assert.equal(locks, 2);
    assert.equal(stops, keep ? 0 : 2);
    assert.equal(calls.filter(action => action === "quitNow").length, 1);
    assert.deepEqual(errors, []);
  } finally {
    await browser.close();
  }
}
console.log("PASS: Windows quit keeps offline control, verifies shutdown and retries only the failed step.");
