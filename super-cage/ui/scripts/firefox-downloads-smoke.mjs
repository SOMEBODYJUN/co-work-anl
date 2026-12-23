import assert from "node:assert/strict";
import { createWorkbench } from "./workbench-fixture.mjs";

const saved = [{ id: "other", path: "C:\\Other\\other.csv", name: "other.csv", target: "desktop" }];
const file = { id: "download-from-firefox", path: "C:\\Cage\\Downloads\\分析.csv", name: "分析.csv", target: "firefox" };
const actions = [];
let requests = 0, release;
const { browser, page, errors } = await createWorkbench({
  clientContext: { mode: "local", connection_id: "local", client_platform: "windows", server_platform: "windows" },
  nativeRequest: body => {
    if (body.action === "browserDownloadAction") actions.push(body);
    return { ok: true };
  },
  async beforeNavigate(page, state) {
    Object.assign(state.status, { ready: true, vm_running: true });
    await page.route("**/api/firefox", route => route.fulfill({ json: { installed: true, running: true } }));
    await page.route("**/api/browser/files/saved", route => route.fulfill({ json: saved }));
    await page.route("**/api/firefox/download", async route => {
      requests++;
      assert.equal(route.request().method(), "POST");
      assert.deepEqual(route.request().postDataJSON(), {});
      if (requests === 1) return route.fulfill({ json: { canceled: true } });
      if (requests === 2) return route.fulfill({ json: { empty: true } });
      await new Promise(resolve => { release = resolve; });
      saved.unshift(file);
      return route.fulfill({ json: file });
    });
  },
});
page.setDefaultTimeout(8000);
try {
  await page.getByRole("button", { name: "独立 Firefox", exact: true }).click();
  const trigger = page.getByRole("button", { name: "Firefox 下载" });
  const panel = page.getByRole("dialog", { name: "下载文件" });
  const collect = panel.getByRole("button", { name: "取回下载…" });
  await trigger.click();
  assert.equal(requests, 0);
  assert.equal(await panel.getByText("other.csv").count(), 0);
  await collect.click();
  await trigger.click();
  await collect.click();
  await page.getByText(/还没有可取回的文件/).waitFor();
  await trigger.click();
  await collect.click();
  await page.getByRole("tab", { name: "ChatGPT / Codex" }).click();
  release();
  await page.getByText(/已取回/).waitFor();
  await page.getByRole("tab", { name: "Firefox", exact: true }).click();
  await trigger.click();
  await panel.getByText(file.path, { exact: true }).waitFor();
  await panel.getByRole("button", { name: "在文件夹中显示" }).click();
  await page.waitForTimeout(100);
  assert.equal(actions.length, 1);
  assert.equal(actions[0].id, file.id);
  assert.equal(actions[0].operation, "reveal");
  assert.equal(requests, 3);
  assert.deepEqual(errors, []);
  console.log("PASS: Firefox picker is explicit, keeps other downloads private, survives pane switches and reveals its local receipt");
} catch (error) {
  console.error({ requests, actions, errors, screen: (await page.locator("body").innerText()).slice(-950) });
  throw error;
} finally { await browser.close(); }
